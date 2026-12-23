import sys
import argparse
import sys
import re
import json
from dataclasses import dataclass
from pathlib import Path
from email import policy
from email.parser import Parser
from pydantic import BaseModel, Field, EmailStr


class EmailDraft(BaseModel):
  to: EmailStr
  subject: str
  attachments: list[str] = Field(default_factory=list)
  body: str

@dataclass
class CliArgs:
  email_dir: str = ""
  attachments_dir: str = ""

# --- CLI ---

def build_parser() -> argparse.ArgumentParser:
  parser = argparse.ArgumentParser(
    prog="job-puller-script",
    description="Script for pulling job post details from public ATS API",
  )
  parser.add_argument("email_dir", help="Email's markdown path")
  parser.add_argument("--attachments-dir", help="Directory's path of email's attachments")

  return parser

def resolve_attachments_dir(email_path: Path, override: str = "") -> Path: 
  ROOT = Path(__file__).resolve().parent.parent
    
  stage3_out = (ROOT / "stages" / "03_cv-tailor" / "output").resolve()
  if override: 
    return Path(override).resolve()

  role_dir = email_path.resolve().parent

  files_path = (stage3_out / role_dir.parent.name / role_dir.name).resolve()

  if not files_path.is_relative_to(stage3_out):
    raise ValueError(f"Attachments dir escapes Stage 3 output: {files_path}")
  return files_path

def parse_email_md(email_path: Path) -> EmailDraft:
  with open(email_path, "r", encoding="utf-8") as file:
    email = file.read()

  msg = Parser(policy=policy.default).parsestr(email)
  to = msg.get("To", "").strip()
  subject = msg.get("Subject", "").strip()
  body = msg.get_body().get_content().strip()
  raw_att = msg.get("Attachments", "")
  
  attachments = [att.strip() for att in raw_att.split(",") if att.strip()]

  return EmailDraft(
    to=to,
    subject=subject,
    attachments=attachments,
    body=body
  )

def validate_draft(draft: EmailDraft, attachments_dir: Path) -> tuple[EmailDraft, list[str]]:
  errors: list[str] = []
  HEADER_BREAK_RE = re.compile(r"[\r\n]|\\[rn]")
  LEFTOVER_RE = re.compile(r"\{\{|\}\}|<FIND_VERIFIED_EMAIL>|---\r?\nNotes \(")

  if HEADER_BREAK_RE.search(draft.to):
    errors.append(r"Newline or escaped \r/\n found in to")

  if HEADER_BREAK_RE.search(draft.subject):
    errors.append(r"Newline or escaped \r/\n found in subject")

  joined = "\n".join([draft.subject, draft.body, *draft.attachments])
  hits = LEFTOVER_RE.findall(joined)
  
  if hits:
    errors.append(f"Unresolved template marker(s): {hits}")

  base = attachments_dir.resolve()
  resolved_pdfs: list[str] = []

  for name in draft.attachments:
    pdf = (base / name).resolve()

    if not pdf.is_relative_to(base):
      errors.append(f"Attachment escapes folder: {name}")
    elif not pdf.is_file():
      errors.append(f"Attachment missing: {name}")
    elif pdf.suffix.lower() != ".pdf":
      errors.append(f"Attachment must be .pdf: {name}")
    else:
      resolved_pdfs.append(str(pdf))
  
  return draft.model_copy(update={"attachments": resolved_pdfs}), errors

def main() -> int:
  parser = build_parser()
  args = parser.parse_args(namespace=CliArgs())
  email_path = Path(args.email_dir)

  attachment_dir = resolve_attachments_dir(email_path, args.attachments_dir)
  email_draft = parse_email_md(email_path)
  
  final_draft, errors = validate_draft(email_draft, attachment_dir)

  if errors:
    for err in errors:
      print(f"ERROR: {err}", file=sys.stderr)
    return 1

  print(json.dumps(final_draft.model_dump(), indent=2, ensure_ascii=False))

  return 0


if __name__ == "__main__":
  raise SystemExit(main())