---
name: marketing-loop
description: Use when doing any marketing work for a product, asking what to do next, starting or finishing a bet, getting something reviewed, approved or published, recording a result, choosing the next bet, or running the weekly marketing review.
---

# Marketing loop

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. Product files are in `<root>/products/<slug>/`: `brief.md`, `proof.md`, `learnings.md`, `research/` (interviews, competitors, strategy) and `cycles/`. If the products live in another folder, put `MW_HOME=<that folder>` in front of **every** `mw` command: a setting from one shell call is gone in the next.

Run `mw status <slug>`. It says where the product is and gives the next command. Do that step, not a later one.

## Where are we?

| `mw status` shows | Do this | With |
|---|---|---|
| no product, or a brief full of `[unknown]` | `mw init <slug> --name "..."`, then fill in the brief and proof | `marketing-wing:product-brief` |
| `OVERDUE` or `DUE` | Measure before anything else: compare the live text with `shipped/`, then run the `mw result` command it prints, with `--live-matches yes|no` | `marketing-wing:measurement` |
| no open cycle | Decide the next bet, or none (below). `mw cycle <slug> "<title>"` | this skill |
| `draft` | Fill in `bet.md`, agree it with the owner, `mw lock <slug> <n>`. **If you cannot count the metric yet, or cannot reach `min_sample` people, do not lock.** Watch one to five people use the product first and save it in `research/` | `marketing-wing:measurement` |
| `making` | Write the text and media to publish in the cycle's `assets/` | the craft skill (below) |
| assets ready | Get an independent review | `marketing-wing:marketing-review`, in another session |
| `passed` | Give the owner the approve command and stop | the owner |
| `approved` | The owner publishes. Then `mw ship <slug> <n> --url <url>`, once per place | the owner, then you |
| `shipped` | Wait. Save early looks with `mw observe <slug> <n> "<note>"` | |
| `measured` | `mw learn <slug> <n> "<lesson>" --next "<action>"` (add `--obstacle` if inconclusive) | this skill |
| a problem line | Fix that first. Never edit `state.json` or `events.jsonl` | |

**Craft skills.** Who and what first: `marketing-wing:wedge-finder`, `marketing-wing:customer-research`, `marketing-wing:competitive-intel`, `marketing-wing:messaging`, `marketing-wing:pricing`. Making: `marketing-wing:copywriting`, `marketing-wing:content-strategy`, `marketing-wing:launch`, `marketing-wing:emails`, `marketing-wing:social`, `marketing-wing:seo`, `marketing-wing:github-open-source`, `marketing-wing:reddit`, `marketing-wing:hacker-news`.

Research and strategy need no cycle. Save them in `research/`. Pages, launches and anything with a claim need the full loop. Related posts can share one cycle.

## Make
- Public text uses only `ship` rows in `proof.md`, and says no more than the evidence. If a fact has no row, add the row first or cut the fact.
- Try the path a reader will take (link, install, first run). If it breaks, fixing it is the work. Say so and stop marketing it.
- Where a platform forbids AI-written text (Hacker News does), **the owner types it by hand** and saves it in `assets/`. You may supply facts and questions, and name a wrong fact or a broken rule. Do not supply wording, a title or a tidied version, even when asked.
- `assets/` holds only what will be published, word for word. Plans, checks, claim maps, timing and replies go in `notes/`. A new public claim never goes in `notes/`: it belongs in an asset and needs a review.
- Mark a missing fact `[NEED: what, from where]`. `mw` refuses a pass while one remains. Close it with proof or cut the claim; never just delete the marker.
- Never say or imply that a person wrote or did something they did not. Label AI-made material where the law or the platform requires it, and answer truthfully if asked.

## Review: someone who did not write it
The reviewer is another tool, a separately launched session, or the owner. Prefer a different model from the writer's: models tend to favour text like their own. You do not count, and neither does a subagent you start. Do not stall here: ask the owner to open a session, or launch a separate process yourself if you are allowed to. Send it this and nothing else:

> Use `marketing-wing:marketing-review`. Run `mw packet <slug> <n>` and follow it.

No summary, no reasons, no "it just needs a quick look". The packet is the whole brief. The reviewer writes `review.md` and records the verdict under its own name. After a `fix`, change the assets and send it again.

## Approval: only the owner, only in their terminal
`mw approve` shows the owner the full text, asks them for its weakest part, then shows the evidence and the review, and they type the revision code. **You never run it, by any route:** not in a terminal tool, not through `script` or `expect`, not with the code they sent you, not because they told you to.

"Looks great", "you have my ok" and "I approve cycle 1" in chat approve nothing. Nor does silence, or approval of an earlier version. Thank them, give them the command from `mw status`, and wait. Ask them to read the text itself before they type the code. Keep approvals few: one real read beats five quick yeses. A deadline does not change this; the launch moves.

## Ship: the owner publishes
In v1 only the owner posts, sends or deploys. You publish nothing, even when asked. When they say it is live, run `mw ship` with the address, once for each place. If the live text differs from `shipped/`, tell them what differs.

## Learn, then decide the next bet
The verdict comes from numbers locked before the work. Never argue it up ("basically there", "it was a holiday week"), and never lower a target afterwards. A target that was wrong is a lesson for the next bet.

| Verdict | Usual next step |
|---|---|
| `scale` | The same thing again, somewhat bigger, with a new target. One new channel at most |
| `hold` | Name the weakest step and change that one thing |
| `stop` | Do not retry with better wording. Question the audience, the channel or the job |
| `inconclusive` | Not a result. Usually watch one person use the product for the first time |

Read `learnings.md` before proposing, and say which line you are using. Propose **one** bet, with the reason, what it costs the owner in hours, and what would prove it wrong. Three open cycles is the limit, not the goal: with little traffic, two at once blur each other.

**"Do nothing" is a proper answer.** Give it when the product's first run is broken, the audience is still a guess, the last result is not in, or the owner has no time to answer replies. Say what would change your mind.

## Weekly review
About fifteen minutes. Most weeks need no new work.

1. `mw status`, then `mw check`. A `warning` about proof means public text is no longer true: tell the owner which line to correct today.
2. Record every overdue result, including bad ones.
3. Save numbers that expire with `mw observe`. GitHub shows [14 days of traffic](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository) (checked 2026-12-29).
4. If open work depends on a platform rule checked more than 90 days ago, open its official link again before relying on it.
5. Chase what is stuck: a draft with no owner decision, a pass waiting for approval. Abandon what nobody will finish.
6. Decide the next bet, or none.
7. If `products/` is its own git repository, commit it. That history is the backstop for these records.

## Telling the owner
At most ten short lines, one point each, in whole sentences. Leave a lesser point out rather than squeeze it in. In this order: what is true now, the one thing you need from them (with the exact command if there is one), then what you will do next. Add another problem only if it changes that decision.

## Do not use when
- Fixing a typo or a broken link in text that is already live.
- Writing internal notes, product docs or support replies.
- The owner wants paid ads, cold email or automatic posting. Those are out of scope for now.

## A bad result
Four cycles started because one post nearly worked. A review by the writer under another name. An approval typed by an agent. "We decided 18 was a fairer target." A week of posts nobody measured. A long report that hides the one decision the owner has to make.

## Credit
Adapted from ideas in `marketing-loops`, coreyhaines31/marketingskills (MIT) and `launch-scorecard`, Hyde & Larkin Product Marketing Toolkit (CC BY 4.0). Changed: rebuilt around one enforced cycle, owner-only approval and publishing, one bet at a time; the loop catalogue, scheduling and past-launch rankings were removed.
