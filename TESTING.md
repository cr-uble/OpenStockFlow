# Verification

## 0.3.0 completed locally

- Extracted the existing 0.2.0 source archive and preserved its SQLite schema and API routes.
- Python 3.12: 23 backend/API tests passed, including FIFO, concurrent overselling, import, backup, reports, and API validation.
- Node: 8 frontend-model and synthetic-demo tests passed (period filters, stock/category search/sorting, revenue and negative contribution chart range, simulated product creation/edit, FIFO movement, no oversell, seed reconciliation and reset isolation).
- Browser JS and standalone embedded script syntax checked. Static HTML/JS references verified.
- The no-install demo fixture reconciles to the actual Python/SQLite report before any simulation changes.

## Not verified here

- The Chromium browser executable was unavailable. Actual rendered visual appearance, interactive browser smoke suite and mobile layout have not been verified in a browser. CI includes a real-browser workflow and updated screenshot harness.
- Docker runtime and Python 3.10/3.11/3.13 are not verified locally. CI includes checks.
- No independent security, accessibility or accounting audit.

Run `python -m unittest discover -v`, `node --test tests/frontend.test.cjs`, and follow docs/DEMO.md for browser verification.
