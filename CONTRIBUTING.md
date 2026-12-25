# Contributing to OpenStockFlow

Contributions are welcome. This repository is an initial release candidate, not an established contributor community.

## Get started

1. Fork the public repository once it is published and clone your fork.
2. Create a focused branch, e.g. `git switch -c fix/receipt-validation`.
3. Run `python3 -m unittest discover -v`.
4. Implement the smallest useful change; add tests for new behavior or regressions.
5. Update README or other documentation if behavior changes.
6. Run tests again and open a pull request describing the motivation, implementation, tests and limitations.

Please use readable Python and JavaScript, standard library APIs where practical, and integer cents for money. Preserve parameterized SQL, transaction atomicity, FIFO consistency, CSV escaping, and safe DOM insertion. Avoid new runtime dependencies unless justified. Do not include real customer information, keys, private databases, or credentials in issues or pull requests.

## Good first contributions

- Improve keyboard navigation and screen-reader feedback.
- Add a test for mixed receipt costs or unusual valid SKU characters.
- Improve the onboarding documentation for Windows and macOS.
- Suggest clear transaction-correction workflows.

## Reporting bugs

Include the application version, operating system and Python version, steps to reproduce using synthetic test data, expected behavior, and actual behavior.

## Collaboration and licensing

Be respectful, constructive, and inclusive. Never harass contributors or disclose their private information. By contributing, you agree that your contribution may be distributed under the project's MIT license; submit only work you have the right to license.

## First contribution walkthrough

Run the demo in a dedicated database; pick a focused issue and write an acceptance test using temporary records. Avoid committing databases, private CSV exports or screenshots that contain real data. Changes to the FIFO ledger require reconciliation tests and review of accounting implications.

For UI changes, see docs/DEMO.md for the optional Chromium smoke test. For transport work read docs/API.md. For design and AI-assisted maintenance review docs/ARCHITECTURE.md and CLAUDE.md. Declare material AI assistance according to the repository's agreed contribution practices; review all generated changes.
