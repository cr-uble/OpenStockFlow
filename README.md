# OpenStockFlow

**Local-first inventory, FIFO cost accounting and profitability analytics for independent retailers and resellers.**

OpenStockFlow addresses a practical gap between ad hoc spreadsheets and heavyweight inventory systems: knowing what is in stock, what it cost, and how each sale contributes after inventory costs and selling fees. Data stays in a local SQLite file, with no required account, subscriptions, cloud infrastructure, telemetry or API keys.

**Status:** Version 0.3.0 release candidate · MIT licensed · Python 3.10+ · no runtime dependencies. This is an early-stage project with no verified adoption or external contributor history.

## What works

| Inventory | Profitability | Data and developer workflow |
| --- | --- | --- |
| Product/SKU catalog | FIFO cost of goods sold | Atomic CSV import and preview |
| Receipt lots and sale ledger | Product-level contribution | Inventory and ledger CSV export |
| Low-stock alerts | Daily revenue and contribution | Online SQLite backup CLI |
| Stock write-offs | Date filtering and contribution margin | Versioned local JSON API |
| Search, sort, category and low-stock filters | Inventory mix and interactive sales charts | Docker configuration and CI tests |

## Interface

The dashboard includes reporting-period presets, a two-series revenue/contribution chart with keyboard date inspection, product performance sorting, category drill-down, stock alerts, product detail drawers, modal forms, a filterable stock ledger, light/dark themes, and a responsive mobile layout. Charts show the latest 14 activity dates within the selected reporting period; financial totals cover the entire selected period.

## Quick start

Install Python 3.10 or newer, extract the release or clone the public repository after publication, and enter the folder containing this README.

```sh
python3 -m openstockflow
```

Windows: use `py -3 -m openstockflow` or `python -m openstockflow`.

Visit **http://127.0.0.1:8765** in your browser. Keep the terminal running; Ctrl+C stops it. The database defaults to `openstockflow.db`. Use `--db ./data/warehouse.db --port 8080` to change the database location or local port (then visit port 8080).

Optional local packaging: `python -m pip install .` then run `openstockflow`. No package has been published to a package index. Running directly from the source is supported and avoids a package installation.

### Demo with synthetic records

```sh
python demo.py
python -m openstockflow --db demo.db
```

For a no-install, interactive preview, download and open [examples/demo-preview.html](examples/demo-preview.html) in a browser. It uses the actual frontend with a separate in-memory synthetic simulation. Try adding/editing products, receiving stock, sales, write-offs, charts, date ranges, filters, and theme switching. Changes reset on reload. Import/export and persistent SQLite storage require the local app; the demo does not use real business records. The explicitly fictional warehouse demonstrates varying cost lots, sales, fees, write-offs and low-stock alerts. The demo refuses to overwrite an existing database. [Demo and screenshot instructions](docs/DEMO.md) explain how to capture dashboard, inventory, and mobile screenshots through Chromium; actual screenshots are not included because the browser executable was unavailable during release preparation.

### Docker (configuration included; local runtime unverified)

```sh
docker compose up --build
```

Visit http://127.0.0.1:8765. Compose uses a named volume for database persistence and publishes the port only to loopback. Stop with `docker compose down` (do **not** add `-v` unless you intentionally want to delete the data volume). Do not expose the container publicly. The supplied GitHub Actions job tests Docker build/start/health when run.

## Example workflow

1. Create SKU APPL-001, a refrigerator listed for $700.
2. Receive two units at $240 each and one at $275.
3. Sell one unit for $700 with $20 in total selling fees.
4. FIFO cost is $240; gross profit is $460, contribution is $440, and the remaining stock is two units valued at $515.
5. Use the overview to compare product-level contributions, or export inventory and the full stock ledger.

For product import, use [examples/products.csv](examples/products.csv). Paste CSV or choose a file, validate the preview, then commit. A duplicate SKU or invalid row prevents the whole import. Existing SKUs are never overwritten. Product-only imports do not create receipt lots; record stock separately.

## Accounting definitions

All monetary amounts use USD integer cents internally.

| Metric | Meaning |
| --- | --- |
| Revenue | Quantity sold × selling price per unit |
| COGS | Actual FIFO lot costs consumed by sales |
| Gross profit | Revenue − COGS |
| Contribution | Gross profit − selling fees − write-offs |
| Contribution margin | Contribution ÷ revenue, unavailable at zero revenue |
| Inventory value | Remaining lot quantities × historical unit costs |
| Stock purchases | Cost of receipts during the selected period |

Contribution is **not net income**: overhead, payroll, rent, taxes, refunds, depreciation and other expenses are not modeled. Date filters apply to financial totals, not current stock. The ledger shows the latest 100 movements in the UI; the CSV exports the full ledger. Receipts, sales and write-offs must be dated in nondecreasing order per SKU. Transaction corrections, editing past sales, and returns are planned, not implemented.

## Backup and upgrade

Before upgrading, create a new database backup:

```sh
python -m openstockflow --db warehouse.db --backup warehouse-backup.db
```

This uses SQLite's online backup API, verifies integrity and refuses to overwrite a destination. Stop the app before restoring a backup by copying it to the desired database path. 0.3 uses the same underlying schema as 0.1 and 0.2. Keep backups secure; CSV files are not restorable full backups.

## Contributing and testing

```sh
python -m unittest discover -v
```

23 backend/API tests passed during release preparation on Python 3.12, plus 8 Node frontend-model/demo-simulation tests. Run `node --test tests/frontend.test.cjs` to reproduce the additional checks. The included CI configuration also defines a Python matrix, browser workflow and Docker health check; these must be run after publication. See [TESTING.md](TESTING.md) for precise completed and pending checks.

- [Contributor onboarding](CONTRIBUTING.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Versioned API reference](docs/API.md)
- [Security and local-only limits](SECURITY.md)
- [Six-month roadmap](ROADMAP.md)
- [Claude Code project guidance](CLAUDE.md)
- [Release history](CHANGELOG.md)
- [GitHub publication steps](PUBLISHING.md)
- [Open-source application notes](docs/APPLICATION.md)

## Scope and privacy

No external services are required. The local application is not production multi-user software, an accounting system, or a tax system. It has no login, encryption at rest or remote access protection. Use it on a trusted machine only; never publish the server on a network. No independent security audit has been performed.

## License

MIT — see [LICENSE](LICENSE).
