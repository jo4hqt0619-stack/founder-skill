---
name: founder-ideas
description: >-
  Your new-business department. When there is no idea yet, or the founder wants
  a next one, it sends five idea scouts out in parallel, each a sub-agent working
  one lens (problems people complain about, the founder's own edge, businesses
  next to one they already run, what is changing, and models proven elsewhere),
  then has one screener score every idea on the same rubric, drops what breaks the
  budget or cannot be tested fast, and ranks the rest with a script. The founder
  picks; the pick becomes founder/idea.md for the board. Use when the user says
  "give me business ideas", "what business should I start", "new business ideas",
  "what else could we sell", "find me an opportunity", or "I want to start
  something but don't know what".
argument-hint: "[--n 30] [--budget 40000] [--max-days 30] [--adjacent] [what the founder wants, or blank]"
---

# founder-ideas

Most founders start with the first idea they had. This department makes them
choose from thirty, screened the same way, and then sends the winner to the board.

What the user typed after `/founder-ideas`: `$ARGUMENTS`

Tool in this folder:

```bash
python3 "${CLAUDE_SKILL_DIR}/ideas.py" check --file founder/ideas/ideas.json
python3 "${CLAUDE_SKILL_DIR}/ideas.py" rank --file founder/ideas/ideas.json --budget 40000 --max-days 30 --out founder/ideas/shortlist.md
```

If `${CLAUDE_SKILL_DIR}` is not expanded, use the base directory Claude Code printed
for this skill.

## The rules

- **An idea is a hypothesis, not a finding.** No invented market sizes, growth
  rates, statistics, competitors or quotes. A claim about the world needs a public
  link in `evidence`; without one it is written as an assumption to test.
- **The founder chooses.** This department ranks; it never picks the business.
- **Nothing illegal, deceptive or that preys on people.** No idea whose margin
  depends on misleading buyers, dodging licences or regulations, or harvesting
  personal data.

## Step 1: the founder brief

Write `founder/ideas/brief.md`. Sub-agents cannot see this conversation, so it must
stand alone. If `founder/ceo/charter.md` exists, take what it has. Ask only what is
missing, in ONE message, at most five questions:

1. Skills, work history and contacts: what the founder is good at, and who they know.
2. Money and time: the most they can put in before the first sale, and hours a week.
3. Where: a city (for a local business) or online only.
4. Wants and won'ts: what they would enjoy, and what they refuse to do (no staff, no
   inventory, no night work, no selling face to face). Ask too whether income must
   outgrow their hours (a product, a rental, a system) rather than pay for their
   time (hourly or per-job work).
5. Anything already running (with `--adjacent`, or if `founder/` holds a past
   business): its customers, what they ask for, what it is good at.

The brief: those answers, the limits (`--budget`, default the founder's money;
`--max-days`, default 30; `--no-time-for-money` if the founder said income must
outgrow their hours), and how many ideas to aim for (`--n`, default 30, about
six per scout).

To let the founder watch the meeting, start the status page in watch mode in the
background (from founder-ceo: `python3 <founder-ceo>/org.py --dir founder --html
founder/ceo/status.html --watch 10`): it shows each scout's file as it lands, how
many ideas are scored, the ranking and the pick. Launch the scouts in the
background so the page moves while they work; stop the watcher at the end.

## Step 2: the scouts

Launch five sub-agents in ONE message (Agent tool, `subagent_type:
general-purpose`), one per lens. Each is told: `Read founder/ideas/brief.md and
the lens below. Write about <n/5> ideas to founder/ideas/scout-<lens>.json in the
shape in the brief. Do not score them. Every claim about the world needs a public
link, or is labelled an assumption. Reply in three lines.` Put the idea shape (from
the top of `ideas.py`, without `scores` and `why`) and these lens notes in the
brief:

| lens | where the scout looks |
| --- | --- |
| `problems` | what the founder's likely customers complain about in public: reviews, forums, Reddit, app store comments. The idea fixes a complaint that repeats. |
| `edge` | the founder's own skills, work history and contacts. Businesses where those give a head start a stranger would not have. |
| `adjacent` | next to what the founder already runs or knows: the same customers buying something else, or the same skill sold to new customers. With no business yet, the founder's industry. |
| `shifts` | what is changing that opens a gap: a new rule, a new habit, a cost that dropped, a platform that opened. Only shifts with a public source. |
| `proven-elsewhere` | business models that already work in another city, country or industry and are missing or weak where the founder is. Name the original and link it. |

If the network blocks the pages a scout needs, it says so and leans on what it can
verify; it does not fill the gap with guesses.

## Step 3: the screener

Merge the scout files into `founder/ideas/ideas.json` (`{"ideas": [...]}`), give
every idea an id (`I01`, `I02`...), and merge near-duplicates (keep the better
version, note the other lens). Then launch ONE sub-agent as the screener, told:
`Read founder/ideas/brief.md and founder/ideas/ideas.json. Score every idea with
the rubric below, filling "scores", "why" (one line per score) and "kill" for
each, and correct startup_estimate and days_to_first_test where they look wrong,
saying why in "why". Do not add, drop or rename ideas. Score each idea on its own,
not against the others' lenses.` One screener for all ideas keeps the scale the
same; it does not know which scout is "yours".

The rubric (1 to 5), in the brief:

| score | 1 | 3 | 5 |
| --- | --- | --- | --- |
| pain | a nice-to-have nobody looks for | a real annoyance people work around | people pay or lose time on it every week, with public complaints |
| pay | the customer cannot or will not pay the price | will pay, if convinced | already pays for a worse version |
| reach | no way to find them except ads | a channel exists but costs | the founder can reach the first 50 directly |
| fit | needs skills or contacts the founder lacks | learnable in a month | the founder's daily work today |
| edge | anyone can copy it next week | a head start of months | something hard to copy: a contact, a skill, a place, a list |

## Step 4: rank

```bash
python3 "${CLAUDE_SKILL_DIR}/ideas.py" check --file founder/ideas/ideas.json
python3 "${CLAUDE_SKILL_DIR}/ideas.py" rank --file founder/ideas/ideas.json --budget <budget> --max-days <days> --out founder/ideas/shortlist.md
```

If the founder does not want to sell their time, the screener also sets
`"time_for_money": true` (paid by the hour or the job: the founder's hours cap the
income) or `false` (a product, a rental, a system: income can outgrow their hours)
on every idea, and `rank` gets `--no-time-for-money`, which drops the `true` ones
and any left unmarked. Add `--lang ja --currency 円` for a Japanese shortlist.

`check` must pass before `rank`. If fewer than three ideas survive the limits, say
so; show what the limits killed and ask the founder whether to widen them, before
running more scouts.

## Step 5: the founder picks

Show the top three in a few lines each: the idea, the customer, the money, the
startup estimate, the score and what would kill it. Add your honest view of which
is strongest and why, including where it disagrees with the ranking. Then ask the
founder to pick one (or none).

For the pick, write `founder/idea.md` in founder-board's Step 0 shape, marking
every estimate as an estimate, and `founder/ideas/decision.md`: which was picked,
by the founder, and why. Never overwrite an existing `founder/idea.md` without the
founder saying so; offer `founder/idea-<short-name>.md` instead.

## Output

`founder/ideas/` (brief, the five scout files, `ideas.json`, `shortlist.md`,
`decision.md`) and, for the pick, `founder/idea.md`. Then: `/founder-board` to put it
in front of the board, or `/founder-ceo` to run the whole company on it.

## Where the pack goes next

```
ideas -> board -> competitors -> consumer -> pricing -> offer -> cfo -> marketing -> brand -> ops -> launch -> plan
```
