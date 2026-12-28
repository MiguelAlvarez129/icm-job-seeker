// ATS-safe single-column Typst CV template (1-page target).
// Modeled visually on clean executive single-column layout.
// Note when filling placeholders:
// - Escape "@" as "\@" (or use #link("mailto:user@example.com")[user\@example.com])
// - Escape "$" as "\$" (otherwise "$" starts math mode in Typst)
// - Keep contact info in the main body (never inside page header/footer)
// - Keep #h(1fr) instead of #table or #grid for linear ATS text extraction
// - Omit optional sections (e.g., CERTIFICATIONS) when empty or unverified

#set page(
  paper: "us-letter",
  margin: (x: 0.45in, top: 0.4in, bottom: 0.4in),
)

#set text(
  font: ("Calibri", "Arial"),
  size: 10pt,
  fill: rgb("#111111"),
)

#set par(
  leading: 0.55em,
  spacing: 0.6em,
  justify: false,
)

#set list(
  indent: 0.9em,
  body-indent: 0.45em,
  spacing: 0.45em,
  marker: [•],
)

// Helper: uppercase section heading with thin bottom rule
#let section(title) = block(
  width: 100%,
  above: 0.95em,
  below: 0.45em,
  inset: (bottom: 2.5pt),
  stroke: (bottom: 0.75pt + rgb("#111111")),
  sticky: true,
)[#text(size: 9.5pt, weight: "bold", tracking: 0.03em)[#upper(title)]]

// Helper: single-line role header using #h(1fr) (ATS-safe)
#let role-header(company, role, location, dates) = block(
  width: 100%,
  above: 0.6em,
  below: 0.35em,
  sticky: true,
)[
  #strong(company) — #emph(role) #h(1fr) #text(size: 9pt, fill: rgb("#444444"))[#location | #dates]
]

// --- HEADER (in main body for ATS compatibility) ---
#block(
  width: 100%,
  below: 0.8em,
  inset: (bottom: 6pt),
  stroke: (bottom: 0.75pt + rgb("#111111")),
)[
  #align(center)[
    #text(size: 16pt, weight: "bold")[{{FULL_NAME}}]
    #v(0.55em, weak: true)
    #text(size: 8.8pt, fill: rgb("#444444"))[
      {{LOCATION}} | {{LINKEDIN_URL}} | {{GITHUB_URL}} | {{PORTFOLIO_URL}} | {{PHONE}} | {{EMAIL_OR_MAILTO}}
    ]
  ]
]

// --- SUMMARY ---
#section("Summary")
{{TAILORED_2_TO_3_SENTENCE_SUMMARY}}

// --- TECHNICAL SKILLS ---
#section("Technical Skills")
- *{{CATEGORY_1}}:* {{COMMA_SEPARATED_SKILLS}}
- *{{CATEGORY_2}}:* {{COMMA_SEPARATED_SKILLS}}
- *{{CATEGORY_3}}:* {{COMMA_SEPARATED_SKILLS}}

// --- PROFESSIONAL EXPERIENCE ---
#section("Professional Experience")

#role-header("{{COMPANY_NAME}}", "{{ROLE_TITLE}}", "{{LOCATION_OR_REMOTE}}", "{{START_DATE}} – {{END_DATE}}")
- *{{LEAD_IN_1}}:* {{ACTION_TASK_TOOL_RESULT_1}}
- *{{LEAD_IN_2}}:* {{ACTION_TASK_TOOL_RESULT_2}}
- *{{LEAD_IN_3}}:* {{ACTION_TASK_TOOL_RESULT_3}}

#role-header("{{PREV_COMPANY_NAME}}", "{{PREV_ROLE_TITLE}}", "{{PREV_LOCATION_OR_REMOTE}}", "{{PREV_START_DATE}} – {{PREV_END_DATE}}")
- *{{LEAD_IN_1}}:* {{ACTION_TASK_TOOL_RESULT_1}}
- *{{LEAD_IN_2}}:* {{ACTION_TASK_TOOL_RESULT_2}}

// --- PROJECTS ---
#section("Projects")
- *{{PROJECT_NAME}} ({{TECH_STACK}}):* {{PROJECT_IMPACT_AND_LINK_IF_VERIFIED}}

// --- EDUCATION ---
#section("Education")
- *{{UNIVERSITY_NAME}}* — {{DEGREE_NAME}} ({{LOCATION}} | {{DATES}})

// --- CERTIFICATIONS (optional: remove if empty) ---
#section("Certifications")
- *{{CERT_NAME}}* — {{ISSUER}} | {{VERIFY_URL_OR_YEAR}}

// --- LANGUAGES (optional: remove if not relevant) ---
#section("Languages")
- *{{LANGUAGE_1}}:* {{LEVEL_1}} | *{{LANGUAGE_2}}:* {{LEVEL_2}}
