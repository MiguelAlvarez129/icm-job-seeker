# ATS CV & Cover Letter Rules

Apply these rules whenever tailoring a CV or cover letter in `03_cv-tailor`. Blank layouts live in `../../_templates/`.

## 1. ATS-Safe Formatting
- **Single column only:** No tables, text boxes, sidebars, icons, skill bars, star ratings, or graphics.
- **Contact info in main body:** Never place contact details inside a document header or footer.
- **Standard typography (when exporting PDF/DOCX):** Arial, Calibri, Georgia, or Times New Roman at `10–12 pt` body text; text-based export only (never image-based Canva exports).
- **Typst export rules:** Keep `#h(1fr)` instead of `#table`/`#grid` so PDF text extracts linearly; keep contact info out of `#page(header: ...)` / `footer: ...`; escape literal `@` (`\@`), `$` (`\$`), and `#` (`\#`) inside body text.
- **Standard sections:** `SUMMARY`, `TECHNICAL SKILLS` (or `SKILLS`), `PROFESSIONAL EXPERIENCE` (or `WORK EXPERIENCE`), `PROJECTS`, `EDUCATION`, `CERTIFICATIONS`, `LANGUAGES` (omit optional empty sections).
- **Consistent dates:** Use `Month YYYY – Month YYYY` (or `MM/YYYY – MM/YYYY`); if only years are verified in `master-cv.md`, keep year-only rather than inventing months.
- **Length target:** 1 page for ~5 years of experience.


## 2. Truth & Grounding Boundary
- Never invent skills, tools, job titles, dates, metrics, or URLs not confirmed in `../../_shared/master-cv.md`.
- Omit missing links/metrics instead of fabricating placeholders; flag real gaps honestly in `notes.md` (if requested) rather than stuffing unverified keywords into the CV.

## 3. Tailoring Rules (CV)
- **Summary (2–3 sentences):** Role identity + years of experience, 2–3 priority skills matching the target posting, and 1 verified high-impact outcome.
- **Experience bullets (3–5 for recent roles, reverse-chronological):** Follow `Action Verb + Task + Tool/Skill + Quantified Result` where verified; reorder bullets to put the most role-relevant proof first.
- **Keyword mirroring:** Weave exact phrases from the full posting (`description_plain`) naturally into bullets only when truthfully backed by `master-cv.md`.
- **Acronyms:** Spell out full term + acronym at least once when relevant (e.g., `Continuous Integration/Continuous Deployment (CI/CD)`).
- **Skills:** Group into scannable comma-separated categories, placing posting-relevant skills first.

## 4. Cover Letter Rules
- **Length:** 3–4 short paragraphs (~200–300 words).
- **Substance over fluff:** Connect 2 specific verified achievements from `master-cv.md` directly to needs in the target `description_plain`. Avoid generic filler clichés.
- **Logistics:** State timezone/remote/work-arrangement alignment clearly when relevant to the role.
