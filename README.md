# Job Seeker (ICM Pipeline)

A 4-stage [Interpretable Context Methodology (ICM)](https://arxiv.org/abs/2603.16021) workspace that turns a CV into verified preferences, live remote job matches, ATS-safe Typst PDFs, and validated Gmail **drafts** (never auto-sent).

## Why I Built this
I made this so i can automate the job looking process and also begin working and getting used to AI based workflows. I picked the ICM architecture because it's simple to follow and cuts out unnecessary multi-agent orchestration bloat, while keeping it simple so anybody can fork it and adapt it to their preferences.

## Pipeline

| Stage | Purpose | Human check |
|---|---|---|
| [`01_cv-synthesizer`](stages/01_cv-synthesizer/CONTEXT.md) | Interview user from uploaded CV → generate `_shared/` profile & scoring config | Confirm dates, metrics, wishes, exclusions |
| [`02_job-puller`](stages/02_job-puller/CONTEXT.md) | Discover hiring boards, pull live ATS APIs (Greenhouse, Lever, Ashby), score & rank | Pick target roles in `job-fittings.json` |
| [`03_cv-tailor`](stages/03_cv-tailor/CONTEXT.md) | Tailor ATS-safe CV & cover letter (Typst PDFs) from selected or pasted posting | Review 1-page PDF layout, facts, and links |
| [`04_email-drafter`](stages/04_email-drafter/CONTEXT.md) | Write plain-text email draft, validate with `_tools/email-validator.py`, create Gmail Draft | Verify recipient/attachments & send manually |

## Folder Structure

- `AGENTS.md` — entry router loaded on every agent turn.
- `CONTEXT.md` — pipeline overview.
- `stages/` — numbered stage contracts (`CONTEXT.md`), generic `references/`, and gitignored `output/` folders.
- `_shared/` — local user factory (`master-cv.md`, `job-wishes.md`, `voice.md`, `scoring-config.json`) — **gitignored**.
- `_tools/` — deterministic Python scripts: `job-puller.py`, `job-scorer.py`, `email-validator.py`.
- `_templates/` — blank starters (`ats-cv-template.{typ,md}`, `cover-letter-template.{typ,md}`, `outreach-email-template.md`).

## Prerequisites

- **Python 3.10+**
- **Typst CLI** (for compiling `.typ` → `.pdf`)
  - Windows: `winget install Typst.Typst`
  - macOS: `brew install typst`
- **Optional:** Gmail plugin/MCP connected in your agent for Stage 4 draft creation.

## Setup

```bash
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux:        source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

Open this folder in your agent and follow the stages in order:

1. Attach or paste your CV and say: `run stage 1`
2. Once `_shared/` is confirmed, say: `run stage 2`
3. Pick role(s) from `job-fittings.json` (or paste a job posting directly) and say: `run stage 3`
4. Review your tailored PDFs, then (optional) say: `run stage 4`

### CLI Scripts (standalone)

```bash
python _tools/job-puller.py <greenhouse|lever|ashby> <company_slug> --keywords "engineer,developer"
python _tools/job-scorer.py _shared/scoring-config.json <pulled.json> <scored.json>
python _tools/email-validator.py stages/04_email-drafter/output/<DD-MM-YYYY>/<company>-<role>/<email.md>
```

## Privacy & Safety

- Personal files under `_shared/`, all `stages/*/output/` artifacts, PDFs, `.env`, and OAuth tokens are excluded via `.gitignore`.
- Stage 4 is **draft-only** — always inspect recipient, attachments, and body before clicking Send in Gmail.
- Always run `git status` before committing to confirm no personal files are staged.
