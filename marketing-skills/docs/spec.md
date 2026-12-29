# Marketing wing: spec (v1.7, 2026-12-29)

## Why
The owner builds several products and wants one marketing team in a box that works for any of them and gets better each cycle. It must be critical: it should stop weak work, not produce more of it.

**Fails if:** it publishes something false; it produces lots of content nobody measures; success is redefined after results arrive; each product needs its own setup; it needs a paid tool.

## Approaches considered
| Approach | Trade-off | Decision |
|---|---|---|
| Install three public packs as they are | Quick, but three rival briefs, about 7,800 tokens a session, promotion and errors kept | No |
| Write everything ourselves | Consistent, but throws away good expertise | No |
| Curate the best skills around one brief and one enforced loop | More work once, then one system | **Yes** (owner, 2026-12-29) |

## Layout
Everything in this folder is installed together.
- `skills/<name>/SKILL.md`, optional `references/*.md` one level deep.
- `bin/mw`: Python 3 standard-library CLI that enforces the loop. `tests/`: `python3 -m unittest discover -s tests`.
- `products/<slug>/`: private data per product. Kept in the user's home, never in this pack (an update may replace it) or in the product's own repo (which may be public). Give `products/` its own private local git history.
- `CREDITS.md`, `licenses/`: authorship (MIT and CC BY 4.0 require it).

## Product files
- `brief.md`: product, audience, wedge, alternatives, difference, objections, voice, goal, channels. Every fact is tagged `[confirmed]`, `[inferred]` or `[unknown]`. Only the owner or a cited source makes something confirmed.
- `proof.md`: table `| id | claim | evidence | source | checked on | status |`, status `ship`, `needs-proof` or `cut`. Public copy may use only `ship` claims. That includes plain facts: `product-brief` seeds a row for each capability, requirement and known limit, with the file, command or page that shows it.
- `learnings.md`: dated lines, each pointing to a cycle and its result. Never edited to look better later.
- `research/`: research and strategy documents (interviews, competitors, wedge, messaging, pricing). `init` creates it. Never published as is.
- `cycles/NNN-<title>/`: `bet.md`, `assets/`, `review.md`, `state.json`, `events.jsonl`, `notes/` (live launch notes: timing, replies, problems; never hashed, never published, never a new claim), `seen/` (copies of the text the owner was shown at approval, to list what changed next time) and `shipped/` (frozen copy).

**Root rule (one rule for the CLI and every skill):** `$MW_HOME` if set, otherwise `~/marketing-wing`. Product files are at `<root>/products/<slug>/`.

## The loop
`brief -> bet -> make -> review -> approve -> ship -> measure -> learn -> next bet`

| Step | Who | Gate enforced by `mw` |
|---|---|---|
| bet | agent drafts, owner agrees | `lock` needs every bet field below; then hashes `bet.md` |
| make | agent | needs a locked bet |
| review | a separately launched session (another tool, or a fresh process) or the owner. A subagent of the writer does not count | verdict `pass` or `fix`. `pass` needs `review.md`, freezes the exact asset set, and records the cited proof rows |
| approve | **owner only, in a real terminal** | see Approval |
| ship | **owner publishes in v1**; the agent only records it | needs approval of this exact revision; refuses if the bet, asset set or a cited proof row changed, or a cited row is no longer `ship`; copies the approved bytes to `shipped/`; needs `--url` or `--where`. May be repeated for the same approved revision, one record per place, so a launch over several channels or days stays one cycle |
| measure | agent | needs a shipped cycle and the locked date; verdict computed from locked numbers |
| learn | agent drafts | needs a recorded result; closes the cycle |

**Bet fields:** hypothesis, audience, channel, metric, metric_type (`count` or `rate`), success_event, eligible (who is counted; the denominator for a rate), window, source, higher_is_better (must be `yes`; restate the metric if not), baseline, target, floor, min_sample, sample_why, measure_on, made_by.

**Approval.** `approve` refuses unless stdin and stdout are a terminal. It shows, in this order: the full text of every text asset (other files by name and path) and, when an earlier revision was approved or shown, what changed since. Then the owner types one line, the weakest part of the text, before anything of the review is shown; it is required, recorded in the approve event and never published. Then: each cited claim with its evidence and source; the bet, target, floor and min_sample with its reason; writer and reviewer; the review, including its smaller notes; and last a revision code (at least 8 hex characters) made from the bet, assets, review and cited proof. The owner types that code. There is no flag to skip it and no quote field: a chat message never counts as approval of a revision. An agent must never run `approve`, by any route, including a terminal tool. `mw` cannot fully prevent that, and says so.

**Review.** `packet <slug> <n>` prints a fixed reviewer brief: the locked bet, asset paths, proof rows and checklist, with no writer commentary. `review.md` lists each factual claim with its proof id (`[P3]`) and describes one consequential claim the reviewer checked at its source. `pass` is refused without either that claims table or the line `No factual claims.` `mw` cannot know that a reviewer missed a claim. `pass` is also refused while any text file in `assets/` contains `[NEED`. `--reviewer` must differ from `made_by`.

**Results.** A rate takes `--count` and `--eligible`; the value and sample are computed. A count takes `--value` and `--sample`. `result` also needs `--live-matches yes|no`: whether the published text was compared with `shipped/` and matched. `no` is recorded in `learnings.md`. An early look is saved with `observe` and never sets a verdict.

**Verdict:** `inconclusive` if sample < min_sample; otherwise `scale` if value >= target, `stop` if value < floor, else `hold`. Computed, never typed. `mw` writes the verdict word into `learnings.md` itself.
**Inconclusive still teaches:** `learn` always needs one lesson and one `--next` action; when inconclusive it also needs `--obstacle` (an observed obstacle, or `cause unknown`). For a product with few users the usual next bet is a watched first-use session, not another post.

**Records.** `events.jsonl` is append-only and each line includes the hash of the previous one. `check` replays it, compares it with `state.json`, the files and `learnings.md`, and fails on any mismatch. It proves the local record is consistent. It does not prove who typed something, nor what a live URL says, so the loop skill also compares the published text with `shipped/`.
**Bounded:** at most 3 open cycles per product (open = locked, not learned and not abandoned), and at most 3 unlocked drafts. A cycle with a result cannot be abandoned. Abandoned cycles stay visible in `status` with their locked metric. `status` lists overdue measurements first.
**Not every post is a cycle.** Several related posts can be assets of one cycle. The full loop is for pages, launches and anything with a claim.

## `mw` commands
`init <slug> --name N` · `cycle <slug> "<title>"` · `lock <slug> <n>` · `packet <slug> <n>` · `review <slug> <n> --verdict pass|fix --reviewer R` · `approve <slug> <n>` · `ship <slug> <n> (--url U | --where W) [--on DATE]` · `observe <slug> <n> "<note>"` · `result <slug> <n> (--value V --sample S | --count C --eligible E) --live-matches yes|no [--on DATE]` · `learn <slug> <n> "<lesson>" --next "<action>" [--obstacle O]` · `abandon <slug> <n> --why W` · `status [<slug>]` · `check [<slug>]` · `path <slug>`
- `bet.md` fields are `key: value` lines between `---` fences. `target >= floor`, `min_sample >= 1`, `measure_on` is an ISO date. Placeholders (`TBD`, `<...>`, empty) count as missing.
- A `fix` verdict returns the cycle to making. Adding, removing, renaming or changing an asset after a pass voids the pass and any approval.
- Errors go to stderr as `error: <code>: <message>` with exit 1. Codes are stable. No tracebacks for user mistakes.
- Slugs match `[a-z0-9][a-z0-9-]{0,40}`; no path may leave `products/`. State writes are atomic (temp file, then rename). Asset hashing refuses symlinks.
- Every gate above has a test in `tests/test_mw.py` that fails without it.

## Skills (18)
| Skill | Job | Main source |
|---|---|---|
| marketing-loop | Run the loop: what is next, which skill, which gate | ours; ideas from CH `marketing-loops`, HL `launch-scorecard` |
| product-brief | Create and maintain brief.md and proof.md | CH `product-marketing`, HL `context/` |
| marketing-review | Independent critic: positioning, claims, reader reaction | HL `positioning-review`, `claims-proof-audit` |
| measurement | Pick a metric, baseline, floor, sample; read results honestly | HL `launch-scorecard`, CH `analytics`, `ab-testing` |
| wedge-finder | Who and which job to win first | HL `wedge-finder` |
| messaging | Positioning and message layers | HL `messaging-framework`, CH council's Dunford notes |
| customer-research | Learn from interviews, reviews, forums | CH `customer-research` |
| competitive-intel | Sourced view of alternatives | HL `competitive-intel` |
| pricing | Pricing and offer | CH `pricing`, `offers` |
| copywriting | Write and edit pages | CH `copywriting`, `copy-editing` |
| launch | Plan and run a launch, including a clean-machine quickstart check and a "do not launch yet" answer | CH `launch`, HL `launch-readiness` |
| content-strategy | What to publish and why, incl. technical content | CH `content-strategy`, JT `devrel-content` |
| social | X and LinkedIn posts | CH `social`, JT `x-devs`, `linkedin-technical` |
| emails | Lifecycle and launch emails | CH `emails` |
| hacker-news | HN | JT `hacker-news-strategy` |
| github-open-source | README, repo, contributors | JT `open-source-marketing`, `github-presence` |
| reddit | Reddit | JT `reddit-engagement` |
| seo | Search audit and pages; `references/ai-answers.md` covers being named in AI answers | CH `seo-audit`, `ai-seo` |

CH = coreyhaines31/marketingskills, HL = Hyde-and-Larkin/product-marketing-toolkit, JT = jonathimer/devmarketing-skills. Commits are in `licenses/SOURCES.txt`.

## Rules for every skill
1. **Description** starts with `Use when`, at most 350 characters, says when to use it and not how it works.
2. **SKILL.md at most 1,800 words.** Heavier detail goes in `references/`, and SKILL.md says when to open each file.
3. First section after the title is exactly:
   ```
   ## Before you start
   Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.
   ```
   (`product-brief` and `marketing-loop` word this for their own job but still name the root rule and path.)
4. Refer to other skills only as `marketing-wing:<name>`.
5. End with `## Credit`: `Adapted from ... (licence). Changed: ...`, or `Original to marketing-wing.`
6. **No promotion:** no vendor recommended because the source had a deal with it. Free or built-in routes first; a paid tool may be named only as optional.
7. **No unsupported numbers or stories.** Delete a statistic, benchmark or company anecdote unless you opened a primary source that supports it; then link it with the date checked. "It was in the source pack" is not support.
8. **Platform rules** (HN, Reddit, X, LinkedIn, GitHub, Google, email law) must match the platform's own current page, linked with the date checked. If it cannot be checked, say so in the text or cut it. If a site refuses automated reading, do not work around it: ask the owner to read the page. If two official pages disagree, state both and follow the stricter one. Before relying on a rule checked more than 90 days ago, open its link again.
9. **Never** teach vote rings, fake accounts, undisclosed promotion, invented testimonials, scraping against terms, or fake urgency.
10. Where a platform forbids AI-written text (Hacker News does), the owner writes it by hand. No skill, reviewer included, supplies wording; they may only name a wrong fact or a broken rule. Nothing is published, sent or spent by a skill. `assets/` holds only text and media ready to publish; plans, checks, claim maps and setup details go in `notes/`, reusable research in `research/`. Every skill that makes public text carries the same publishing-gate paragraph (checked by `tests/test_skills.py`).
11. Each skill has a `## Do not use when` section and a `## A bad result` section.
12. Plain words, short sentences. Keep the judgement, cut the filler.

## Out of scope for v1
Automatic publishing, paid ads, lead lists and cold email, video generation, dashboards, scheduled runs (offered to the owner once one manual cycle has finished).
