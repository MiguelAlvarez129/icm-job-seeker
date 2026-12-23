import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field, TypeAdapter

BoardName = Literal["greenhouse", "lever", "ashby"]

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

class TitleWeights(BaseModel):
  primary: dict[str, float]
  adjacent: dict[str, float]


class SkillSynonyms(BaseModel):
  priority_core: dict[str, list[str]]
  secondary_cv: dict[str, list[str]]


class BonusRule(BaseModel):
  id: str
  label: str
  weight: int
  keywords: list[str] = Field(default_factory=list)
  min_usd_annual: int | None = None


class HardExclusions(BaseModel):
  work_arrangement: list[str]
  work_authorization: list[str]


class ScoringConfig(BaseModel):
  remote_only: bool = False
  title_weights: TitleWeights
  skill_synonyms: SkillSynonyms
  bonuses: list[BonusRule]
  hard_exclusions: HardExclusions


class ScoredJob(BaseModel):
  det_score: int
  title_pts: int
  skill_pts: int
  bonus_pts: int
  matched_skills: list[str]
  matched_bonuses: list[str]
  experience_notes: list[str] = Field(default_factory=list)
  job: JobPosting


@dataclass
class CliArgs:
  scoring_config: str = ""
  job_posting: str = ""
  out: str = "out.json"



def build_parser() -> argparse.ArgumentParser:
  parser = argparse.ArgumentParser(
    prog="job-scorer-script",
    description="Script for scoring job postings using scoring config based off user's assessment"
  )

  parser.add_argument("scoring_config", help="Path to scoring-config.json file to score job postings based of user initial assessment")
  parser.add_argument("job_posting", help="Path to job_posting.json file to do the scoring assessment")
  parser.add_argument("out", help="Path to save the scoring assessment analysis file in .json format")

  return parser

def has_term(text: str, term: str) -> bool: 
  normalized_text = text.lower().replace("-", " ")
  normalized_term = re.escape(term.lower().replace("-", " "))

  if (not term.strip()):
    return False

  return bool(re.search(rf"(?<!\w){normalized_term}(?!\w)", normalized_text))

def passes_hard_gates(job: JobPosting, config: ScoringConfig) -> bool:
  full_text = f"{job.title}\n{job.location}\n{job.description_plain}"

  if config.remote_only and not (job.is_remote or has_term(full_text, "remote")):
    return False
  
  exclusions = config.hard_exclusions.work_arrangement + config.hard_exclusions.work_authorization

  return not any(has_term(full_text, bad) for bad in exclusions)

YEAR_RE = re.compile(r"\b\d{1,2}(?:\s*[-–to]+\s*\d{1,2})?\+?\s*years?\b[^.\n;]{0,60}", re.IGNORECASE)

def extract_experience(text: str) -> list[str]:
  return [m.group(0).strip() for m in YEAR_RE.finditer(text)]

def has_min_salary(text: str, min_usd: int) -> bool:
  """Return True if an annual USD figure (ignoring million/billion valuations) meets min_usd."""
  for match in re.finditer(r"\$\s*([\d,]+)\s*(k)?\b(?!\s*(?:million|billion|m|b)\b)", text.lower()):
    val = int(match.group(1).replace(",", "")) * (1000 if match.group(2) else 1)
    if 15_000 <= val <= 1_000_000 and val >= min_usd:
      return True
  return False


def score_job(job_posting: JobPosting, config: ScoringConfig) -> ScoredJob:
  full_text = f"{job_posting.title}\n{job_posting.location}\n{job_posting.description_plain}"

  all_titles = {**config.title_weights.primary, **config.title_weights.adjacent}
  title_w = max((w for phrase, w in all_titles.items() if has_term(job_posting.title, phrase)), default=0.0)
  title_pts = round(title_w * 20)

  priority_skills_w = [
    skill for skill, aliases in config.skill_synonyms.priority_core.items()
    if any(has_term(full_text, alias) for alias in aliases)
  ]
  secondary_cv_w = [
    skill for skill, aliases in config.skill_synonyms.secondary_cv.items()
    if any(has_term(full_text, alias) for alias in aliases)
  ]

  matched_skills = priority_skills_w + secondary_cv_w
  skill_pts = min(len(priority_skills_w) * 4 + len(secondary_cv_w) * 2, 30)

  matched_bonuses: list[str] = []
  raw_bonus_w = 0
  for bonus in config.bonuses:
    hit_kw = bool(bonus.keywords) and any(has_term(full_text, kw) for kw in bonus.keywords)
    hit_sal = bonus.min_usd_annual is not None and has_min_salary(full_text, bonus.min_usd_annual)
    if hit_kw or hit_sal:
      matched_bonuses.append(bonus.id)
      raw_bonus_w += bonus.weight

  max_bonus_w = sum(b.weight for b in config.bonuses) or 1
  bonus_pts = round(min(raw_bonus_w, max_bonus_w) / max_bonus_w * 10)

  return ScoredJob(
    det_score=title_pts + skill_pts + bonus_pts,
    title_pts=title_pts,
    skill_pts=skill_pts,
    bonus_pts=bonus_pts,
    matched_skills=matched_skills,
    matched_bonuses=matched_bonuses,
    experience_notes=extract_experience(job_posting.description_plain),
    job=job_posting,
  )


def main() -> int:
  parser = build_parser()
  args = parser.parse_args(namespace=CliArgs())

  scoring_job = ScoringConfig.model_validate_json(Path(args.scoring_config).read_text(encoding="utf-8"))
  job_posting = TypeAdapter(list[JobPosting]).validate_json(Path(args.job_posting).read_text(encoding="utf-8"))

  eligible = [j for j in job_posting if passes_hard_gates(j, scoring_job)]
  scored = sorted(
    (score_job(j, scoring_job) for j in eligible),
    key=lambda s: s.det_score,
    reverse=True,
  )

  out_path = Path(args.out)
  out_path.parent.mkdir(parents=True, exist_ok=True)
  with open(out_path, "w", encoding="utf-8") as f:
    json.dump([s.model_dump() for s in scored], f, indent=2, ensure_ascii=False)

  print(f"Scored {len(scored)}/{len(job_posting)} jobs -> {out_path}")
  for s in scored:
    print(f"  [{s.det_score}/60] {s.job.title} ({s.job.location}) | skills={s.matched_skills}")
  return 0




if __name__ == "__main__":
  raise SystemExit(main())