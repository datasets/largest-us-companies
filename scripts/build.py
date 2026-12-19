"""Build data/largest-us-companies.csv: the 500 largest US-headquartered, US-listed companies by revenue in 2025,
from SEC XBRL frames in archive/raw/ (run scripts/fetch.sh first).
    python3 scripts/build.py        (standard library only)

- Frames give one value per company for a calendar-aligned year: CY2025 holds the fiscal year the SEC assigns to
  calendar 2025, usually the one ending nearest 31 December (Walmart's year to January 2026, Apple's to September 2025).
- Revenue is the first of four us-gaap concepts the company reports for that frame, in REVENUE order: total
  Revenues, else RevenuesNetOfInterestExpense (banks), else RevenueFromContractWithCustomerExcludingAssessedTax, else ...IncludingAssessedTax. Companies tag
  different ones; taking the largest instead would let a mis-scaled tag win (one filer's contract revenue is
  tagged 1,000 times too large).
- Listed: the company's CIK is in the SEC ticker list on a US exchange (EXCHANGES), plus ALIASES for companies whose
  ticker has moved to a new holding company that has not yet filed an annual report.
- Net income: NetIncomeLoss, else NetIncomeLossAvailableToCommonStockholdersBasic, else ProfitLoss, skipping
  mis-scaled values.
- US-headquartered: the frame's location code starts with "US-" (Fortune 500 practice).
Stops if a frame file is missing or fewer than 500 companies qualify.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ROOT / "archive" / "raw"
REVENUE = ["Revenues", "RevenuesNetOfInterestExpense", "RevenueFromContractWithCustomerExcludingAssessedTax",
           "RevenueFromContractWithCustomerIncludingAssessedTax"]
EXCHANGES = {"NYSE", "Nasdaq", "CBOE", "TXSE"}
ALIASES = {34088: ("XOM", "NYSE"),  # Exxon Mobil: XOM now maps to ExxonMobil Holdings Corp (CIK 2115436)
           96021: ("SYY", "NYSE")}  # Sysco: SYY now maps to Sysco Holdings Corp (CIK 2134688)
# Listed units whose parent, also listed, reports the same consolidated accounts: counted once, as the parent.
EXCLUDE = {1581990: "Plains GP Holdings (same accounts as Plains All American)", 2089661: "SunocoCorp (same accounts as Sunoco LP)",
           1527469: "Athene Holding (wholly owned by Apollo; only preferred shares trade)"}
# Primary listing where the SEC list gives a secondary one.
PRIMARY_EXCHANGE = {"ET": "NYSE", "SUN": "NYSE"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def frame(concept, year):
    path = RAW / f"{concept}-{year}.json"
    if not path.exists():
        fail(f"missing {path.name}")
    return json.loads(path.read_text())["data"]


listed = {}
for cik, _name, ticker, exchange in json.loads((RAW / "company_tickers_exchange.json").read_text())["data"]:
    if exchange in EXCHANGES:
        listed.setdefault(cik, (ticker, exchange))
listed.update(ALIASES)


def revenue(year):
    best = {}
    for c in REVENUE:
        for d in frame(c, year):
            if d["cik"] in listed and d["cik"] not in EXCLUDE and d["cik"] not in best:
                best[d["cik"]] = {**d, "concept": c}
    return best


rev25, rev24 = revenue("CY2025"), revenue("CY2024")
# Some frame rows carry location "-": use the company's location from any other frame instead.
LOC = {}
for c in REVENUE + ["NetIncomeLoss", "ProfitLoss"]:
    for y in ("CY2025", "CY2024"):
        for d in frame(c, y):
            if len(d["loc"]) > 3:
                LOC.setdefault(d["cik"], d["loc"])
for d in rev25.values():
    if len(d["loc"]) <= 3:
        d["loc"] = LOC.get(d["cik"], d["loc"])
# Prior-year revenue in the same concept as 2025 where the company reported it, so growth compares like with like.
prior_same = {(d["cik"], c): d["val"] for c in REVENUE for d in frame(c, "CY2024")}
# Net income: NetIncomeLoss, else income available to common shareholders, else ProfitLoss (includes minority
# interests). A value under $1 million, or above twice revenue, is a mis-scaled tag (some filers tag millions as
# dollars) and is skipped for the next concept; if none is plausible the cell stays empty.
NET_INCOME = ["NetIncomeLoss", "NetIncomeLossAvailableToCommonStockholdersBasic", "ProfitLoss"]
ni_by = {c: {d["cik"]: d["val"] for d in frame(c, "CY2025")} for c in NET_INCOME}


def net_income(cik, revenue):
    for c in NET_INCOME:
        v = ni_by[c].get(cik)
        if v is not None and 1e6 <= abs(v) <= 2 * revenue:
            return v
    return ""
rows = [d for d in rev25.values() if d["loc"].startswith("US-")]
rows.sort(key=lambda d: -d["val"])
if len(rows) < 500:
    fail(f"only {len(rows)} companies")
out = []
for rank, d in enumerate(rows[:500], 1):
    prev = prior_same.get((d["cik"], d["concept"])) or rev24.get(d["cik"], {}).get("val")
    out.append({"rank": rank, "company": " ".join(d["entityName"].split()), "ticker": listed[d["cik"]][0],
                "exchange": PRIMARY_EXCHANGE.get(listed[d["cik"]][0], listed[d["cik"]][1]), "cik": d["cik"],
                "state": d["loc"][3:], "fiscal_year_end": d["end"], "revenue_usd": d["val"], "revenue_prior_year_usd": prev or "",
                "revenue_growth_pct": f"{100 * (d['val'] / prev - 1):.1f}" if prev else "", "net_income_usd": net_income(d["cik"], d["val"]),
                "revenue_concept": d["concept"]})
with open(ROOT / "data" / "largest-us-companies.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/largest-us-companies.csv: {len(out)} rows; 500th revenue {out[-1]['revenue_usd'] / 1e9:.1f} bn")
