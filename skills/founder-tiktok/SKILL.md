---
name: founder-tiktok
description: >-
  Your TikTok team: ten employees, each a sub-agent with one job (Head of TikTok,
  Trend Researcher, Audience Analyst, Hook and Ideas Writer, Scriptwriter,
  Director, Editor, Community Manager, Data Analyst, Compliance), who run the
  business's TikTok account week by week. They write the account brief, research
  trends and the audience, fill an idea backlog, turn the week's picks into
  scripts, shot lists and edit specs, check every video for guidelines, music and
  claims, schedule it, draft comment replies, and read the account's exported
  numbers with tiktok_metrics.py to decide next week. Two goals: a business
  account that brings customers, or a creator account that earns from views
  inside TikTok (Creator Rewards on videos over one minute, then LIVE gifts and
  subscriptions). The user films and posts; the team never logs in or posts. Use when the user says "run my TikTok",
  "TikTok team", "TikTok content plan", "what should I post on TikTok", "write
  TikTok scripts", "review my TikTok analytics", "make employees for TikTok",
  "earn money on TikTok", "Creator Rewards", or "monetize my TikTok".
argument-hint: "[setup [creator|business] | week | review <videos.csv> | replies]"
---

# founder-tiktok

A TikTok account is a weekly job with ten parts. This skill hires ten employees
for it, one sub-agent each, and runs them as a team. You are the chief of staff:
you hand out the work, pass files between employees, and bring the user the
decisions only they can make. You never do an employee's job yourself, and you
never post, log in or touch the account. The user films and publishes.

What the user typed after `/founder-tiktok`: `$ARGUMENTS`

## The team

The ten briefs are in `${CLAUDE_SKILL_DIR}/team.md`. Read it before the first
run. When you spawn an employee, give it its brief from that file word for word,
the house rules at the bottom of it, the files it reads, and this run's task.

| id | employee | delivers |
| --- | --- | --- |
| E01 | Head of TikTok | the brief, the week goal, the picks, the retro |
| E02 | Trend Researcher | dated, linked trends for the niche |
| E03 | Audience Analyst | viewer personas and their questions |
| E04 | Hook and Ideas Writer | the idea backlog with three hooks each |
| E05 | Scriptwriter | timed beat sheets |
| E06 | Director | shot lists and one shoot-day order |
| E07 | Editor | edit specs: cuts, text, sound, cover |
| E08 | Community Manager | comment replies to post by hand |
| E09 | Data Analyst | the numbers, via the tool below |
| E10 | Compliance | PASS or FIX on every video, with a veto |

Spawn employees in parallel whenever their inputs are ready; the order below
shows what waits for what.

## The tool

```bash
python3 "${CLAUDE_SKILL_DIR}/tiktok_metrics.py" <videos.csv> --out founder/tiktok/metrics/report-<date>.md
```

It reads one row per video, as exported from TikTok Studio or typed in (shape:
`videos.example.csv` in this folder; header names in English are matched loosely,
and `12.5K`, `1,234`, `45%` and `0:15` are understood). It reports engagement,
share, save and comment rates, watch time as a share of length, followers per
1,000 views, the account's medians, the top and bottom videos, a table by format,
views by week, and a rule-of-thumb diagnosis for each weak video. Everything is
measured against the account's own medians. It never fills a missing number.
If the path is not expanded, use the base directory Claude Code printed for this
skill.

## Two goals

The brief records one goal, and every employee works to it.

- **business**: the account brings customers to a business. Success is visits,
  orders or sign-ups. Video length follows the content.
- **creator**: the account earns from views inside TikTok, with no business
  behind it. Success is money paid by TikTok. That changes the work:
  - The main source is TikTok's Creator Rewards Program, which pays per 1,000
    qualified views (RPM) on original videos longer than one minute, once the
    account meets the program's thresholds (commonly published as 18 or older,
    10,000 followers and 100,000 views in the last 30 days, in the countries
    where it runs, Japan among them; some sources report a higher follower bar in
    some countries). Later sources: LIVE gifts and subscriptions, each with its
    own thresholds. E02 checks the current terms on TikTok's own pages at setup
    and every month, with links and dates; nobody relies on numbers in this file.
  - Phase 1, before eligibility: grow followers and 30-day views with videos
    built to pass one minute, so the account is ready on the first eligible day.
    Short videos are allowed when they feed the long ones, and say so.
  - Phase 2, eligible: maximise qualified views on videos over one minute and the
    RPM by format; keep what earns, drop what does not.
  - Original only: no reposts, compilations of other people's clips, re-uploads
    or lightly edited copies. They earn nothing under the program's rules and can
    get the account removed from it.
  - Set expectations: RPM is low per view and varies by country, topic and
    season, and TikTok may cap rewards. The team never promises an income.

## Mode: setup (first run, or no `founder/tiktok/brief.md`)

1. Ask for the goal if the arguments did not give it: business or creator.
   - **business**: read what already exists: `founder/idea.md`,
     `founder/customer.json`, `founder/panel/results.md`, `founder/marketing.md`,
     `founder/brand.md`, `founder/offer.md`. If none exist, ask the user five
     questions in one message: what the business sells, to whom, where, what they
     can film (place, people on camera, phone only or more), and how many videos a
     week they can really make.
   - **creator**: ask in one message: their country, that they are 18 or older,
     current followers and 30-day views (0 is fine), topics they know or enjoy
     enough to make 100 videos about, whether they will show their face or voice,
     what they can film, and hours a week. Then spawn **E02** and **E03** in
     parallel to score three to five candidate niches 1 to 5 on: room for
     one-minute-plus videos that hold attention, series potential, how many
     viewers search or watch it, whether the user can keep making it weekly, and
     whether it is safe for recommendation (no topic TikTok limits). E02 also
     writes `founder/tiktok/research/program-<date>.md`: the current monetization
     programs, thresholds and rules for the user's country, from TikTok's pages,
     linked and dated. Show the user the scores and let them choose the niche.
2. Spawn **E01** to write `founder/tiktok/brief.md`:
   - who the account is for and what a viewer gets from following it;
   - three or four content pillars;
   - the voice (three adjectives and a line it would and would not say);
   - who appears on camera, where it is filmed, the equipment;
   - cadence (videos a week) and target length;
   - the goal (business or creator) and the 90-day target as a number: for a
     creator before eligibility, followers and 30-day views against the
     thresholds in the program file; after it, qualified views and RPM;
   - the business account and music rule: original audio or Commercial Music
     Library only.
3. Show the user the brief in ten lines or fewer and let them correct it. A wrong
   brief makes every video wrong.
4. Then run **week** below.

## Mode: week (default once a brief exists)

Name the week by ISO week, `week-<YYYY-Www>`, and work in
`founder/tiktok/week-<YYYY-Www>/`.

1. **Research, in parallel.** Spawn **E02** (trends) and **E03** (audience). If
   there is a metrics report from last week, give it to both.
2. **Ideas.** Spawn **E04** with both research files. It appends 20 ideas to
   `founder/tiktok/ideas.md`.
3. **Picks.** Spawn **E01** to set the week goal and pick as many videos as the
   brief's cadence (five to seven is typical), and to write the skeleton of
   `plan.md` with one section per video: title, pillar, format, hook, post date
   and time.
4. **Make, in sequence per video, in parallel across videos.** **E05** writes the
   script (for a creator, every earning video runs past one minute: 61 to 90
   seconds is the usual target, with a reason to stay at each quarter), then **E06** the shots and `shoot-day.md`, then **E07** the edit spec
   plus a caption (one or two lines, under 150 characters before hashtags) and
   three to five hashtags: a mix of niche and broad, never unrelated trending tags.
5. **Check.** Spawn **E10** on the whole plan. A FIX goes back to the employee who
   owns that block, then to E10 again. A video that still fails is dropped and E01
   picks a replacement from the backlog.
6. **Calendar.** Write `founder/tiktok/calendar.md`: date, time, video title, status
   (to film, filmed, edited, posted). Post times come from the account's own
   numbers once there are any; before that, say they are a starting guess to test.
7. **Hand-off.** Tell the user, in a short list: what to film and when (from
   `shoot-day.md`), the files to open, and what to export next week for review.

## Mode: review `<videos.csv>`

1. Run the tool on the CSV. For a creator, add
   `--creator --followers <n> --views-30d <n>` from TikTok Studio, and
   `--follower-goal` and `--views-goal` from the program file; include the
   `qualified_views` and `earnings` columns once the account earns (shape:
   `creator.example.csv`, whose numbers are made up for illustration). If the CSV
   is missing columns, the report says which
   metrics it skipped; pass that on rather than guessing them.
2. Spawn **E09** with the report. It writes "What the numbers say" at the top of
   `founder/tiktok/retro.md`.
3. Spawn **E01** to finish the retro: keep, stop, try. For a creator, the retro
   leads with progress to eligibility, or with RPM and qualified views by format,
   and names the short videos worth remaking past one minute. One change to the format,
   hook or cadence for next week, tied to a number in the report, and next week's
   goal.
4. Offer to run **week** with the retro as input.

## Mode: replies

The user pastes comments (or saves them in `founder/tiktok/comments/`). Spawn
**E08**. Give the user `replies.md`: each draft reply next to its comment, the
comments flagged for the owner, and the two or three best answered with a video.
The user posts every reply by hand.

## Rules

- The team prepares; the user publishes. No logging in, posting, scheduling
  through the account, following, liking, commenting or messaging on the user's
  behalf, and no tools that automate any of it.
- No growth tricks against TikTok's terms: no bought followers or views, no
  engagement pods, no bots, no follow-for-follow, no giveaways that require a
  follow or a like unless they follow TikTok's promotion rules and local law.
- No fake reviews, testimonials, follower counts, staged "customer" reactions
  passed off as real, or before-and-afters. Panel quotes from
  `/founder-consumer` are research, never customer quotes.
- Disclose paid partnerships and gifted products with TikTok's disclosure setting.
- Creator goal: original videos only; no promised income; program rules are
  checked on TikTok's own pages, not taken from this file.
- Trends are dated and linked; anything unconfirmed says so. Numbers come from the
  user or the tool.
- This skill is not affiliated with TikTok or ByteDance. Guidelines change: E10
  says what to check, the user confirms the current rule. Not legal advice.

## Output

```
founder/tiktok/brief.md                      the account brief
founder/tiktok/research/trends-<date>.md     dated, linked trends
founder/tiktok/research/audience.md          viewer personas and questions
founder/tiktok/research/program-<date>.md    creator goal: current program rules
founder/tiktok/ideas.md                      the backlog
founder/tiktok/week-<YYYY-Www>/plan.md       scripts, shots, edits, checks
founder/tiktok/week-<YYYY-Www>/shoot-day.md  what to film, in order
founder/tiktok/calendar.md                   what posts when
founder/tiktok/replies.md                    comment replies to post by hand
founder/tiktok/metrics/report-<date>.md      the tool's report
founder/tiktok/retro.md                      keep, stop, try, next goal
```

Next: film, post, export the numbers after seven days, and run
`/founder-tiktok review <videos.csv>`.
