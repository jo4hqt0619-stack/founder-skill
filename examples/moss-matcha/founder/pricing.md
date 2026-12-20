# Pricing: Moss Matcha Bar

Written 2026-12-20 by the pricing department. Inputs: `founder/pricing-curve.md` (20 simulated buyers, `--quick` panel), `founder/competitors.md` (prices from search summaries, unverified), and the per-cup costs in `founder/ceo/charter.md`. `founder/numbers.json` does not exist yet (the CFO runs after pricing), so the CFO's `unit_economics.py` was **not** run; the margins below are hand calculations from the charter's per-cup costs and must be re-checked by the CFO.

This is a recommendation. The price is the founder's decision; `founder/pitch.md` is unchanged at $6.50.

## 1. The price: keep $6.50 for the core matcha latte (recommended, pending founder)

**Where it sits in the acceptable range.** The panel's range is **$3.52 to $7.48**; $6.50 is **inside**, in the upper part.

- It is above the indifference point (IPP $5.02) and exactly at the median "getting expensive" answer ($6.50). 17 of 20 buyers put "getting expensive" at or below $6.50; **none** put "too expensive" at or below it (lowest too-expensive answer: $7.50).
- So $6.50 is the price where buyers start to feel it but nobody walks away on price alone. That matches the panel's words: $6.50 makes it "a treat, not a daily drink" (see section 5).
- The tool reports OPP at the same $3.52 as PMC. That is an artefact of tightly clustered simulated answers (both crossings fall where the curves are near zero), not a real "optimal" price of $3.52. Do not read it as advice to charge $3.52.

**Against competitors** (matcha lattes, unverified prices, mixed sizes): Tim Hortons $3.99; Icha $4.90 (undated) to $7.40; Tsujiri $6.00 to $6.50 (older); Neo $7.45; Starbucks ~$7.65 (with topping); Matcha Haus $8.50 (flavoured); Matcha Tokyo $12.50. Specialist median ~$7.43. $6.50 is about $0.95 below the specialists on the same street (Neo) and $2.51 above Tim Hortons. It is a "specialist quality, a little cheaper" position, which is the only gap `competitors.md` found.

**Margin (hand calculation from the charter, not the CFO tool).** Variable cost per cup = matcha $0.92 + oat milk $0.38 + cup/lid/straw $0.24 + card fees $0.20 = **$1.74** (card fees treated as a flat $0.20 as the charter gives them; in reality they scale with price). Fixed costs per month = labour $15,500 + rent/utilities $11,040 = **$26,540**. 30 trading days.

| price | contribution / cup | gross margin | break-even cups / month | break-even cups / day | ramp month that first reaches it |
| ---: | ---: | ---: | ---: | ---: | --- |
| $4.95 (opening week) | $3.21 | 64.8% | 8,268 | 276 | month 9 (280) |
| $5.95 | $4.21 | 70.8% | 6,304 | 210 | month 4 (215) |
| **$6.50** | **$4.76** | **73.2%** | **5,576** | **186** | **month 3 (195)** |
| $6.95 | $5.21 | 75.0% | 5,094 | 170 | month 2 (170) |
| $7.45 | $5.71 | 76.6% | 4,648 | 155 | month 2 (170) |

Break-even here covers monthly running costs only, not the startup spend, sales tax, or any owner pay. No price on this list is below variable cost.

**Why not higher?** $6.95 reaches break-even a month earlier on the plan's ramp, and it is still inside the range. But 17 of 20 buyers already call $6.50 "getting expensive", the panel's biggest objection is price for a daily drink, and the business needs regulars (the plan assumes 383 cups/day while the panel averages 1.8 cups per buyer in month one). Raising the price makes the regular problem worse. Price is not the bottleneck; frequency is.

## 2. The ladder (proposal; sizes and contents need the founder)

| rung | what | price | reason to step up |
| --- | --- | ---: | --- |
| Good | Matcha latte, standard size, hot or iced | $6.50 | the core cup |
| Better | Large or a signature (e.g. a seasonal or flavoured matcha) | $7.25 | more drink or a treat; stays under the panel's PME ($7.48) and under Neo ($7.45) |
| Best (for regulars) | **Moss card: 10 lattes prepaid for $55** ($5.50 a cup), or a monthly pass if the CFO's numbers support it | $55 | answers "$6.50 every day adds up" and "no loyalty program"; turns trial buyers into regulars, which the volume plan needs |

At $5.50 the card cup still contributes about $3.76 (hand calculation). The card is a real, permanent price, not a discount that ends, so it does not train buyers to wait.

## 3. The opening offer

The charter's opening week at **$4.95** is above variable cost ($1.74) and above PMC ($3.52), so it is allowed by the rules. Recommendation, for the founder to decide:

- Keep the menu board at $6.50 from day one and show $4.95 as a clearly dated launch price: **"Opening week, 1 to 7 April 2027: $4.95."** Ending on a stated date avoids teaching buyers to wait for the next promo.
- Hand every opening-week buyer a Moss card offer (section 2) at the till, so the trial cup leads to a regular price, not back to "wait for a deal". The panel shows the $4.95 week drives trial (5 buyers cite price as their reason, most mention $4.95), but several say they would not return at $6.50 without a reason to.
- Cost of the week, roughly: $1.55 less contribution per cup than at $6.50. At the month-one ramp (140 cups/day) that is about $1,500 for 7 days, more if trial is busier.
- No "was $X" anchors: $6.50 has never been charged, so do not show "$6.50 → $4.95" as a discount from a past price; say "launch price".

## 4. What to test with real buyers (two prices inside the range)

Test **$5.95 vs $6.95** (both inside $3.52 to $7.48, either side of the current $6.50):

1. **Pre-sale before opening**: two landing pages, identical except price, each selling an opening-month 5-cup card (at 5 x $5.95 and 5 x $6.95). Same ad spend to each; compare paid pre-sales, not clicks. A small part of the $1,500 launch ad budget is enough.
2. **Menu board in weeks 2 to 5**: alternate weeks at $5.95 and $6.95 (posted as the week's price, never as a discount), and count cups per day and repeat visits on the card. Weather and ramp will add noise; run at least two weeks per price.
3. Record not just sales but **repeat rate per buyer**: the decision should go to the price that gives more regulars, because the plan depends on them.

Simulated answers chose these two prices; they are not proof of what Toronto buyers will pay.

## 5. The panel's top three price objections (verbatim, for marketing)

1. **"$6.50 every day adds up."** "$6.50 is steep for a drink I'd want most days. That's over $30 a week, so I'd keep making matcha at home and only buy here sometimes." (P006). Also P005, P009, P013, P014, P016, P020.
2. **"$6.50 for a takeaway with nowhere to sit."** "Six stools and mostly takeaway means I can't sit and work or hang out with friends there, and $6.50 with no loyalty program feels steep." (P003). Also P008, P015, P017, P018.
3. **"$6.50 to find out if it's actually good."** "I honestly don't know if I like matcha. I've had grassy, bitter ones, and $6.50 is a lot to pay to find out it tastes like lawn." (P010). And: "At $6.50 I'd want proof it's actually better than the matcha latte..." (P002). Also P012.

What answers them: the Moss card (1), a format or seating decision, or framing it honestly as a fast takeaway (2), and a free taste or small sample size plus a visible "what's in it" (2g ceremonial, oat milk, sweetener or not) (3).

## Open questions for the founder

- **Price decision**: keep $6.50 (recommended), or test $5.95 vs $6.95 first? Logged as pending founder; the pitch still says $6.50.
- **Cup size**: what size is the $6.50 cup? Competitor prices cannot be compared like for like without it, and the ladder's "large" depends on it.
- **Tax**: is $6.50 before or after 13% HST? If the menu price includes HST, the business keeps about $5.75 and every margin above is overstated.
- **Card fees**: flat $0.20 per cup, or a percentage of the price? It changes the margin at higher prices slightly.
- **Sweetener / extras**: is there syrup or a sweetener option, and is it extra? Buyers asked.
- **Moss card / pass**: does the founder want a prepaid card or a subscription at all? Needs the CFO to confirm the cash and margin effect.
- **Opening week**: keep $4.95 for exactly 1 to 7 April 2027, or swap for a free-sample day? (Charter value kept for now.)
