import argparse
import html
import re
import json
from dataclasses import dataclass
from html.parser import HTMLParser
from typing import Annotated, Literal, cast
from datetime import datetime
from pathlib import Path

import httpx
from pydantic import BaseModel, Field, TypeAdapter

ATS_URLS = {
  "greenhouse": "https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true",
  "lever": "https://api.lever.co/v0/postings/{slug}?mode=json",
  "ashby": "https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true",
}

BoardName = Literal["greenhouse", "lever", "ashby"]

# --- Transport set-up ---

transport = httpx.HTTPTransport(retries=3)

# --- Schemas ---

class JobPosting(BaseModel):
  """Canonical normalized job posting shared across all ATS boards."""

  source: BoardName
  company: str
  title: str
  location: str
  is_remote: bool = False
  url: str
  posted_at: str = ""
  description_plain: str


class GreenhouseLocation(BaseModel):
  name: str = ""


class GreenhouseJob(BaseModel):
  id: int
  title: str
  content: str = ""
  absolute_url: str
  location: GreenhouseLocation | None = None
  updated_at: str = ""


class LeverCategories(BaseModel):
  location: str = ""


class LeverJob(BaseModel):
  id: str
  text: str
  descriptionPlain: str = ""
  hostedUrl: str
  categories: LeverCategories | None = None
  workplaceType: str = ""
  createdAt: int = 0


class AshbyJob(BaseModel):
  title: str
  location: str = ""
  workplaceType: str | None = ""
  isRemote: bool | None = False
  descriptionPlain: str = ""
  jobUrl: str
  publishedAt: str = ""


class GreenhouseListing(BaseModel):
  source: Literal["greenhouse"]
  jobs: list[GreenhouseJob]


class LeverListing(BaseModel):
  source: Literal["lever"]
  jobs: list[LeverJob]


class AshbyListing(BaseModel):
  source: Literal["ashby"]
  jobs: list[AshbyJob]


RawListing = Annotated[
  GreenhouseListing | LeverListing | AshbyListing,
  Field(discriminator="source"),
]
RawListingAdapter: TypeAdapter[RawListing] = TypeAdapter(RawListing)


@dataclass
class CliArgs:
  job_board: str = ""
  company_slug: str = ""
  job_id: str = ""
  keywords: str = ""
  out: str = "raw-jobs.json"


# --- Helpers ---

class _TextExtractor(HTMLParser):
  """Extract plain text from HTML while skipping script and style blocks."""

  def __init__(self) -> None:
    super().__init__()
    self.parts: list[str] = []
    self._skip = 0

  def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
    if tag in {"script", "style"}:
      self._skip += 1

  def handle_endtag(self, tag: str) -> None:
    if tag in {"script", "style"} and self._skip > 0:
      self._skip -= 1

  def handle_data(self, data: str) -> None:
    if self._skip == 0 and data.strip():
      self.parts.append(data.strip())


def strip_html(raw: str) -> str:
  """Unescape entities, strip HTML tags, and remove control characters."""
  parser = _TextExtractor()
  parser.feed(html.unescape(raw))
  parser.close()
  text = " ".join(parser.parts)
  return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\u200b-\u200f\ufeff]", "", text)


def matches_title(title: str, keywords: list[str]) -> bool:
  """Return True if any keyword matches a whole word boundary in title."""
  if not keywords:
    return True
  norm_title = title.lower().replace("-", " ")
  return any(
    re.search(rf"(?<!\w){re.escape(k.replace('-', ' '))}(?!\w)", norm_title)
    for k in keywords
  )


def normalize_job(
  job: GreenhouseJob | LeverJob | AshbyJob,
  source: BoardName,
  company: str,
) -> JobPosting:
  """Convert a board-specific ATS job record into a canonical JobPosting."""
  if source == "greenhouse":
    assert isinstance(job, GreenhouseJob)
    loc = job.location.name if job.location else ""
    return JobPosting(
      source=source,
      company=company,
      title=job.title,
      location=loc,
      is_remote="remote" in loc.lower(),
      url=job.absolute_url,
      posted_at=job.updated_at,
      description_plain=strip_html(job.content),
    )

  if source == "lever":
    assert isinstance(job, LeverJob)
    loc = job.categories.location if job.categories else ""
    return JobPosting(
      source=source,
      company=company,
      title=job.text,
      location=loc,
      is_remote=job.workplaceType.lower() == "remote" or "remote" in loc.lower(),
      url=job.hostedUrl,
      posted_at=str(job.createdAt),
      description_plain=job.descriptionPlain,
    )

  if source == "ashby":
    assert isinstance(job, AshbyJob)
    return JobPosting(
      source=source,
      company=company,
      title=job.title,
      location=job.location,
      is_remote=job.isRemote or "remote" in job.location.lower(),
      url=job.jobUrl,
      posted_at=job.publishedAt,
      description_plain=job.descriptionPlain,
    )

  raise ValueError(f"Unsupported source: {source!r}")


# --- Fetching ---

def fetch_job_listings(
  url: str,
  job_board: BoardName,
  slug: str,
  keywords: list[str],
) -> list[JobPosting]:
  """Fetch, validate, title-filter, and normalize jobs from a company ATS board."""
  with httpx.Client(timeout=10.0, transport=transport) as client:
    resp = client.get(url)
    resp.raise_for_status()

  data = resp.json()
  payload = {"source": "lever", "jobs": data} if job_board == "lever" else {"source": job_board, **data}
  parsed = RawListingAdapter.validate_python(payload)

  print(f"Fetched {len(parsed.jobs)} jobs from {parsed.source} ({slug})")

  return [
    normalize_job(job, parsed.source, slug)
    for job in parsed.jobs
    if matches_title(job.text if parsed.source == "lever" else job.title, keywords)
  ]


# --- CLI ---

def build_parser() -> argparse.ArgumentParser:
  parser = argparse.ArgumentParser(
    prog="job-puller-script",
    description="Script for pulling job post details from public ATS API",
  )
  parser.add_argument("job_board", choices=["greenhouse", "lever", "ashby"], help="ATS job board")
  parser.add_argument("company_slug", help="Company URL slug identifier")
  parser.add_argument("--job-id", default="", help="Optional specific job ID")
  parser.add_argument("--keywords", default="", help="Comma-separated title keywords")
  parser.add_argument("--out", default="raw-jobs.json", help="Output JSON file path")
  return parser

def main() -> int:
  parser = build_parser()
  args = parser.parse_args(namespace=CliArgs())

  slug = args.company_slug.strip()
  if not re.fullmatch(r"[a-zA-Z0-9_-]+", slug):
    parser.error(f"Invalid company_slug: {slug!r}")

  job_board = cast(BoardName, args.job_board)
  keywords = [k.strip().lower() for k in args.keywords.split(",") if k.strip()]
  url = ATS_URLS[job_board].format(slug=slug)

  job_listings = fetch_job_listings(url, job_board, slug, keywords)
  print(f"Matched {len(job_listings)} jobs")

  # building default out path
  ROOT = Path(__file__).resolve().parent.parent
  today = datetime.now().strftime("%d-%m-%Y")
  filename = f"{job_board}-{slug}.json"
  out_path = ROOT / "stages" / "02_job-puller" / "output" / today / "job-postings"
  out_path.mkdir(parents=True, exist_ok=True)
  
  with open(Path(out_path, filename), "w", encoding="utf-8") as file:
    json.dump([j.model_dump() for j in job_listings], file, indent=2)
  return 0

if __name__ == "__main__":
  raise SystemExit(main())

