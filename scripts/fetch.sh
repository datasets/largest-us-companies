#!/bin/sh
# Download SEC XBRL "frames" (one value per company for a calendar-aligned year) and the SEC ticker list into
# archive/raw/ (not committed). SEC asks for a User-Agent with a contact address.
set -eu
cd "$(dirname "$0")/../archive"
mkdir -p raw
UA="DataHub Research hello@datahub.io"
for c in Revenues RevenuesNetOfInterestExpense RevenueFromContractWithCustomerExcludingAssessedTax RevenueFromContractWithCustomerIncludingAssessedTax NetIncomeLoss NetIncomeLossAvailableToCommonStockholdersBasic ProfitLoss; do
  for y in CY2024 CY2025; do
    curl -sSf -A "$UA" -o "raw/$c-$y.json" "https://data.sec.gov/api/xbrl/frames/us-gaap/$c/USD/$y.json"
    sleep 0.3
  done
done
curl -sSf -A "$UA" -o raw/company_tickers_exchange.json https://www.sec.gov/files/company_tickers_exchange.json
shasum -a 256 raw/*.json > SHA256SUMS
