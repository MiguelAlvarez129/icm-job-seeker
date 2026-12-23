# Job Seeker

Turn an uploaded CV into verified target preferences, filtered remote/LATAM job matches, tailored ATS PDFs, and Gmail email drafts.

## Where things live

| Folder | What it holds |
|---|---|
| `stages/` | the pipeline, in execution order |
| `_shared/` | factory: `master-cv.md`, `job-wishes.md`, `voice.md`, and `scoring-config.json` (stable across runs) |
| `_tools/` | deterministic scripts: `job-puller.py`, `job-scorer.py`, and `email-validator.py` |
| `_templates/` | blank starters: `ats-cv-template.{typ,md}`, `cover-letter-template.{typ,md}`, and `outreach-email-template.md` |

## Route by what just happened

| If | Go to | Then stop at |
|---|---|---|
| setting up or updating CV and wishes | [01_cv-synthesizer](stages/01_cv-synthesizer/CONTEXT.md) | user confirms `_shared/` files |
| Stage 1 confirmed (`_shared/` ready) or pulling jobs | [02_job-puller](stages/02_job-puller/CONTEXT.md) | user picks roles in `job-fittings.json` |
| role(s) selected from `job-fittings.json`, or user pastes a job posting (`_shared/` ready) | [03_cv-tailor](stages/03_cv-tailor/CONTEXT.md) | user approves tailored CV and cover letter |
| Stage 3 approved or drafting outreach email | [04_email-drafter](stages/04_email-drafter/CONTEXT.md) | user reviews and sends Gmail Draft |
| asked for status | scan `stages/*/output/` and `_shared/` | report what exists |

## The one rule

Nothing moves to the next stage until the last one's check passes. Never invent skills, dates, or metrics not confirmed in `_shared/master-cv.md`.

Rename this conversation (via the conversations skill, UpdateConversation annotations.title) once the stage/target is known: <stage> | <scope> | <DD-MM-YYYY>, where `scope` is the job position being searched for.
