# Claude Code project guidance

OpenStockFlow is an early-stage MIT-licensed, local-first tool for independent retailers and resellers. This file documents a proposed AI-assisted maintenance workflow; it does not claim prior Claude usage, sponsorship, adoption, or external contributors.

## Start here

- Read README.md, ROADMAP.md, docs/ARCHITECTURE.md and SECURITY.md.
- Run `python -m unittest discover -v` before modifying source.
- Reproduce bugs using a temporary SQLite database or the synthetic demo.
- Prefer focused, reviewable changes. Ask for clarification if accounting semantics are uncertain.
- Never add a runtime dependency without documenting the need and tradeoff.

## Non-negotiable invariants

1. USD monetary values persist as integer cents, never binary floats.
2. Receipts create cost lots; sales/write-offs consume oldest lots first.
3. All multi-row inventory changes are atomic; no overselling or partial CSV imports.
4. Historical transaction prices/costs are immutable through normal workflows.
5. Preserve parameterized SQL, textContent-based DOM rendering, CSV formula defenses, and local-only network defaults.
6. Only add external integrations with official APIs, explicit authorization, secure secret handling and review.
7. Contribution is not net income; distinguish existing features from planned features.

## Expected workflow with Claude

- Plan, identify affected modules and acceptance tests.
- Add a failing focused test, implement the smallest safe change, then run all tests.
- For UI changes, run the optional browser smoke suite; capture screenshots from actual synthetic data.
- Review changes for privacy, accessibility, accounting reconciliation, error handling and dependency risks.
- Update public documentation and CHANGELOG, keeping unverified work clearly identified.
- Maintain a human review step before GitHub publication, dependency upgrades, migrations or releases.

## Six-month goals

See ROADMAP.md for measurable deliverables and exit criteria. The proposed use of Claude includes architecture review, test design, debugging, security threat modeling, documentation, and contributor onboarding. Record actual work through normal commits and release notes; never fabricate history or metrics.
