Amazon took in $717 billion of revenue in 2025, just ahead of Walmart's $713 billion. The 500 largest US-headquartered companies listed on US exchanges, ranked by 2025 revenue from their SEC filings, with growth and net income. Built from the SEC's XBRL financial data.

This is a frozen snapshot, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Amazon edges past Walmart.** Amazon's 2025 revenue was $717 billion; Walmart's, for the year to January 2026, $713 billion. UnitedHealth ($448 billion) and Apple ($416 billion) come next.
- **Nvidia is the fastest climber at the top.** Its revenue grew 65% to $216 billion in the year to January 2026, putting it 15th. The median company grew 5%.
- **The 500 took in nearly $20 trillion** and made $2.1 trillion in net income. Alphabet earned the most ($132 billion); 51 of the 500 made a loss, the largest Ford's ($8 billion).
- **Texas has the most headquarters** (63), ahead of California (58) and New York (52).

## Data

### data/largest-us-companies.csv

One row per company (500 rows): rank, name as filed, ticker and exchange, SEC CIK, state, end of the fiscal year counted as 2025, revenue, prior-year revenue and growth, net income, and the accounting concept the revenue figure comes from. The 500th company had revenue of $6.9 billion.

## How it is built

- **Years.** The SEC's XBRL "frames" give one figure per company for a calendar-aligned year: 2025 is the fiscal year the SEC assigns to calendar 2025, usually the one ending nearest 31 December, so Walmart's year to January 2026 and Apple's to September 2025 both count as 2025.
- **Revenue.** Companies tag revenue under different US GAAP concepts. The figure is total Revenues where the company reports it, then revenues net of interest expense (how most banks report), then revenue from contracts with customers.
- **Who is in.** Companies whose shares are listed on the NYSE, Nasdaq, Cboe or the Texas Stock Exchange in the SEC's ticker list (Exxon Mobil and Sysco added by hand: their tickers now belong to new holding companies) and whose business address is in the US, as in the Fortune 500. Where a listed parent and its listed partnership report the same accounts (Plains, Sunoco), the company is counted once; Athene, wholly owned by Apollo with only preferred shares listed, is left out. Companies that file only IFRS accounts, private companies and companies listed only over the counter are not included.

## Caveats

- **Not the Fortune 500.** Fortune uses its own revenue definitions and includes private companies such as Publix, so ranks and totals differ.
- **Some figures overlap.** A few listed units are also inside a listed parent's figures (MPLX in Marathon Petroleum, Cheniere Energy Partners in Cheniere, CVR Energy in Icahn Enterprises, Sunoco in Energy Transfer, CNA Financial in Loews), so the total counts some revenue twice.
- **Some companies are missing** because their filings have no 2025 figure in the SEC's frames, among them Paramount Skydance, L3Harris, Truist, Synchrony, Xcel Energy and Western Digital; none had more than $40 billion of revenue.
- **Gross figures.** Some revenue is gross sales, as tagged: Galaxy Digital's $60 billion counts the full value of crypto assets it sold.
- **Filing errors.** Figures are as tagged in filings. Net income is left empty where the tag is clearly mis-scaled (one company).

## Source and licence

Source: US Securities and Exchange Commission, EDGAR XBRL frames API (concepts Revenues, RevenuesNetOfInterestExpense, RevenueFromContractWithCustomerExcludingAssessedTax, RevenueFromContractWithCustomerIncludingAssessedTax, NetIncomeLoss, NetIncomeLossAvailableToCommonStockholdersBasic and ProfitLoss for 2024 and 2025) and the SEC company tickers and exchanges list, downloaded 19 December 2026. `archive/SHA256SUMS` records the downloaded files; `scripts/fetch.sh` fetches them again.

Licence: public domain. These are facts from public SEC filings, which the SEC distributes without restriction; facts are not copyrightable.

## Upkeep

Frozen snapshot. To update after the 2026 annual reports, change CY2025 to CY2026 in `scripts/fetch.sh` and `scripts/build.py`, run both and update the figures quoted here.
