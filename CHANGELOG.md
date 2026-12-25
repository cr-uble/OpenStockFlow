# Changelog

## 0.3.0 — dashboard and interaction upgrade

- Redesigned dashboard, navigation, inventory and ledger with light/dark themes and responsive layout.
- Added interactive chart inspection, reporting presets, ranking, category drill-down and stock alerts.
- Added product details drawer, modal catalog/stock workflows and filtered/sortable tables.
- Added fully interactive synthetic-only HTML demo, frontend view-model helpers and 8 JavaScript tests.
- Existing SQLite schema and API behaviors preserved; CSV import/export remain in the live application.

## 0.2.0 — upgraded release candidate

- Added versioned API with product, ledger, analytics, health and report endpoints.
- Product-level and daily contribution analytics.
- Responsive dashboard, low-stock filters and CSV import preview/commit.
- Atomic CSV creation with validation and duplicate detection.
- Online backup CLI with no-overwrite and integrity check.
- Split CLI/transport modules; kept existing SQLite schema.
- Added Docker/Compose, Python package metadata, issue templates, contribution workflow, explicit Claude Code guidance, roadmap and expanded tests.
- Added reproducible synthetic demo browser smoke and screenshot harness. See TESTING.md for verification limitations.

## 0.1.0 — initial release candidate

- Initial product catalog, receipt/sale/write-off FIFO ledger, reports and CSV export.
- 13 automated tests, basic local web interface, MIT license and development documentation.
