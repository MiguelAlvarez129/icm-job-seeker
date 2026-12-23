# Job Seeker - the pipeline

The flow in one line: interview and extract profile (`01`), pull and score matching roles (`02`), tailor CV and cover letter (`03`), write, validate, and draft application email (`04`).

| Stage | Job |
|---|---|
| [`01_cv-synthesizer`](stages/01_cv-synthesizer/CONTEXT.md) | interview user, build master CV |
| [`02_job-puller`](stages/02_job-puller/CONTEXT.md) | discover, pull, and rank jobs |
| [`03_cv-tailor`](stages/03_cv-tailor/CONTEXT.md) | tailor CV and cover letter |
| [`04_email-drafter`](stages/04_email-drafter/CONTEXT.md) | write, validate, and draft application email |

Each stage's own `CONTEXT.md` holds its inputs, outputs, and check.

Factory (stable, every run): `_shared/{master-cv.md, job-wishes.md, voice.md, scoring-config.json}`
Product (new each run): each stage's `output/`

Status is whatever exists: a stage is complete when its expected outputs exist and its check passes. A placeholder `.gitkeep` does not count.
