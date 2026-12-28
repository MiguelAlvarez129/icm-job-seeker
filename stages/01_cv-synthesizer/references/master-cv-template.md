# `master-cv.md` Template

Copy this exact heading structure, casing, and field formatting when writing `../../_shared/master-cv.md`. Omit optional lines that are empty or unverified—never invent facts, dates, metrics, or URLs.

```markdown
# {{FULL_NAME}}

- **Location:** {{CITY_COUNTRY}} ({{TIMEZONE_AND_OVERLAP}})
- **Email:** {{EMAIL}}
- **Phone:** {{PHONE}}
- **LinkedIn:** {{LINKEDIN_URL}}
- **GitHub:** {{GITHUB_URL_OMIT_LINE_IF_NONE}}
- **Portfolio:** {{PORTFOLIO_URL_OMIT_LINE_IF_NONE}}

## Summary

{{2_TO_3_SENTENCE_SUMMARY_ROLE_IDENTITY_YEARS_PRIORITY_STACK_VERIFIED_OUTCOME}}

## Technical Skills

- **Languages:** {{COMMA_SEPARATED_LANGUAGES}}
- **Frontend:** {{COMMA_SEPARATED_FRONTEND_SKILLS}}
- **Backend & APIs:** {{COMMA_SEPARATED_BACKEND_AND_API_SKILLS}}
- **Databases & Indexing:** {{COMMA_SEPARATED_DB_SKILLS}}
- **{{DOMAIN_SPECIFIC_CATEGORY_IF_ANY}}:** {{COMMA_SEPARATED_SKILLS}}
- **AI / Automation:** {{COMMA_SEPARATED_AI_SKILLS_OMIT_IF_NONE}}
- **Cloud & Deployment:** {{COMMA_SEPARATED_INFRA_AND_TOOLS}}

## Professional Experience

### {{COMPANY_NAME}} — {{ROLE_TITLE}}
*{{LOCATION_OR_REMOTE}} | {{START_DATE}} – {{END_DATE}}*
- **{{LEAD_IN_LABEL}}:** {{VERIFIED_ACTION_TASK_TOOL_AND_OUTCOME}}
- **{{LEAD_IN_LABEL}}:** {{VERIFIED_ACTION_TASK_TOOL_AND_OUTCOME}}
- **{{LEAD_IN_LABEL}}:** {{VERIFIED_ACTION_TASK_TOOL_AND_OUTCOME}}

### {{PREV_COMPANY_NAME}} — {{PREV_ROLE_TITLE}}
*{{PREV_LOCATION_OR_REMOTE}} | {{PREV_START_YEAR}} – {{PREV_END_YEAR}} (exact start/end months not specified)*
- **{{LEAD_IN_LABEL}}:** {{VERIFIED_ACTION_TASK_TOOL_AND_OUTCOME}}
- **{{LEAD_IN_LABEL}}:** {{VERIFIED_ACTION_TASK_TOOL_AND_OUTCOME}}

## Projects

### {{PROJECT_NAME}}
*{{TECH_STACK}} | {{PUBLIC_URL_OR_No public verification URL provided}}*
- {{VERIFIED_PROJECT_DESCRIPTION_AND_OUTCOME}}

## Education

- **{{UNIVERSITY_NAME}} — {{DEGREE_NAME}}** | {{CITY_COUNTRY}} | {{START_YEAR}} – {{END_YEAR}}

## Certifications & Languages

- **{{LANGUAGE_1}}:** {{LEVEL_AND_CERT_NAME}} ([Verify Certificate]({{VERIFICATION_URL}}))
- **{{LANGUAGE_2}}:** {{LEVEL}}
```

## Format Rules
- **Exact section order and headings:** Keep `Summary`, `Technical Skills`, `Professional Experience`, `Projects`, `Education`, and `Certifications & Languages` with the exact Markdown levels (`#`, `##`, `###`).
- **Reverse-chronological order:** List the most recent role first inside `Professional Experience`.
- **Explicit uncertainty notes:** If exact months or a public project/cert URL are missing after quizzing the user, write `(exact start/end months not specified)` or `No public verification URL provided` so Stage 3 never fabricates them.
- **Impact-driven (XYZ) bullets:** Structure experience and project bullets as `Action + Tool/Method + Verified Result` (`%` delta, volume/scale, time saved, or ownership/scope) whenever confirmed during Stage 1. Keep honest qualitative phrasing when no verified metric exists.
- **No fabricated metrics or skills:** Include only facts confirmed by the uploaded CV or the user during the Stage 1 quiz.
