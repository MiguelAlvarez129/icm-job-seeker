# 02_job-puller - discover, pull, and rank jobs

One job: discover hiring companies from `job-wishes.md`, pull and deterministically pre-score live ATS postings with `_tools/job-puller.py`, and rank the top 3–5 matches in `job-fittings.json`.

## Inputs
- Reference (every run): `../../_shared/job-wishes.md`
- Reference (every run): `../../_shared/master-cv.md`
- Reference (every run): `../../_shared/scoring-config.json`
- Reference (every run): `references/search-and-rubric.md`
- Reference (every run): `references/job-fittings-schema.md`

Do NOT load: `../01_cv-synthesizer/`, `../../script.py`, `../../notebook.ipynb`, `../../.agent/`.

## Process
1. If any file under `../../_shared/` is missing or empty, stop and say which.
2. Read `../../_shared/job-wishes.md` and run targeted web searches following `references/search-and-rubric.md` to gather candidate `(job_board, slug)` pairs.
3. Run `python _tools/job-puller.py <job_board> <company_slug> --keywords "<stems>"` (from workspace root) to save normalized jobs under `stages/02_job-puller/output/DD-MM-YYYY/`, then run `python _tools/job-scorer.py _shared/scoring-config.json <pulled.json> <scored.json>` to apply hard gates, extract `experience_notes`, and compute `0–60` deterministic scores.
4. Score the top pre-filtered roles from `<scored.json>` using the `0–40` rubric in `references/search-and-rubric.md` against `../../_shared/master-cv.md` and `../../_shared/job-wishes.md`, and save the **top 3–5** matches to `output/DD-MM-YYYY/job-fittings/job-fittings.json` following `references/job-fittings-schema.md` (include `source_file` on every entry).

## Outputs
- `DD-MM-YYYY/job-postings/<board>-<slug>.json` -> `output/`
- `DD-MM-YYYY/scored/scored-<board>-<slug>.json` -> `output/`
- `DD-MM-YYYY/job-fittings/job-fittings.json` -> `output/`

## Check
The user reviews `output/DD-MM-YYYY/job-fittings/job-fittings.json` and selects which roles to apply to before Stage 3 runs.
