# Ramky Infrastructure Ltd: Consolidated Financial Analysis, FY2020 to FY2026

A financial analysis of Ramky Infrastructure Limited (BSE: 533262, NSE: RAMKY), built from the company's published annual reports and results filings.

All figures are consolidated and in Rs crore unless noted. Fiscal year runs April to March.

This project uses public filings only. It contains no internal or confidential company information, and it is not affiliated with or endorsed by the company.

## Contents

| Path | What it holds |
|---|---|
| `data/income_statement_consolidated.csv` | Revenue, total income, profit (total and attributable to owners), EPS, FY2020 to FY2026 |
| `data/balance_sheet_consolidated.csv` | Total assets, total equity, total borrowings |
| `data/cash_flow_consolidated.csv` | Operating, investing and financing cash flows, with notes where figures were restated or not extracted |
| `analysis/ratios.csv` | Growth, margins, return on equity, leverage and cash conversion, generated from the data |
| `charts/revenue_and_profit.png` | Revenue and owners' profit by year |
| `scripts/build_analysis.py` | Rebuilds `analysis/` and `charts/` from `data/` |

To regenerate the analysis:

```
python3 scripts/build_analysis.py
```

## Key observations

- **Revenue** went from ₹1,056 crore in FY2021 to a peak of ₹2,161 crore in FY2024, then declined to ₹1,846 crore in FY2026.
- **Profit** swung widely. FY2023 owners' profit of ₹1,141 crore was far above the other years, and it comes with a balance sheet that rose sharply in equity. The source reports should be read to understand the drivers before drawing conclusions from FY2023 ratios.
- **Leverage fell sharply.** Borrowings went from about ₹2,124 crore in FY2022 to about ₹591 crore in FY2026, and debt to equity fell from about 5.3x to about 0.27x as equity rose.
- **Cash conversion is weak in some years.** Operating cash flow was negative in FY2026 (about ₹-262 crore) despite positive profit, while FY2023 operating cash flow was unusually high.

## Sources

Primary documents, all published by the company on BSE or NSE:

- Annual Report FY2020-21 (BSE, filed 3 August 2021)
- Annual Report FY2021-22 (BSE, filed 24 August 2022)
- Annual Report FY2023-24 (BSE, filed 5 September 2024)
- Annual Report FY2024-25 (BSE, filed 3 September 2025)
- Annual Report FY2025-26 (BSE, filed 4 September 2026; revised 19 September 2026)
- Year-end IndAS results for FY2025-26 (NSE, board meeting 27 May 2026)

Where a later report restates an earlier year, the restated figure is noted in the data files.

## Caveats

- **Restatements.** Subsidiaries merged into the parent, so prior years were restated in later reports. FY2025 basic EPS is 28.54 as originally reported and 27.28 as restated.
- **Net profit basis.** The "total" profit row includes non-controlling interests. The "owners" row is the figure most used for EPS.
- **Missing items.** FY2020 and FY2021 borrowings, and FY2023 financing and net cash flows, were not cleanly extracted from the PDFs. They are left blank rather than estimated.
- **Standalone vs consolidated.** These figures are consolidated. Standalone results differ materially, for example in H1 FY2026-27.
- **Not investment advice.** This is an educational analysis, not a recommendation.
