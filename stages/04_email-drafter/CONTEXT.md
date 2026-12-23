# 04_email-drafter - write, validate, and draft application email

One job: write `reach-out-email.md` for a selected role, validate it with `_tools/email-validator.py`, and create a Gmail **draft** (never send) for user review.

## Inputs
- Working (this run): `../03_cv-tailor/output/{DD-MM-YYYY}/<company>-<role>/` (tailored PDFs)
- Working (this run): `../02_job-puller/output/{DD-MM-YYYY}/job-fittings/job-fittings.json` (same `{DD-MM-YYYY}` folder)
- Reference (every run): `../../_shared/master-cv.md`
- Reference (every run): `../../_shared/voice.md`
- Reference (every run): `../../_templates/outreach-email-template.md`

Do NOT load: `../01_cv-synthesizer/`, `../../_shared/scoring-config.json`, `../../script.py`, `../../notebook.ipynb`, `../../.agent/`.

## Process
1. Use the same `{DD-MM-YYYY}` folder for both Stage 2 `job-fittings.json` and Stage 3 PDFs. If either is missing or empty, stop and ask the user.
2. Copy `../../_templates/outreach-email-template.md` to `output/{DD-MM-YYYY}/<company>-<role>/reach-out-email.md` and tailor using `job-fittings.json`, `../../_shared/master-cv.md`, and `../../_shared/voice.md` (follow the template's plain-text, verified-`To:`, and strip-notes rules). Stop so the user can review and confirm `To:` and wording.
3. Run `python _tools/email-validator.py stages/04_email-drafter/output/{DD-MM-YYYY}/<company>-<role>/reach-out-email.md`. Fix any reported error before continuing.
4. Show the user the email's draft on the chat and wait for confirmation before creating the **Gmail Draft only** (never call send).
5. Make sure that any hyperlinks that are taken from t

## Outputs
- `{DD-MM-YYYY}/<company>-<role>/reach-out-email.md` -> `output/`
- Gmail Draft (created in the user's connected Gmail Drafts folder; unsent)

## Check
The user opens the Gmail Draft, verifies recipient, attachments, and wording, and clicks Send manually (or discards).

*(Exception to adjacent pipeline handoff: reads `../02_job-puller/output/{DD-MM-YYYY}/job-fittings/job-fittings.json` directly instead of duplicating it into Stage 3 — one home per fact; keep `{DD-MM-YYYY}` matched between Stage 2 and Stage 3.)*