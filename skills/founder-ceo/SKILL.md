---
name: founder-ceo
description: >-
  Your CEO. Runs the whole founder pack as one company: takes the founder's goal,
  writes a charter with everything the departments will need, then sends the work
  to the eleven departments (board, competitors, consumer panel, pricing, offer,
  CFO, marketing, ops, brand, launch, plan) in waves, running independent ones in
  parallel as sub-agents. Reviews each wave's output at a gate, logs every decision,
  sends work back when the numbers say so, and stops to ask the founder before any
  decision that is theirs (price, idea, spend, a pivot). Ends with the business plan
  and a CEO report. Use when the user says "run the whole thing", "run my company",
  "do everything", "take it from idea to plan", "act as my CEO", "what is the status",
  or wants the founder pack run end to end without calling each skill by hand. With
  no idea yet, it starts with founder-ideas, the new-business department.
argument-hint: "[--quick] [--status] [--from <dept>] [--until <dept>] [--only <dept>,...] <the idea, or blank>"
---

# founder-ceo

The other skills are departments: founder-ideas finds the business, and eleven
test and plan it. This one runs the company: it decides who
works on what and in what order, checks the work, and brings the founder only the
decisions that are theirs.

What the user typed after `/founder-ceo`: `$ARGUMENTS`. If there is no idea in it,
take it from the conversation or from `founder/idea.md`.

Tool in this folder:

```bash
python3 "${CLAUDE_SKILL_DIR}/org.py" --dir founder          # the status board and the next wave
python3 "${CLAUDE_SKILL_DIR}/org.py" --dir founder --json   # the same, for you to read
python3 "${CLAUDE_SKILL_DIR}/org.py" --dir founder --html founder/ceo/status.html --running <depts> [--lang ja]
python3 "${CLAUDE_SKILL_DIR}/org.py" --dir founder --html founder/ceo/status.html --watch 10 [--lang ja]  # live, in the background
```

`--html` writes the status page the founder watches, drawn as diagrams: progress,
the org chart as a tree (founder, CEO, divisions, departments), the flow of work
through the waves with a badge on every department that has a decision waiting for
the founder, those decisions as cards, and the log as a timeline. Above the org
chart, **meetings**: the board, the consumer panel and the ideas department step by
step while they run (which members have handed in a memo and how they voted, how
many panel answers are in and how many buy, which scouts are back, how far the
screener is). Members write their own files as they finish, so the page can show
a meeting half way without you writing anything.

**Speak the founder's language.** Write the charter, the decisions log and the CEO
report in the language the founder writes to you in, and render the page in it:
`--lang ja` for Japanese (headings, department names, states and gates are
translated; the decisions appear as you wrote them). Keep the log's fixed parts as
they are (`gate: <department>`, `by: CEO`, `by: founder`, `by: pending founder`,
`why:`): the page reads them.

If `${CLAUDE_SKILL_DIR}` is not expanded, use the base directory Claude Code printed
for this skill. The departments' folders sit next to this one: `../founder-cfo/`
and so on.

## The org chart

```
                         Founder  (owns every business decision)
                            |
                           CEO   (founder-ceo: process, gates, decisions log)
                            |
  +-----------+---------+-----------+---+------+-----------+-----------+
  New business Strategy Research    Customer   Finance     Go to market  Close
  ideas        board    competitors consumer   pricing     marketing     plan
                                               offer       brand
                                               cfo         ops, launch
```

## The one rule: the CEO runs the process, the founder owns the business

The CEO may decide alone: the order of work, which departments run in parallel,
sending a department's work back once to fix a gap, the panel size the founder
already agreed to, and what to write in the decisions log.

Only the founder decides: the idea (including which of founder-ideas' shortlist to
take), the target customer, the price, any spend, the
launch date, dropping or adding a product, a pivot, running past a failing gate,
and anything that sends the same department back a second time. When one of these
comes up, stop, lay out the options with the numbers behind each, give your
recommendation, and wait.

Never invent a fact to keep the run moving. A missing number becomes an open
question for the founder, named with the department that needs it.

## Step 0: where are we

Run `org.py`. With `--status`, show the board, add one line on the next wave, and
stop there.

States: `done`, `redo` (something it reads changed since it ran), `ready`, `stale`
(it ran, but an upstream department has to rerun first) and `waiting`.

## Step 1: the charter

Sub-agents cannot see this conversation, and the departments ask the founder
questions as they go. The charter asks them all at once, up front, so the run does
not stop eleven times.

Read what already exists in `founder/`. Then ask, in ONE message, only what is
still unknown (at most eight questions, grouped):

1. The idea: the name or a working name, what it is, who it is for, what it sells
   and at what price, where and how it is delivered.
2. Money: the budget for starting, and any costs only the founder knows (rent
   quoted, wages, supplier quotes).
3. Time: the target launch date, or none yet.
4. The panel: 20 buyers (`--quick`, a first look) or 100. Say it is that many
   sub-agent calls. `--quick` in the arguments means 20.
5. Authority: anything else the founder lets the CEO decide alone, or wants to be
   asked about.

If the founder has no idea yet, or asks for new ones, ask only questions 2 to 5
now, write the charter, and run founder-ideas yourself (Skill tool; it starts its
own sub-agents). Its brief takes the founder's skills, money, place and limits from
the charter. The founder picks from `founder/ideas/shortlist.md`; that pick is a
founder decision and goes in the log. `org.py` shows `ideas`, then `pick`, until
`founder/idea.md` exists.

Write `founder/idea.md` if it is missing (the shape is in founder-board's Step 0),
then `founder/ceo/charter.md`:

```markdown
# Charter: <business name>
- Goal of this run: <e.g. from idea to a business plan with a verdict>
- Founder's answers: <every answer above, as given, one line each>
- Panel size: <20 or 100>
- Launch date: <date, or "not set">
- The CEO may decide alone: <the default list above, plus what the founder added>
- Ask the founder first: <the default list above, plus what the founder added>
- Not known yet: <each gap, and the department that needs it>
```

## Step 2: the run plan

Show the founder, briefly: the status board, the waves below that will run (skip
what is `done`; respect `--from`, `--until` and `--only`), the number of sub-agents
(about 6 delegated departments plus the board's 3 and the panel's 20 or 100), and
that accept-edits mode (Shift+Tab) saves one approval per file. Get one go-ahead,
then run without asking again until a gate or a founder decision.

The waves, in order:

| wave | departments | how |
| --- | --- | --- |
| 0 | ideas, only with no idea yet | yourself (it starts the scouts); then the founder picks |
| 1 | board + competitors | competitors as a sub-agent in the background, then the board yourself |
| 2 | consumer | yourself (it starts the buyer sub-agents) |
| 3 | pricing | sub-agent |
| 4 | offer | yourself (it re-runs a quick panel) |
| 5 | cfo | sub-agent |
| 6 | marketing + ops | two sub-agents in ONE message |
| 7 | brand | sub-agent |
| 8 | launch | sub-agent |
| 9 | plan, then the CEO report | yourself |

`org.py` always agrees with this table; after any rework, trust its next wave.

## Step 3: running a department

**`runs: main`** (ideas, board, consumer, offer, plan). These start their own sub-agents,
and a sub-agent cannot start another, so run them yourself with the Skill tool
(`founder-board`, or `founder-skill:founder-board` if installed as a plugin), with
the arguments the charter implies (`--quick` for a 20-buyer panel). When the skill
would ask the founder something the charter already answers, use the charter.

**`runs: delegate`** (competitors, pricing, cfo, marketing, ops, brand, launch).
One sub-agent each (Agent tool, `subagent_type: general-purpose`), with this brief:

```
You are the <department> department of a small company run by a CEO.
1. Read <absolute path to skills/founder-<dept>/SKILL.md> and follow it exactly.
   Where it says ${CLAUDE_SKILL_DIR}, use <absolute path to skills/founder-<dept>>.
2. Read founder/ceo/charter.md. Where the skill says to ask the user, take the
   answer from the charter. If the charter does not have it, do not guess: write
   it under "## Open questions for the founder" at the end of your output file.
3. Write only the files that skill lists as its output, in founder/.
4. Reply in at most six lines: what you wrote, the headline finding, the open
   questions, anything that should stop the company.
```

Sub-agents run in the background by default; wait for every department of a wave
before its gate.

## Step 4: the gate after each wave

Read what the wave wrote (the summaries, not every file), then check:

| after | check | if it fails |
| --- | --- | --- |
| board | two or more members vote PASS | stop: tell the founder, ask whether to continue, change the idea, or stop |
| consumer | buy rate at or above the bar (25%, or what the charter says) | carry on, but the offer must answer the top three objections |
| pricing | the founder's price sits inside the acceptable range | ask the founder: keep the price, or move it (with the range and the margin at each) |
| offer | the re-test moved the buy rate | if not, say so: the problem may be the market or the price. Founder decides |
| cfo | each unit earns money and year 1 makes a profit | stop: show which numbers fail and what would fix each (price, costs, volume). Founder decides |
| any | open questions a later department needs | ask the founder now, in one message, and add the answers to the charter |

Also tick off the board's conditions in `founder/board.md` as departments answer
them.

Rework: when a gate shows a gap a department can close (the offer did not answer a
top objection, the CFO used a price the founder has since changed), send it back
once with a one-line note of what to fix, then run `org.py`: everything downstream
of a rerun shows `redo` or `stale` and runs again in order. A second rework of the
same department is the founder's call.

Every decision, yours or the founder's, goes in `founder/ceo/decisions.md`, one
line each:

```markdown
- <date> | <wave or gate> | <decision> | by: CEO / founder | why: <the number or finding behind it>
```

Between waves, tell the founder one line: what finished and what runs next.

**Keep the status page current.** When you start a wave, write it with `--running`
naming that wave's departments; after each gate, write it again without. Write the
decisions log first, so the page shows the gate's decisions. On the first write,
tell the founder where the page is (`founder/ceo/status.html`); `--refresh 30` makes
an open browser tab reload by itself.

**Keep it live during meetings.** At the start of the run, start the page in
watch mode in the background (Bash `run_in_background`): `org.py --dir founder
--html founder/ceo/status.html --watch 10 --lang <lang>`. It rewrites the page every
10 seconds and the page reloads every 10, so the founder sees each board memo,
panel answer and scout file arrive. A department whose meeting has started shows as
running on its own; keep passing `--running` for delegated departments in your own
writes. Stop the watcher (by its task id) at the close. Run the sub-agents of a
meeting in the background where you can, so the page moves while you wait.

## Step 5: the close

1. Run founder-plan (yourself). The verdict comes from its `compile.py`, never from
   you.
2. Run `org.py` once more and confirm every department is `done`.
3. Write `founder/ceo/report.md`, one page, to the founder:
   - The verdict, copied from the plan, and the three numbers behind it.
   - One line per department: what it found.
   - The decisions made in this run (from the log), and who made each.
   - The decisions still waiting for the founder, most important first.
   - What happens next: the first real-world test from `founder/launch.md`, and the
     one thing to do this week.

Then give the founder the verdict in one line and point them to
`founder/ceo/report.md` and `founder/business-plan.md`.

## Flags

- `--status`: Step 0 only.
- `--quick`: a 20-buyer panel, and the offer's re-test is quick too.
- `--from <dept>`: start at that department, treating earlier ones as given.
- `--until <dept>`: stop after that department's gate.
- `--only <dept>,...`: run just those, still in pack order, still with gates.

## Rules

- Every department's own rules still apply when you run or brief it: no made-up
  facts, competitors, prices, reviews or quotes; links for public facts; the board
  applies published frameworks and is not those people.
- Never write a department's output yourself. If a sub-agent fails, run it once
  more; if it fails again, run that skill yourself or report it to the founder.
- The panel is simulated buyers and the plan is a projection. Say it once in the
  report. Panel answers are never testimonials.
- Not financial, legal or tax advice; the report names what a professional should
  check (from `founder/ops.md` and `founder/cfo.md`).

## Output

`founder/ceo/charter.md`, `founder/ceo/decisions.md`, `founder/ceo/status.html`,
`founder/ceo/report.md`, and
through the departments everything in `founder/`, ending with
`founder/business-plan.md`.
