# Example: a full founder-ceo run on Moss Matcha Bar

Everything `/founder-ceo --quick` wrote for the pack's example idea, a walk-in
matcha café on King St W in Toronto selling $6.50 matcha lattes. The inputs are the
example files in this repo (`customer.example.json`, `pitch.example.md`, the CFO's
`example.json`), not quotes from a real founder, and the founder's decisions were
left pending so the run could go end to end.

Start with these:

| file | what it is |
| --- | --- |
| `founder/ceo/status.html` | the status page: progress, the org chart, the waves, the decisions waiting for the founder |
| `founder/ceo/report.md` | the CEO's one-page report to the founder |
| `founder/ceo/decisions.md` | every decision, by whom and why |
| `founder/business-plan.md` | the compiled plan; verdict Profitable, on the founder's numbers |
| `founder/one-pager.md` | the two-minute version |

The headline: every cup makes money, but the volume and the cash are unproven. The
board, the CFO, marketing, ops and launch all ended at the same place: no lease
before a $6.50 tasting table on the street proves people buy and come back.

How the run went, wave by wave:

1. Board (3 sub-agents) and competitors (1 sub-agent) in parallel: 3 fund-if, 0 pass.
2. Consumer panel, 20 simulated buyers: 18 buy, mostly as $4.95 trials (`panel-v1/`).
3. Pricing: $6.50 is inside the acceptable range.
4. Offer: a new pitch re-tested on the same 20 buyers (`panel/`): 13 buy, more often.
5. CFO: $4.76 a cup, break-even 186 a day, cash needed above the budget once the offer's costs are in.
6. Marketing and ops in parallel. 7. Brand. 8. Launch. 9. The plan and the CEO report.

Honest limits: the buyers are simulated (read their buy rate as an upper bound),
competitor facts come from search summaries the run could not open and are marked
unverified, and every number is a projection. Panel answers are research, never
testimonials. Not financial, legal or tax advice.

`org.py` reads file times to tell done from stale, and git does not keep them, so
run on a fresh clone it may show some departments as redo. The status page in
`founder/ceo/` is the snapshot from the end of the run.
