# Operations: Moss Matcha Bar

Written 2026-12-20 by the operations department (founder-ops). Inputs: `founder/idea.md`, `founder/offer.md`, `founder/numbers.json`, `founder/cfo.md`, `founder/board.md` (Product lens), `founder/customer.json`, `founder/ceo/charter.md`. Place: Toronto, King St W (Ontario, Canada). Launch date in the charter: 2027-04-01 (sample).

**How to read this.** This is a demonstration run on the founder pack's sample numbers. The network blocked most supplier and government pages; what is below comes from web search summaries, not pages I could open and read. Every outside fact is marked:
- **[search]** seen in search-result summaries on the date above, page not opened: confirm on the linked page.
- **[assumption]** an ops planning assumption, not a fact: replace with a measurement or quote.
- **[not verified]** I could not find it: the "where to check" says who to ask.

No supplier, price or permit rule here is invented. `founder/numbers.json` was **not** changed (the CEO's instruction); the cost changes the CFO should make are listed at the end.

---

## The headline

- **Peak demand to plan for: about 77 cups in the busiest hour at the plan of 383 a day; about 58 at month 12 of the ramp (292 a day); about 28 in month 1 (140 a day).** [assumption: the busiest hour carries 20% of a weekday's cups. Nobody has counted King St W foot traffic; replace with a real count.]
- **Station target: 90 cups an hour with three people at the rush** (till/order-ahead, matcha, milk and hand-off), to leave headroom over 77. **This figure is not measured.** It is the number the timed trial (SOP 6) has to prove or disprove before a lease is signed, as the board's Product lens asks.
- **Biggest operational risk: the 7:30 to 9:30 rush.** Whisked matcha is a per-cup manual step; if one station cannot hold about 40 seconds a drink to a consistent standard, the line grows, order-ahead pickups go late, and the 4-times-a-week buyer goes back to the coffee shop next door. Second: **the oat milk cost in `numbers.json` ($0.38 a cup) looks low** next to every public price found (see Suppliers).
- **The "capacity 600 a day" in `numbers.json` has no source** and has not been timed. It should be replaced by the trial result (cups an hour at peak, times the shape of the day).
- **Weekday mix matters.** `customer.json` says the target "works from home three days a week", and the plan counts 30 trading days a month including weekends, when there is no commuter rush. Rush volume will swing a lot by day of the week; staff for Tuesday to Thursday, not for the average.

---

## Step 1: the daily cycle

Open 7:00 to 18:00, 30 trading days a month. (C) = the customer sees it.

| time | step | who | notes |
| --- | --- | --- | --- |
| 6:15 | Arrive, alarm off, hand wash, check fridge temperatures and log them | opener | temperatures logged daily for the health inspector [assumption: confirm the log Toronto Public Health expects] |
| 6:20 | Receive deliveries (oat milk, cups, matcha on weekly order), check dates and temperatures, rotate stock (first in, first out) | opener | delivery windows set with each supplier before 6:45 |
| 6:30 | Prep: sift the day's first matcha portions into lidded containers, fill ice, set the whisking station and the pickup shelf, chill oat milk | opener | matcha is sifted in advance; it is never whisked in advance unless the trial proves held matcha tastes the same (see SOP 6) |
| 6:45 | POS on, order-ahead on, card terminal test transaction, float counted | opener | |
| 6:55 | Taste check: make one hot and one iced cup, taste against the recipe card; if off, fix before opening | opener + rush person | the daily consistency check the board asked for |
| 7:00 | Open (C) | | |
| 7:00-10:00 | Rush service (C): order at till or ahead, whisk, milk, hand-off, tasting shots on request, first-cup guarantee | 3 people | SOP 2 |
| 10:00-15:00 | Mid-day service (C), restock, clean as you go, re-sift matcha for the afternoon | 2 people | |
| 15:00-18:00 | Afternoon service (C), start closing prep at 17:30 | 1-2 people | |
| 18:00 | Close the door (C), turn off order-ahead at 17:45 | closer | |
| 18:00-18:45 | Clean, cash up, count stock, place reorders, log waste | closer | SOP 4, SOP 5 |

Customer-facing journey (board condition "design the whole journey"):

| moment | what happens | who owns it |
| --- | --- | --- |
| Sidewalk | Sign showing the drink, the price ($6.50), "order ahead" and "free tasting shot" | founder (with founder-brand) |
| Order | Till (in person) or order-ahead (phone, with a pickup time) | till person |
| Wait | Target under 4 minutes in line at the rush [assumption: set from the trial and the panel] | matcha person |
| Pickup | Labelled cups on a separate pickup shelf, name and time on the label, order-ahead never waits in the line | milk/hand-off person |
| The cup | Same recipe card every time; unsweetened by default, sweetness on request (offer) | whoever makes it |
| Coming back | Moss card (10 for $55), the first-cup guarantee | till person |

Hand-offs where it goes wrong: till -> matcha (the ticket or KDS screen), matcha -> milk (the shot waiting), order-ahead -> shelf (a cup ready too early or too late).

---

## Step 2: suppliers

Every input in the CFO's variable costs and the main equipment. **No quote was obtained.** Prices are public listings seen in search summaries.

### Matcha (CFO line: $0.92 for 2 g, which implies about $460 a kg)

| supplier | what was found | minimum / lead time / terms | source |
| --- | --- | --- | --- |
| Matcha.com bulk (US) | Sells bulk from 1 kg; ceremonial-grade barista matcha; "custom pricing", no public per-kg price [search] | not found; ask. Ask for the landed price in CAD with duty and shipping | https://bulk.matcha.com/products/bulk-organic-ceremonial-barista-matcha |
| Soar Organics (Canada) | Ceremonial matcha listed "from $234.99" and "from $209.99"; bag size not in the summary, so no per-kg figure [search] | not found; ask | https://soarorganics.com/blogs/blog/buy-wholesale-bulk-matcha-powder-canada |
| Faire (wholesale marketplace) | 1 kg ceremonial listings with order minimums of about $100-$110; per-kg price not in the summary [search] | listed minimums; sellers not confirmed Canadian | https://www.faire.com/ |

- **Verdict: the $0.92 cannot be checked from public prices.** Get three written quotes (CAD, landed, per kg, with grade, origin, harvest date and shelf life).
- **The dose is a recipe decision, not only a cost.** 2 g in a 12 oz latte is a light dose; if the taste test wants more, the cost rises in proportion (3 g = $1.38 at the same price per gram). Set the dose in the blind taste test (SOP 6) before the CFO finalises the per-cup cost.
- Storage: matcha loses colour and flavour with air, light and heat; buy in amounts used within weeks, keep sealed and cool [assumption: ask each supplier for their storage and shelf-life guidance].

### Oat milk (CFO line: $0.38 a cup)

| supplier | what was found | source |
| --- | --- | --- |
| Eight Ounce Coffee (Canada, retail and wholesale site) | Oatly Barista, 1 L, $7.23 CAD retail; wholesale site exists, Canada only [search] | https://wholesale.eightouncecoffee.ca/products/oatly-barista-oat-m-lk |
| Walmart.ca | Oatly Barista 946 mL, case of 12, $85.47 on sale (was $113.96), about $7.50 a litre [search] | https://www.walmart.ca/en/c/kp/barista |
| Well.ca | Oatly Barista 1 L, $6.99 [search] | https://well.ca/products/oatly-barista-oat-drink_293385.html |
| Foodservice distributors (Sysco Canada, Gordon Food Service Canada) | not searched; ask for a foodservice price on barista oat milk by the case | ask their sales reps |

- **The $0.38 implies about $1.70-$2.10 a litre for 180-220 mL of oat milk in a 12 oz latte** [assumption: the milk volume depends on the recipe]. **Every public price found is around $7 a litre (retail), or about $1.30-$1.55 a cup.** A foodservice price will be lower than retail, but nothing found shows it at a quarter of retail. **This is the cost line most likely to be wrong.** At $1.00 a cup instead of $0.38, contribution falls from $4.76 to about $4.14 (hand calculation; the CFO should run it).
- Lead time and terms: not found; ask.

### Cups, lids, straws (CFO line: $0.24)

[not verified] Not searched successfully. Ask two foodservice distributors (Sysco Canada, Gordon Food Service Canada) and one packaging supplier for a case price on 12 oz hot cups and lids, 12 oz clear cold cups, lids and straws. Check Toronto's rules on single-use items before ordering (see permits).

### Card fees (CFO line: $0.20 flat)

Square Canada [search]: card present about **2.65%** (about $0.17 on $6.50); Interac debit **0.75% + 7 cents** (about $0.12); online card payments, which is how order-ahead is paid, **2.9% + 30 cents** (about **$0.49** on $6.50); keyed-in 3.4% + 15 cents. Square says online ordering itself has no monthly fee. Source: https://squareup.com/ca/en/payments/our-fees and https://squareup.com/ca/en/point-of-sale/restaurants/pricing (summaries; one older page showed 2.5%).
- **Order-ahead cups cost about $0.30 more in fees than a tapped cup.** If a quarter of cups are ordered ahead, the blended fee is about $0.25 a cup, not $0.20 [assumption: 25% order-ahead share, no data].

### Equipment (CFO startup line: $4,250)

| item | why | where to get a price |
| --- | --- | --- |
| Matcha preparation: 2 stations (one spare) of electric whisks or a matcha machine | the bottleneck at the rush; a spare means one failure does not stop service | Cuzen Matcha Maker Pro: a commercial machine the maker says makes two matcha shots in about 40 seconds; claim from a press release, price not found [search] (https://t3.com/home-living/kitchen/the-worlds-first-electric-all-in-one-matcha-latte-maker-has-arrived and the maker's site). Electric whisks: consumer models only found; commercial durability not verified |
| Hot water at a set temperature | matcha tastes bitter with water that is too hot [assumption: confirm the target temperature with the matcha supplier] | restaurant equipment dealer quote |
| Milk steaming for hot lattes | the hot menu needs steamed oat milk; a steam wand needs an espresso machine or a standalone steamer | dealer quote; this alone may exceed what is left of $4,250 |
| Ice machine (or daily ice delivery) | iced lattes | dealer quote; also a quote from an ice delivery service |
| Under-counter fridges | oat milk, opened stock | dealer quote |
| Scale (0.1 g), sifters, measuring tools | consistency of the 2 g dose | low cost; any restaurant supply store |
| Sinks, hand-wash sink, dishwashing | required for a food premises [assumption: exact requirements come from Toronto Public Health; confirm before build-out] | contractor and inspector |
| POS hardware, kitchen display screen | order-ahead tickets must reach the matcha person | Square hardware page; KDS app $30 a month per device [search] |

**The $4,250 has no breakdown and no quote.** A steamer, an ice machine and two fridges may take most of it. Get quotes before the CFO treats it as final; it is a likely overrun.

---

## Step 3: people

**Wage.** Ontario general minimum wage **$17.95 an hour from 1 October 2026** [search; ontario.ca, https://www.ontario.ca/document/your-guide-employment-standards-act-0/minimum-wage]. Typical barista pay in Toronto: [not verified]; check a job board or the founder's own hiring. Planning rate below: **$20 an hour** [assumption], with $17.95 as the floor.

**Payroll costs beyond wages** (vacation pay, employer CPP and EI contributions, WSIB if it applies, statutory holiday pay): they vary and change; **flag for the accountant.** Not included in the hours below.

### Roles

- **Opener / shift lead**: deliveries, prep, temperature log, taste check, first part of service.
- **Rush person**: 3 hours at the morning peak; at plan volume this is the third pair of hands.
- **Closer**: afternoon service, cleaning, cash-up, reorder.
- **Founder**: ordering, supplier calls, bookkeeping, cover for sickness. If the founder works shifts unpaid, the labour line is understated by the founder's time (open question).

At the rush, three positions: **till / order-ahead**, **matcha** (sift, whisk), **milk and hand-off** (ice, milk, lid, label, shelf).

### Weekly rota at plan volume (7 days a week)

| shift | hours | each day | per week |
| --- | --- | ---: | ---: |
| Opener | 6:15-14:15 | 8.0 | 56.0 |
| Rush | 6:45-10:45 | 4.0 | 28.0 |
| Closer | 10:30-18:45 | 8.25 | 57.75 |
| **Total** | | **20.25** | **141.75** |

About 608 staff hours a month (30 days): **$12,150 at $20, $10,905 at $17.95**, before payroll costs. That is roughly 4 people at 35 hours. Weekends: drop the rush shift if counts show no rush (saves 8 hours a week).

### Slow first month (140 cups a day, busiest hour about 28 cups)

| shift | hours | each day | per week |
| --- | --- | ---: | ---: |
| Opener | 6:15-14:15 | 8.0 | 56.0 |
| Rush (Tue-Thu only) | 7:00-10:00 | 3.0 | 9.0 |
| Closer | 11:00-18:45 | 7.75 | 54.25 |
| **Total** | | | **119.25** |

About 511 staff hours a month: **$10,220 at $20, $9,170 at $17.95**, before payroll costs.

- **Reading against the $15,500 labour line:** the plan rota at $20 leaves about $3,350 a month for payroll costs; the slow rota leaves about $5,280. So $15,500 is plausible if it includes payroll costs and excludes the founder's pay, and **the CFO's lever "cut labour by $2,000 a month until volume shows up" is achievable with the slow rota** [hand calculation on assumed wages; confirm with the accountant].
- Single-person cover from 14:15 to 18:45 (plan) and 11:00 to 14:15 is thin: breaks, a delivery or a spill leaves the till empty. The founder covers breaks [assumption].

---

## Step 4: routines (SOPs)

Each fits on one page. Print them and keep them at the station.

### SOP 1: Opening (6:15-7:00)
1. Alarm off, lights on, wash hands.
2. Read fridge thermometers; write the temperatures in the log. If a fridge is warm, move the milk to the other fridge and call the founder.
3. Receive deliveries: check the count against the order, check dates, check chilled items are cold. Refuse anything warm or damaged and note it.
4. Put new stock behind old stock (first in, first out).
5. Sift matcha into the day's portions (2 g each, or the dose set by the taste test) using the scale; lid them.
6. Fill ice. Set cups, lids, straws, labels at the hand-off point.
7. POS on, card terminal test payment, count the float.
8. Turn on order-ahead with the pickup times for the day.
9. Make one hot and one iced cup; taste against the recipe card. If it is off, find out why (water temperature, dose, whisk time) before opening.
10. Unlock at 7:00.

### SOP 2: Making and serving a cup (the rush)
1. **Till:** greet, take the order, offer a tasting shot to anyone new, ask "hot or iced, any sweetness?", take payment, write or print the name on the cup or ticket. Order-ahead tickets arrive on the screen with a pickup time.
2. **Matcha:** take a pre-sifted portion, add water at the set temperature, whisk for the set time until there are no lumps and a fine foam [the time and temperature are set in the trial]. Pour into the cup.
3. **Milk and hand-off:** ice (iced) or steamed oat milk (hot), to the line on the cup; add sweetness only if asked; lid, label, place on the pickup shelf; call the name.
4. Order-ahead cups go on the shelf **no earlier than 2 minutes before** the pickup time [assumption; adjust after the trial].
5. **Tasting shot:** a small cup from a matcha shot being made, with a splash of milk; one per new customer; log it on the POS as a zero-price item so the CFO can see the cost.
6. If the line is more than 8 people, the till person announces the wait and mentions order-ahead for next time [assumption: threshold set from the trial].

### SOP 3: A complaint and the first-cup guarantee
1. Listen without arguing. Thank them.
2. **First cup ever, and they don't like it:** offer a remake (sweeter, less matcha, hot instead of iced) or a refund. No questions. Log it on the POS as "guarantee remake" or "guarantee refund".
3. **A regular with a bad cup:** remake it at once.
4. **Anything about illness, allergy or a foreign object:** apologise, take their name and contact, keep the cup if possible, tell the founder the same day. Do not argue or admit cause.
5. **A bad online review:** the founder replies within a day, politely, with what was done.
6. Every Friday the founder reads the guarantee log: if claims pass 5% of first cups (the offer's assumption), check the recipe and the training.

### SOP 4: Closing (17:30-18:45)
1. 17:45: turn off order-ahead.
2. 18:00: lock the door after the last customer.
3. Empty and clean whisks, jugs, the steamer, the scale; wash, rinse, sanitise per the inspector's instructions.
4. Wipe counters and the pickup shelf; sweep and mop; empty bins.
5. Throw away opened oat milk past its use-by; log waste (what, how much, why).
6. Count stock of matcha, oat milk, cups and lids; note it on the reorder sheet.
7. Cash up: count the till, compare with the POS report, note any difference, drop the cash.
8. Read fridge temperatures; log them.
9. Lights, equipment off (except fridges), alarm on.

### SOP 5: Weekly reorder (Friday)
1. Pull the week's cups sold from the POS, by day.
2. From the stock counts, work out usage of matcha (grams), oat milk (litres), cups and lids.
3. Order enough for next week's expected cups plus a buffer [assumption: 3 days of stock for milk and cups, 2 weeks for matcha, set once lead times are known].
4. Check the matcha: colour and taste against last week's; note the lot or harvest date.
5. Send the orders before each supplier's cut-off; write the expected delivery days on the calendar.
6. Send the founder the waste log, the guarantee log and the tasting-shot count.

### SOP 6: The timed peak trial (before the lease; the board's Product condition)
1. Build the planned station (the real equipment, or the closest rental) in a rented kitchen, pop-up or event.
2. Three people in the three rush positions; they have practised the recipe for at least a few hours.
3. Run a 60-minute burst at the target pace: about 80 orders arriving (two thirds at the till, one third as order-ahead tickets), a realistic hot/iced mix.
4. Record for every cup: order time, hand-off time, who made it.
5. Result 1: **cups completed in 60 minutes** (target 90 or more).
6. Result 2: **wait from order to hand-off**, median and worst (target set in advance, e.g. median under 4 minutes) [assumption].
7. Result 3: **blind taste**: a panel of target customers rates 10 cups made by different people; record the spread. Also test 2 g against a higher dose and held (pre-whisked) matcha against fresh.
8. If 90 an hour is not reached: simplify (iced only at the rush, one size), add a second matcha station, or move more of the rush to order-ahead, and run it again. **Do not sign the lease until this passes.**

---

## Step 5: tools

| need | tool | published price | why |
| --- | --- | --- | --- |
| Payments, POS, order-ahead, Moss card (gift card / loyalty), KDS | Square for Restaurants (Canada) | card present ~2.65%, Interac 0.75% + 7 cents, online 2.9% + 30 cents; online ordering no monthly fee; KDS $30 a month per device [search]; plan subscription tiers not confirmed. https://squareup.com/ca/en/point-of-sale/restaurants/pricing | one system for the till, order-ahead and the screen at the matcha station, so the hand-off is not a paper ticket |
| Alternative POS to quote | Lightspeed Restaurant, Toast (both sell in Canada) | [not verified]; check their pricing pages | compare fees on order-ahead, which is the expensive line |
| Staff scheduling | 7shifts or Homebase, or Square's own team tools | [not verified]; check their pricing pages | rota and shift swaps for 4-5 people |
| Bookkeeping | QuickBooks Online or Wave | [not verified]; check their Canadian pricing pages | HST returns, payroll export to the accountant |
| Inventory | a shared spreadsheet from the Friday count (SOP 5) | free | three inputs do not need inventory software |
| Temperature and waste logs | paper on a clipboard, or a shared sheet | free | what the inspector looks at |

---

## Step 6: licences, permits and insurance

**Rules differ by place and change. Confirm each item with the authority or a professional before spending money. This is not legal advice.** Pages marked [search] were seen in search summaries only; others were not opened here.

| item | what to confirm | where to check |
| --- | --- | --- |
| Business registration (sole proprietor or corporation) | name registration or incorporation in Ontario | ServiceOntario / Ontario Business Registry (ontario.ca) [not opened] |
| CRA business number and HST account | whether and when to register for HST; whether $6.50 is shown with or without HST (an open question in `cfo.md`) | Canada Revenue Agency (canada.ca) [not opened]; the accountant |
| Payroll account | employer source deductions before the first hire | CRA (canada.ca) [not opened]; the accountant |
| City of Toronto licence for an eating or drinking establishment | which licence class fits a takeaway counter with six stools; the fee (search summaries show an application fee of $268.32 and a renewal fee of $362.96 on different pages; check the current schedule) | [search] https://www.toronto.ca/services-payments/permits-licences-bylaws/eating-or-drinking-establishment/ and the City's licence finder on https://www.toronto.ca/business-economy/business-regulations/ |
| Toronto Public Health: food premises inspection (DineSafe) | premises must get a **"Pass"** from Toronto Public Health to operate, under the Ontario Food Premises Regulation and the City's licensing by-law [search]; the inspector contacts the business before opening. Book it early: the 1 April date depends on it | [search] https://www.toronto.ca/community-people/health-wellness-care/health-programs-advice/food-safety/food-safety-for-businesses/starting-a-food-business/regulations-and-licensing-requirements/ |
| Food handler certification | who on staff must be certified and when | [search] listed on the City's business regulations page above |
| Zoning | that a food premises is allowed in the unit | City of Toronto zoning (toronto.ca) before signing the lease |
| Building permit (for the build-out: plumbing, sinks, electrical) | whether the $6,900 build-out needs a permit and an inspection | City of Toronto Building (toronto.ca); the contractor |
| Sign permit | the $1,850 sign may need a permit | [search] listed on the City's business regulations page |
| Fire safety | inspection or approvals for the unit | Toronto Fire Services (toronto.ca); the landlord |
| Single-use cups, lids and straws | any City or federal rule on single-use items and accepting reusable cups | toronto.ca and canada.ca [not verified] |
| Employment standards | minimum wage, breaks, vacation, the required poster for staff | ontario.ca employment standards [search for the minimum wage page] |
| Workplace safety insurance (WSIB) | whether the business must register | wsib.ca [not verified] |
| Music in the shop | music licensing for background music | the accountant or a licensing body [not verified] |
| Insurance | commercial general liability, contents, business interruption; the landlord's required amounts | a broker; the lease. CFO estimate $250 a month is not a quote |

---

## Step 7: risk register

Likelihood and impact: High / Medium / Low.

| # | what goes wrong | likely | impact | the plan |
| ---: | --- | --- | --- | --- |
| 1 | **The 8am rush outruns the station**: line too long, order-ahead late, people leave | High (untested) | High | SOP 6 trial before the lease; three people at the rush; a second matcha station or machine; iced-only or one size at peak if needed; order-ahead pushes demand out of the line |
| 2 | **Cups taste different** by person or day | Medium | High | recipe card with grams, temperature and whisk time; scale at the station; daily taste check (SOP 1 step 9); blind test across staff in training |
| 3 | **Oat milk or matcha costs more than the plan** | High (oat milk) | High | three written quotes before the CFO finalises; set the matcha dose in the taste test; a second supplier on file for each |
| 4 | **Cash runs out in a slow first month** (budget ~$40,000; cash need $34,092 to $43,209 in `cfo.md`) | High | High | slow-month rota (Step 3); no lease before the pop-up proves volume; order stock weekly, not in bulk |
| 5 | **Matcha supplier runs out or a shipment is late** (imported) | Medium | High | two weeks of stock on hand; a second approved supplier whose matcha has passed the taste test |
| 6 | **A key person is sick**, especially at the rush | High | Medium | founder covers; a part-time person on call; cross-train every person on all three positions |
| 7 | **Card terminal, internet or POS fails** | Medium | Medium | a spare terminal or a phone with the POS app and mobile data; offline payment mode if the POS offers it [check]; cash float |
| 8 | **Health inspection delays the opening** or a failed inspection | Medium | High | contact Toronto Public Health when the lease is signed; build to the inspector's checklist; the temperature and cleaning logs from day one |
| 9 | **A bad review in week one** (the panel's "reads every review" group: 10%) | Medium | Medium | first-cup guarantee; the founder replies within a day (SOP 3); ask happy regulars for reviews |
| 10 | **Weekend or work-from-home days are dead** (the target works from home three days a week) | High | Medium | count customers by day for the first four weeks; drop the rush shift and shorten hours on slow days; the CFO re-runs with a weekday/weekend split |

Also watched: equipment breakdown (the spare whisk or station), theft of cash (daily cash-up), Moss card balances not redeemed (a liability the accountant should treat correctly).

---

## Cost changes the CFO should make

`founder/numbers.json` was not changed. These are for the CFO to model; none is a quote.

| line | in `numbers.json` | what ops found | suggested what-if |
| --- | --- | --- | --- |
| Oat milk | $0.38 a cup | public prices ~$7 a litre retail = ~$1.30-$1.55 a cup at 180-220 mL [search] | run $0.80 and $1.20 a cup until a foodservice quote arrives |
| Matcha | $0.92 a cup (2 g) | no public price found; dose not set | run 3 g ($1.38) in case the taste test asks for more |
| Card fees | $0.20 flat | ~$0.17 tapped, ~$0.12 debit, ~$0.49 for order-ahead [search] | $0.25 a cup at 25% order-ahead |
| Tasting shots, guarantee, remakes, waste | not in the file | CFO estimated $0.11 a cup in `cfo.md` | keep the estimate; ops now logs all of them on the POS so it can be replaced with real numbers after month 1 |
| Sweetener, ice (or ice delivery), labels, cleaning and sanitising supplies, water filters | not in the file | not priced | add a per-cup or monthly line once quoted |
| KDS and POS software | not in the file | KDS $30 a month per device [search]; plan subscription not confirmed | part of the CFO's $200 a month estimate |
| Repairs and maintenance | not in the file | not priced | add a monthly allowance |
| Licences and permits | not in the file | City application fee seen as $268.32, renewal $362.96 [search]; building, sign, food handler fees not found | one-off startup line plus annual renewal |
| Payroll costs on labour | unclear if included | accountant to confirm; the rota above leaves ~$3,350 a month inside $15,500 at $20 an hour | confirm, and model the slow rota (about $2,000-$5,000 a month lower in month 1) |
| Equipment | $4,250, no breakdown | steamer, ice machine, fridges, two matcha stations, POS hardware not quoted | likely overrun; run +$3,000 as a what-if until quotes arrive [assumption] |
| Capacity | 600 a day | no source; not timed | replace with the trial result |

---

## Open questions for the founder

1. **Supplier quotes**: three written quotes each for matcha (landed, CAD, per kg) and barista oat milk (foodservice, by the case), plus cups and lids. The oat milk line in particular looks 2-4 times too low against public prices.
2. **Recipe**: what matcha dose and how much oat milk per 12 oz cup? Hot and iced both on day one, one size or two? (Decides cost, equipment and rush speed.)
3. **Equipment list**: what does the $4,250 cover? Is there a steamer, an ice machine, a matcha machine?
4. **Foot traffic**: how many people pass the unit 7:00-10:00, on which days? Needed to replace the 20%-in-the-busiest-hour assumption.
5. **Labour**: wage to be paid (planning rate $20, floor $17.95); does $15,500 include payroll costs and the founder's own pay? Will the founder work shifts?
6. **Order-ahead share** you expect, and whether to accept Interac and cash (they change the fee line).
7. **Which POS**: Square or a quote from another; is a Moss card a gift card, a loyalty card, or a prepaid account (it decides the tool and the accounting)?
8. **The lease**: unit address, zoning, what the landlord provides (sinks, hood, washroom), required insurance; until then the permits list is general.
9. **Timed trial**: where and when can the SOP 6 trial run (a pop-up, a rented kitchen) before any lease is signed?
10. **Launch date**: is 1 April 2027 fixed? The health inspection and build-out permits set the real date.

---

## Should anything stop the company?

Not on operations alone, but two things should block signing the lease:
1. **The rush has not been timed.** Until SOP 6 shows about 90 cups an hour to a consistent taste, the 383 a day plan and the 600 a day capacity are unproven.
2. **The per-cup cost may be wrong.** If oat milk comes in near public prices, contribution drops by $0.40-$1.20 a cup and break-even rises, on top of the cash gap the CFO already found.

Next: `/founder-launch` (the pop-up or pre-sale can host the timed trial).
