# 01_cv-synthesizer - interview user, build master CV

One job: interview the user from their uploaded CV and write `master-cv.md`, `job-wishes.md`, and `scoring-config.json`.

## Inputs
- Working (this run): CV attached or pasted in chat (or a file path named by the user)
- Reference (every run): `references/quiz-rules.md`
- Reference (every run): `references/scoring-schema.md`
- Reference (every run): `references/master-cv-template.md`

Do NOT load: `../../_tools/`, `../../script.py`, `../../notebook.ipynb`, `../../.agent/`.

## Process
1. If no CV was attached, pasted, or pointed to in chat, stop and ask the user to send their CV.
2. Read the CV and audit each role and project bullet for missing dates, verification details, or measurable impact (XYZ: *"Accomplished X as measured by Y, by doing Z"*). Quiz the user (following `references/quiz-rules.md`) on duty-only bullets missing Y-metrics (delta `%`, scale/volume, time saved, or scope), missing exact months, or architectural scope—without inventing facts or nudging guesses.
3. For any certification or featured project missing a verification URL, ask the user for the link before writing outputs.
4. Quiz the user (following `references/quiz-rules.md`) on target roles (including adjacent tracks to branch into), required/avoided stacks, remote/LATAM eligibility, compensation, and hard exclusions.
5. Write `../../_shared/master-cv.md` following `references/master-cv-template.md` (ATS-formatted XYZ bullets when verified; honest qualitative outcomes when no metric exists), `../../_shared/job-wishes.md` (career direction and soft criteria), and `../../_shared/scoring-config.json` following `references/scoring-schema.md`.

## Outputs
- `master-cv.md` -> `../../_shared/`
- `job-wishes.md` -> `../../_shared/`
- `scoring-config.json` -> `../../_shared/`

## Check
The user reads `_shared/master-cv.md`, `_shared/job-wishes.md`, and `_shared/scoring-config.json` and confirms every date, metric, preference, and exclusion is accurate before Stage 2 runs.

*(Adapted from ICM's `setup/` convention: `01_cv-synthesizer` is a numbered stage writing to `_shared/` so CV/preferences can be re-run cleanly whenever the user's CV updates.)*
