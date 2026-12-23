# `job-fittings.json` Schema

`stages/02_job-puller/output/DD-MM-YYYY/job-fittings/job-fittings.json` ranks the top 3–5 matches for Stage 3 (`03_cv-tailor`). Keep full job descriptions out of this file—link back to the scored source file via `source_file` and `url` so Stage 3 reads the full `description_plain` only for selected roles.

## Top-Level Fields
- `run_date` (`str`): Date folder name (`DD-MM-YYYY`).
- `candidate` (`str`): Candidate name from `_shared/master-cv.md`.
- `location` (`str`): Candidate location/timezone from `_shared/job-wishes.md`.
- `total_pulled_boards_with_hits` (`int`): Count of ATS boards returning matched jobs.
- `total_scored_eligible_jobs` (`int`): Count of jobs passing `job-scorer.py` hard gates.
- `scoring_breakdown` (`str`): Summary formula (`det_score 0-60 + ai_rubric 0-40 = total_score 0-100`).
- `top_matches` (`list[Match]`): Top 3–5 ranked roles.
- `notable_filtered_out` (`list[FilteredOut]`): High-potential roles excluded by the AI rubric, with reasons.

## `top_matches[]` Item Fields
- `rank` (`int`): `1`..`N` ordered by `total_score` descending.
- `total_score` (`int`): `det_score + ai_rubric_score` (`0–100`).
- `det_score` (`int`): Deterministic score from `_tools/job-scorer.py` (`0–60`).
- `det_breakdown` (`object`): `{ "title_pts": int, "skill_pts": int, "bonus_pts": int }`.
- `ai_rubric_score` (`int`): AI rubric total (`0–40`).
- `ai_rubric_breakdown` (`object`):
  - `seniority_and_scope`: `{ "score": int, "max": 15, "evidence_jd": str, "evidence_cv": str }`
  - `domain_and_architecture_transfer`: `{ "score": int, "max": 15, "evidence_jd": str, "evidence_cv": str, "honest_gaps": list[str] }`
  - `eligibility_and_red_flags`: `{ "score": int, "max": 10, "evidence_jd": str, "evidence_wishes": str, "red_flags": list[str] }`
- `company` (`str`), `source` (`"greenhouse" | "lever" | "ashby"`), `title` (`str`), `location` (`str`), `posted_at` (`str`).
- `url` (`str`): Direct apply/posting URL (lookup key inside `source_file`).
- `source_file` (`str`, **required**): Workspace-relative path to the `DD-MM-YYYY` file containing the full posting (`"stages/02_job-puller/output/DD-MM-YYYY/scored/scored-<board>-<slug>.json"`).
- `matched_skills` (`list[str]`): Skill group names matched by `job-scorer.py`.
- `why_high_selection_probability` (`str`): Concise 1–2 sentence synthesis.

## `notable_filtered_out[]` Item Fields
- `company` (`str`), `title` (`str`), `det_score` (`int`), `reason` (`str`).
- `source_file` (`str`, **required**): Workspace-relative path to the `DD-MM-YYYY` scored JSON file (`"stages/02_job-puller/output/DD-MM-YYYY/scored/scored-<board>-<slug>.json"`).
