# Six-month development roadmap

Proposed plan starting when active maintenance begins. This roadmap is not a claim that any future work is complete or that a sponsorship has been granted.

| Month | Focus | Planned deliverables and exit criteria |
| --- | --- | --- |
| 1 | Reliability | Document schema upgrade strategy; add ledger reconciliation checks, backup restore drill, regression tests, and verified browser runs. Exit: repeatable receipt/sale/import/backup test suite in CI. |
| 2 | Corrections and data intake | Design reversible stock movements and returns; add validated receipt import with previews, duplicate detection, and failure rollback. Exit: mixed-cost return tests preserve quantities and cost basis. |
| 3 | Small-business reporting | Add product/channel margin, aging, stock-turn and landed-cost allocation reports. Exit: each metric reconciles to a known synthetic fixture, with clear definitions. |
| 4 | Integration foundations | Document API schema, define adapter interfaces, validate a local CSV adapter. Investigate authorized official marketplace integrations; do not promise unsupported platforms. Exit: one tested adapter and secure credential design. |
| 5 | Accessibility and developer ecosystem | Improve keyboard navigation, accessible error feedback, contributor tutorials and example fixtures. Exit: documented first-contribution workflow and accessibility audit with remediation list. |
| 6 | Stable release preparation | Profile database queries, run migration/rollback drills, review privacy and security, triage actual issues, publish release notes. Exit: reviewed release checklist; publish only when acceptance criteria pass. |

## Current release (0.3.0 candidate)

Implemented: FIFO inventory, ledger, product-level and daily analytics, product CSV preview/atomic import, online backup CLI, local versioned API, interactive chart dashboard, theme switching, searchable/sortable catalog and ledger, product drawers, simulated no-install demo, 23 backend/API tests plus 8 frontend-model tests, Docker configuration, issue templates and browser test harness. See TESTING.md for what has actually been verified.

## Proposed use of Claude

Claude Code could support architectural design, test generation, careful code review, security analysis and documentation across these milestones. The maintainer would review changes and preserve public development history. The project has no verified external adoption; community engagement should be measured only from actual GitHub activity after publication.
