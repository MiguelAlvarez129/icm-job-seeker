# `scoring-config.json` Schema

`_shared/scoring-config.json` must match the Pydantic `ScoringConfig` model read by `_tools/job-scorer.py`.

## Required Top-Level Fields
- `remote_only` (`boolean`): `true` to require remote eligibility (`job.is_remote` or `"remote"` in text); `false` to allow non-remote roles.
- `title_weights` (`object`):
  - `primary` (`dict[str, float]`): Target role phrases mapped to `0.0–1.0` weights. Make sure to include spaced, hyphenated, and closed-compound variants for compound titles (e.g., full stack / full-stack / fullstack, back end / back-end / backend, front end / front-end / frontend) plus common acronyms (fde).
  - `adjacent` (`dict[str, float]`): Secondary/growth role phrases mapped to `0.0–1.0` weights.
- `skill_synonyms` (`object`):
  - `priority_core` (`dict[str, list[str]]`): High-priority skill groups mapped to exact alias lists (avoid generic English words like `"next"`).
  - `secondary_cv` (`dict[str, list[str]]`): Secondary verified CV skill groups mapped to alias lists.
- `bonuses` (`list[object]`): Each item has `id` (`str`), `label` (`str`), `weight` (`int`), plus optional `keywords` (`list[str]`) or `min_usd_annual` (`int`).
- `hard_exclusions` (`object`):
  - `work_arrangement` (`list[str]`): Reject phrases such as `"on-site"`, `"hybrid"`, `"relocation required"`.
  - `work_authorization` (`list[str]`): Reject phrases such as `"us citizen"`, `"w-2 only"`, `"security clearance"`.

## Minimal Example
```json
{
  "version": "1.0",
  "remote_only": true,
  "title_weights": {
    "primary": { "full stack engineer": 1.0 },
    "adjacent": { "forward deployed engineer": 0.9 }
  },
  "skill_synonyms": {
    "priority_core": { "typescript": ["typescript", "ts"] },
    "secondary_cv": { "elixir": ["elixir", "phoenix"] }
  },
  "bonuses": [
    { "id": "remote_latam", "label": "LATAM / EST", "keywords": ["latam", "americas"], "weight": 15 },
    { "id": "comp", "label": "Min salary", "min_usd_annual": 45000, "weight": 5 }
  ],
  "hard_exclusions": {
    "work_arrangement": ["on-site", "hybrid"],
    "work_authorization": ["us citizen", "w-2 only"]
  }
}
```
