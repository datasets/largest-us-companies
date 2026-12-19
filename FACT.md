# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections, statistics as st
r=list(csv.DictReader(open('data/largest-us-companies.csv')))
print([(x['rank'], x['ticker'], round(int(x['revenue_usd'])/1e9,1), x['fiscal_year_end']) for x in r[:4]])
nv=[x for x in r if x['ticker']=='NVDA'][0]; print(nv['rank'], nv['revenue_usd'], nv['revenue_growth_pct'])
print(st.median(float(x['revenue_growth_pct']) for x in r if x['revenue_growth_pct']))
print(sum(int(x['revenue_usd']) for x in r)/1e12, sum(int(x['net_income_usd']) for x in r if x['net_income_usd'])/1e12)
n=[(int(x['net_income_usd']), x['company']) for x in r if x['net_income_usd']]; print(max(n), min(n), sum(v<0 for v,_ in n))
print(collections.Counter(x['state'] for x in r).most_common(3), r[-1]['revenue_usd'])
PY
```

Expected: AMZN 716.9 (2025-12-31), WMT 713.2 (2026-01-31), UNH 447.6, AAPL 416.2 (2025-09-27). NVDA rank 15, $215.9bn, +65.5% (FY to 2026-01-25). Median growth 5.3%. Total revenue $19.67tn; net income $2.06tn. Max NI Alphabet $132.2bn; min Ford -$8.18bn; 51 losses. TX 63, CA 58, NY 52. WFC 83.7, MS 70.6, GS 58.3, AXP 72.2, SYY 84.6 now in; PAGP and SUNC excluded as duplicates. 500th revenue $6.9bn.
