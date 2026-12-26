# Serial Acquirer Screen

Reference file for `idea-generation`. Read it before running the serial acquirer screen, and when a name from another screen turns out to get most of its growth from acquisitions.

The screen answers one question: does the company buy growth with its own cash, at a sensible price, on top of a business that also grows by itself? Reported growth cannot answer it, because debt and new shares buy growth too.

## Who qualifies

Either test is enough:

- three or more acquisitions completed in the last three fiscal years
- acquisitions supplied more than half of LTM revenue growth

One large merger does not make a serial acquirer.

## Inputs

Use LTM figures, with the latest fiscal year beside them. Period, sourcing and freshness rules come from `research-conventions`.

| Input | Definition | Common mistake |
|---|---|---|
| EBITA | operating profit before deal and listing costs, plus amortization of intangibles | adding back share-based pay; it stays in as a cost |
| Operating cash flow | net cash from operating activities, after tax paid | using the pre-tax "cash generated from operations" line |
| Prior claims | capex, lease payments, interest, dividends, and net share purchases for employee plans | counting twice: US GAAP already deducts interest and operating lease cost in operating cash flow, while IFRS filers often show both in financing |
| Debt-like claims (`D`) | net debt, unpaid contingent consideration, lease liabilities, and put options held by minority owners | stopping at reported net debt, which leaves out earn-outs still owed |
| Purchase multiple (`m`) | full price including the maximum earn-out, divided by EBITA at purchase | quoting the upfront multiple alone, or comparing a multiple of EBITDA with one of EBITA |
| Organic growth | constant currency, as the company defines it; say whether it is revenue or profit | using the best year; take the lower of the latest period and the three-year average |
| Current multiple | (market cap + `D`) / EBITA | a stale price |
| Trough multiple | the same ratio at the 52-week low price, or 85% of the current multiple if that is lower | testing only the current multiple and higher |

## The four numbers

1. **Cash conversion** = operating cash flow / EBITA **of the same period**. Dividing by the prior year's EBITA flatters any company that is growing.
2. **Self-funded capacity** (`a`) = cash conversion - prior claims / EBITA. If it is negative, use zero: the company has no cash of its own for deals.
3. **Bought growth** = `a` / `m`.
4. **Organic growth**, as defined above.

EBITA growth `g` = organic growth + bought growth.

A popular version multiplies cash conversion by the share of cash flow reinvested, then by the yield on the price paid. Operating cash flow cancels out of the first two terms, which leaves acquisition spend / prior-year EBITA. That version gives the same credit to deals paid for with debt as to deals paid for with cash, and a weak conversion figure never shows up in the answer. Do not rank on it.

## The six cases

Run three organic growth rates against two exit multiples, and show all six results.

| Organic growth | Exit at current multiple | Exit at trough multiple |
|---|---|---|
| Reported (lower of latest period and three-year average) | | |
| Flat: 0% | | **rank on this cell** |
| Shrinking: -5%, or the worst reported year if that is lower | | |

For each cell, over 10 years (`X` is the exit multiple):

```
price_10 = (X * EBITA * (1 + g)^10 - D) / shares
return   = (price_10 / price_today)^(1/10) - 1 + dividend yield
```

If `price_10` is zero or below, write "equity wiped out" instead of a return.

The cases hold debt-like claims and the share count flat, because deals are paid for in cash the company already has. If you count deals paid for in shares, add both the profit bought and the shares issued. Counting one without the other biases the answer.

Then show what the price already assumes, for a hurdle rate `h` (10% unless the user sets one):

```
g_needed       = (((1 + h - dividend yield)^10 * market cap + D) / (X * EBITA))^(1/10) - 1
organic_needed = g_needed - bought growth
```

Compare `organic_needed` with reported organic growth. That gap is the debate about the stock.

The company's actual pace of buying can be shown as a separate line. Put the net debt / EBITDA it leads to by year five beside it, and never rank on it. An exit multiple above today's appears only next to the six cases, never in place of one.

## Gates

These cut-offs are starting defaults, `draft` until the user confirms them.

| Gate | Default | What a failure means |
|---|---|---|
| Cash conversion | at least 80%, LTM | profit is not turning into cash; name the cause (terms at acquired companies, tax timing) and when it should reverse |
| Self-funding | acquisition cash + prior claims no more than operating cash flow, over three fiscal years | growth depends on lenders or new shares |
| Leverage | (net debt + contingent consideration) / EBITDA no more than 2.5x, and inside the covenant | the next deal needs permission |
| Price gap | purchase multiple below the company's own multiple, both on the same profit measure | deals no longer add value on day one |
| Organic growth | at or above 0% in the latest period | buying hides a shrinking base |
| Durability | no unexplained failure in the section below | bought profit may not last |

A name that fails two or more gates is dropped, or stays with a sentence saying why. Do not average the gates into a score.

## When the price paid is not disclosed

Most acquirers do not publish it. Work down this list and say which step you used:

1. The announcement: price and target profit.
2. The business combinations note: consideration against the profit contributed, annualized for the months owned.
3. The growth bridge over three or more years: acquisition cash divided by the EBITA that acquisitions added.
4. A range from peers that do disclose, labelled as an assumption. Run the cases at both ends.

At step 4 the name cannot rise above `screen-grade`.

## Does bought profit last?

The cases assume it does. That is safest where customers are tied to a product, and weakest where they are tied to people, as in consulting, agencies, brokerage and staffing. Check:

- organic growth of acquired businesses after the earn-out ends
- whether sellers and key staff stay after they are paid
- lost or completed work as a share of the prior-period revenue, where a revenue bridge is given
- goodwill impairments, and earn-outs released because targets were missed

If none of these is disclosed, say so, and treat the shrinking case as a live outcome rather than a tail.

## Live offers

If the company has received an offer or confirmed talks, take it out of the ranking and list it separately. Until the outcome is known, the price reflects the odds of a deal, not 10 years of growth. Show the undisturbed price, the deadline, and the break-even probability:

```
break-even probability = (price today - undisturbed price) / (offer price - undisturbed price)
```

If no offer price is public, show the result for a range of prices and label it an assumption.

## Output

Add these rows to the Step 4 table for each name:

| Metric | Value |
|---|---|
| Organic growth, and share of growth that was bought | |
| Cash conversion, LTM and latest fiscal year | |
| Self-funded capacity (% of EBITA) | |
| Purchase multiple, and which step it came from | |
| Return: flat case at trough multiple | |
| Range across the six cases | |
| Organic growth needed for the hurdle, current and trough multiple | |
| Gates failed | |

## Worked example

This is an arithmetic check, not current data. Pull fresh figures before using the name. Elixirr International (ELIX.L), GBP millions, priced at 590p on 2026-12-24. LTM to 30 June 2026 = FY2025 + H1 2026 - H1 2025.

| Step | FY2025 | LTM |
|---|---|---|
| EBITA | 37.6 | 43.2 |
| Operating cash flow after tax | 33.0 | 27.0 |
| Prior claims: capex, interest, leases, dividends, net employee share purchases | 25.5 | 19.8 |
| Cash conversion | 88% | 63% |
| Self-funded capacity | 20% | 17% |
| Bought growth at a 7.2x purchase multiple | 2.8% | 2.3% |
| (Acquisition cash + prior claims) / operating cash flow | 1.9x | 2.8x |

Market cap 300.0 + `D` 85.9 (net debt 56.5, contingent consideration 24.8, leases 4.6) = 385.9, or 8.9x EBITA. At the 440p low it is 7.2x. Dividend yield is 3.8%. On the LTM column, from unrounded inputs:

| Organic growth | EBITA growth | Exit at 8.9x | Exit at 7.2x |
|---|---|---|---|
| +5% (H1 2026, the latest period) | 7.3% | 12.6% | 9.9% |
| 0% | 2.3% | 6.7% | **4.0%** |
| -5% | -2.7% | 0.2% | -2.9% |

- **Organic growth needed for 10%**: 2.7% at 8.9x, 5.1% at 7.2x, against 5% reported.
- **Gates failed**: cash conversion and self-funding. The price gap is a narrow pass: the 7.2x purchase multiple is on EBITDA, and the company itself trades at 7.7x on that measure.
- **Live offer**: talks with ICG were confirmed on 2026-12-11, so the name is listed separately and not ranked. From an undisturbed 464p, an assumed 650p offer breaks even at a 68% probability.

The popular version described above gives 35.0% EBITA growth for FY2025 on the same company. Bought growth is where the two part: 19.7% there, against 2.8% from the company's own cash.

Sources: FY2025 results (RNS, 2026-04-20); H1 2026 results (RNS, 2026-09-21); IBKR prices. The popular version, the purchase multiples (company figures it quotes) and the starting idea for this screen come from the [Elixirr deep dive](https://multibaggerideas.substack.com/p/happy-christmas-a-free-serial-acquirer) in Multibagger Ideas, 2026-12-25.
