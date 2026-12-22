"""Build ratio tables and charts from the consolidated CSVs in ../data.

Run from the repository root:
    python3 scripts/build_analysis.py

Outputs:
    analysis/ratios.csv
    charts/revenue_and_profit.png  (needs matplotlib)
"""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
OUT = os.path.join(ROOT, "analysis")
CHARTS = os.path.join(ROOT, "charts")


def load(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return {row["fiscal_year"]: row for row in csv.DictReader(f)}


def num(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def ratio(a, b):
    if a is None or b in (None, 0):
        return None
    return a / b


def main():
    income = load("income_statement_consolidated.csv")
    balance = load("balance_sheet_consolidated.csv")
    cash = load("cash_flow_consolidated.csv")
    years = sorted(income)

    rows = []
    prev_revenue = None
    for y in years:
        rev = num(income[y]["revenue_from_operations_cr"])
        owners = num(income[y]["profit_attributable_to_owners_cr"])
        total = num(income[y]["profit_total_incl_nci_cr"])
        equity = num(balance.get(y, {}).get("total_equity_incl_nci_cr"))
        assets = num(balance.get(y, {}).get("total_assets_cr"))
        borrowings = num(balance.get(y, {}).get("total_borrowings_cr"))
        cfo = num(cash.get(y, {}).get("cfo_cr"))

        rows.append({
            "fiscal_year": y,
            "revenue_growth_pct": None if prev_revenue is None else round(100 * (rev / prev_revenue - 1), 1),
            "owners_net_margin_pct": None if ratio(owners, rev) is None else round(100 * ratio(owners, rev), 1),
            "total_profit_margin_pct": None if ratio(total, rev) is None else round(100 * ratio(total, rev), 1),
            "return_on_closing_equity_pct": None if ratio(owners, equity) is None else round(100 * ratio(owners, equity), 1),
            "debt_to_equity_x": None if ratio(borrowings, equity) is None else round(ratio(borrowings, equity), 2),
            "debt_to_assets_pct": None if ratio(borrowings, assets) is None else round(100 * ratio(borrowings, assets), 1),
            "cfo_to_revenue_pct": None if ratio(cfo, rev) is None else round(100 * ratio(cfo, rev), 1),
        })
        prev_revenue = rev

    os.makedirs(OUT, exist_ok=True)
    fields = list(rows[0].keys())
    with open(os.path.join(OUT, "ratios.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to analysis/ratios.csv")

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed; skipping chart")
        return

    os.makedirs(CHARTS, exist_ok=True)
    x = years
    revenue = [num(income[y]["revenue_from_operations_cr"]) for y in x]
    owners = [num(income[y]["profit_attributable_to_owners_cr"]) for y in x]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(x, revenue, color="#4C72B0", label="Revenue from operations")
    ax.bar(x, owners, color="#DD8452", label="Profit attributable to owners")
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_title("Ramky Infrastructure: revenue and owners' profit (consolidated, Rs crore)")
    ax.set_ylabel("Rs crore")
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS, "revenue_and_profit.png"), dpi=150)
    print("Wrote charts/revenue_and_profit.png")


if __name__ == "__main__":
    main()
