// ATS-safe single-column Typst cover letter template (3–4 short paragraphs, ~200–300 words).
// Note when filling placeholders:
// - Escape "@" as "\@" (or use #link("mailto:user@example.com")[user\@example.com])
// - Escape "$" as "\$" (otherwise "$" starts math mode in Typst)
// - Keep contact info in the main body (never inside page header/footer)

#set page(
  paper: "us-letter",
  margin: (x: 0.75in, top: 0.65in, bottom: 0.65in),
)

#set text(
  font: ("Calibri", "Arial"),
  size: 10.5pt,
  fill: rgb("#111111"),
)

#set par(
  leading: 0.62em,
  spacing: 1.15em,
  justify: false,
)

// --- HEADER (in main body for ATS compatibility) ---
#block(
  width: 100%,
  below: 1.4em,
  inset: (bottom: 7pt),
  stroke: (bottom: 0.75pt + rgb("#111111")),
)[
  #align(center)[
    #text(size: 16pt, weight: "bold")[{{FULL_NAME}}]
    #v(0.55em, weak: true)
    #text(size: 9pt, fill: rgb("#444444"))[
      {{LOCATION}} | {{LINKEDIN_URL}} | {{GITHUB_URL}} | {{PORTFOLIO_URL}} | {{PHONE}} | {{EMAIL_OR_MAILTO}}
    ]
  ]
]

{{DATE}}

Dear {{COMPANY_NAME}} Hiring Team,

{{OPENING_HOOK_ROLE_AND_FIT}}

{{BODY_PARAGRAPH_1_RELEVANT_EXPERIENCE_AND_PROOF}}

{{BODY_PARAGRAPH_2_SECOND_PROOF_AND_WHY_THIS_ROLE}}

{{CLOSING_AVAILABILITY_AND_CALL_TO_ACTION}}

Sincerely, \
#strong[{{FULL_NAME}}] \
#text(size: 9.5pt, fill: rgb("#444444"))[{{EMAIL_OR_MAILTO}} | {{PHONE}} | {{LINKEDIN_URL}} | {{GITHUB_URL}} | {{PORTFOLIO_URL}}]
