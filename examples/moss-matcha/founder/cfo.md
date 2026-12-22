# CFO: Moss Matcha Bar

Written 2026-12-20 by the CFO department (founder-cfo). Inputs: `founder/numbers.json`, built only from the founder's numbers in `founder/ceo/charter.md` (sample inputs from the pack's example file: estimates, not quotes). The founder's price ($6.50) and ramp are kept. Every figure in this note is output of `unit_economics.py`, either on `founder/numbers.json` or on a what-if copy of it with the change named in the row. Lines marked *estimate* are the CFO's, not the founder's. Not financial, tax or legal advice: an accountant should check the structure, payroll costs (employer CPP/EI on the $15,500 labour line) and HST before any money moves.

## The CFO's note

**The margin.** Each cup leaves **$4.76** after its own costs (73% of the $6.50 price; variable cost $1.74). Fixed costs are $26,540 a month, so **break-even is 186 cups a day**. At the founder's plan of 383 cups a day the profit margin is **38%**, but the plan is never reached in year 1: the ramp ends at 292 a day in month 12, where the margin is **27%** (what-if: plan set to 292). On the founder's ramp, year 1 makes **$93,926** operating profit on $563,160 revenue, **$68,646** after the $25,280 startup spend, and the startup money is earned back in **month 8**. Every cup makes money; year 1 makes a profit, on these inputs.

**The line to watch: the ramp.** Volume moves the result far more than price or costs:

| what-if (founder's numbers unless stated) | break-even a day | year 1 operating profit | after startup | cash needed | payback |
| --- | ---: | ---: | ---: | ---: | --- |
| Base: founder's ramp 140 -> 292 | 186 | $93,926 | $68,646 | $34,092 | month 8 |
| Unit costs +15% | 197 | $71,313 | | | |
| Price -10% ($5.85) | 216 | $37,610 | | | |
| Volume -20% (ramp 112 -> 234) | 186 | $11,445 | -$13,835 | $49,187 | not in year 1 |
| Slow ramp: 140, 140, 150 ... 210 (reaches break-even only in month 8) | 186 | -$14,887 | -$40,167 | $50,288 | not in year 1 |
| Flat: 140 a day all year (month 1 never grows) | 186 | -$78,576 | -$103,856 | $103,856 | not in year 1 |

A 20% shortfall on every month wipes out 88% of the year 1 profit; a ramp that grows only half as fast loses money.

**Is the ramp realistic? The panel says it is optimistic.** The panel cannot size the ramp in cups (it gives no foot traffic or market count), but it can test its shape:
- Per 20 target buyers, month 1 cups are flat between pitches: first pitch 90% buy x 1.8 = about 32 cups; Moss Morning offer 65% x 2.6 = about 34 (`panel-v1/results.md`, `panel/results.md`). About 1.7 cups per target person per month.
- The founder's ramp doubles volume from month 1 (140) to month 12 (292), which needs buyers to visit more often after opening. The panel says the opposite: most buyers describe opening-week trials at $4.95 and then "an occasional treat, not a daily habit" at $6.50; the daily-regular group buys at 25% (1 of 4). Month 1 is also lifted by the opening week, so month 2 may fall, not rise.
- At 1.7 cups a month, the 383-a-day plan (11,490 cups a month) needs about 6,800 people in the habit; even at the offer's 2.6 cups per buyer, about 4,400 regular buyers. Nothing in the inputs shows that many people pass the shop.
- So the founder's ramp stays in `numbers.json`, and the slow, flat and -20% rows above are the panel-informed what-ifs. 20 simulated buyers are a hint, not evidence; a real pre-sale or pop-up count would replace this guess.

**The offer costs money the charter does not show (CFO estimates).** The Moss card, the guarantee, tasting shots, order-ahead and the opening week all lower the per-cup result, and the board's missing cost lines (insurance, POS, waste, marketing) are not in the charter. Run on a what-if copy with: blended price $6.25 (*estimate*: 25% of cups on the Moss card at $5.50), +$0.06 a cup for guarantee refunds/remakes and tasting shots (*estimate*, from `offer.md`'s ~$0.42 per first cup and first cups being a small share of all cups), +$0.05 a cup waste (*estimate*, 3% of ingredients and packaging), +$1,150 a month fixed (*estimates*: POS + order-ahead app $200, insurance $250, ongoing marketing $500, bookkeeping $200), and the opening week as a one-off $1,519 (980 cups at $1.55 less than $6.50):

| | founder's numbers | with the offer and missing lines (estimates) |
| --- | ---: | ---: |
| Contribution per cup | $4.76 | $4.40 |
| Break-even a day | 186 | 210 |
| Margin at plan (383) | 38% | 32% |
| Year 1 operating profit | $93,926 | $48,936 |
| After startup | $68,646 | $22,137 |
| Cash needed | $34,092 | $43,209 |
| Payback | month 8 | month 10 |
| Same, volume -20% | $11,445 | **-$27,307** (cash needed $65,714) |

The Moss card on its own costs about $0.25 a cup at a 25% share (with the other estimates, keeping $6.50 instead of $6.25 gives $70,596 year 1 vs $48,936); its upside is that 10 cups are paid upfront, which helps cash. If the card does not raise visit frequency, it is a discount, not an offer.

**HST.** Revenue here is before tax. Ontario adds 13% HST. If $6.50 is the menu price *including* HST, the business keeps about $5.75: break-even rises to 221 a day, year 1 falls to $28,946 operating ($3,666 after startup), cash needed $44,824, payback month 12.

**Cash.** On the founder's numbers the founder needs **$34,092** before it pays for itself (the startup spend plus the losses of months 1-2). The budget is about $40,000, leaving about $5,900, roughly a week of fixed costs. With the offer and the missing cost lines it is $43,209, **more than the budget**; with a 20% volume shortfall, $49,187 (founder's numbers) to $65,714 (with estimates).

**Three ways to improve the margin (each run as a what-if on the founder's numbers):**
1. **Price $6.95** (inside the panel's acceptable range, still below Neo's $7.45): contribution $5.21, break-even 170 a day, margin at plan 42%, year 1 $132,914, cash needed $29,938, payback month 6. Risk: the panel's main objection is already price at $6.50 for a daily drink.
2. **Cut labour by $2,000 a month until volume shows up** (fewer staff hours, as the board suggests): break-even 172 a day, margin at plan 40%, year 1 $117,926, cash needed $30,092, payback month 7. On the slow ramp it turns a $14,887 loss into a $9,113 operating profit.
3. **Matcha at $0.78 instead of $0.92 per 2g** (a 15% cheaper supplier quote, hypothetical): contribution $4.90, break-even 181 a day, margin at plan 40%, year 1 $106,056, payback month 7. The smallest lever; only worth it if taste holds, since quality is the pitch.

**The board's money conditions (`founder/board.md`).**
- "At least 3 months of fixed costs in reserve, or cut fixed costs until volume is proven": **not met.** Startup $25,280 + 3 x $26,540 = $104,900 against a budget of about $40,000. Lever 2 (labour) helps but does not close it.
- "Fill in the missing cost lines (insurance, POS, waste, marketing)": **partly met**, as CFO estimates only (above). Real quotes are needed; ops should confirm.

**Should this stop the company?** Not on unit economics: every cup makes money and break-even (186 a day) is well under capacity (600). The danger is cash plus demand: the budget barely covers the founder's own optimistic ramp, does not cover the offer's real costs, and the panel suggests the ramp is too steep. The CFO's recommendation (founder decision): do not sign the lease until a pop-up or pre-sale shows a real daily volume near break-even, and either raise cash to about $105,000 or cut fixed costs.

---

## Tool output: unit economics: Moss Matcha Bar (sample run: founder's charter numbers)

Every number below comes from the input file. Nothing is looked up or guessed.

## One cup

| line | per cup |
| --- | ---: |
| Price | $6.50 |
| Matcha (ceremonial, 2g) | -$0.92 |
| Oat milk | -$0.38 |
| Cup, lid, straw | -$0.24 |
| Card fees | -$0.20 |
| **Contribution** (what each cup leaves to pay the fixed costs) | **$4.76** (73%) |

## The margin that matters

Fixed costs: $26,540 a month (Labour $15,500, Rent + utilities $11,040).

- **Break-even: 186 cups a day.** Below that you lose money every month.
- **Profit margin at your plan** (383 a day): **38%** of every sale, after every cost.
- Capacity: 600 a day.

## Year 1, month by month

| month | cups a day | revenue | profit | cumulative (after $25,280 startup) |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 140 | $27,300 | -$6,548 | -$31,828 |
| 2 | 170 | $33,150 | -$2,264 | -$34,092 |
| 3 | 195 | $38,025 | $1,306 | -$32,786 |
| 4 | 215 | $41,925 | $4,162 | -$28,624 |
| 5 | 235 | $45,825 | $7,018 | -$21,606 |
| 6 | 250 | $48,750 | $9,160 | -$12,446 |
| 7 | 262 | $51,090 | $10,874 | -$1,572 |
| 8 | 272 | $53,040 | $12,302 | $10,729 |
| 9 | 280 | $54,600 | $13,444 | $24,173 |
| 10 | 287 | $55,965 | $14,444 | $38,617 |
| 11 | 290 | $56,550 | $14,872 | $53,489 |
| 12 | 292 | $56,940 | $15,158 | $68,646 |

- **Year 1 operating profit: $93,926** on $563,160 of revenue.
- After the $25,280 startup spend: $68,646.
- Startup money earned back: month 8.
- Cash you need before it pays for itself: **$34,092**.

## What if

| scenario | margin at plan | break-even a day | year 1 profit |
| --- | ---: | ---: | ---: |
| Base plan | 38% | 186 | $93,926 |
| Price -10% | 31% | 216 | $37,610 |
| Volume -20% | 29% | 186 | $11,445 |
| Unit costs +15% | 34% | 197 | $71,313 |

No red flags in these numbers. They are only as good as the inputs: check every cost against a real quote.


## Open questions for the founder

- **HST**: is $6.50 before or after 13% HST? If after, the business keeps about $5.75 a cup and every margin is lower (see the HST paragraph).
- **Real quotes**: every cost line is the pack's sample number, not a quote. Rent, labour, matcha and oat milk prices need real quotes before money moves.
- **Labour**: does $15,500 a month include employer CPP/EI, vacation pay and the founder's own pay? If the founder is unpaid, the profit is partly the founder's wage.
- **Missing cost lines**: insurance, POS and order-ahead app fees, waste, ongoing marketing, bookkeeping, licences/permits, repairs. The CFO estimated $1,150 a month and $0.11 a cup; real figures needed.
- **Moss card share**: what share of cups does the founder expect on the card? (CFO estimate: 25%.) And does the card expire? Unredeemed card balances are a liability until used.
- **Card fees**: a flat $0.20, or a percentage of the sale? At about 2.7% of $6.50 it would be $0.18, close enough, but it changes at other prices.
- **Foot traffic**: how many people pass the shop between 7am and 10am? Without it the ramp cannot be checked against anything but simulated buyers.
- **Cash**: can the founder raise money beyond the $40,000 budget, and how much? The founder's numbers need $34,092; the board asks for about $104,900.
- **Opening week**: keep $4.95 for 1 to 7 April 2027 (costs about $1,519), or a free tasting day instead?
