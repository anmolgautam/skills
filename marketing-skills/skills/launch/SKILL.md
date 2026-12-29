---
name: launch
description: "Use when planning or running a launch or announcement: a new product, a major feature, a beta or waitlist, Product Hunt, or deciding whether something is ready and worth announcing."
---

# Launch

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

A launch is one cycle, however many channels and days: a locked bet, assets, an independent review, the owner's approval, then shipping. "Do not launch yet" is a valid result of this skill. This skill produces the plan and the assets. It publishes, sends and spends nothing. Run the gates with `marketing-wing:marketing-loop`.

## 1. Size it
| Change | Treatment |
|---|---|
| New product or a new job it can do | Full launch: page, demo, posts, a date. Email only if people already signed up for it |
| Improvement users will notice | One post or email, changelog |
| Fixes and polish | Changelog |

Launch again when something real ships. Do not split one release into a week of thin posts.

## 2. Ready?
Two ways to fail: hiding until it is perfect, and announcing something that breaks.

### Clean-machine quickstart (always)
Someone from the target audience, or a fresh environment (new container, VM or account), follows **only the public quickstart**: no help, no existing config, no knowledge from building it. Write it down in the cycle's `notes/quickstart-check.md`:

```
Who or what ran it · date · version · starting state
Steps followed, from the public page
Result: first success (what they got, time taken) | exact blocker (step, command, error text)
```

A fresh environment proves the steps work, not that a person understands them; say which you did. If you could not run one, the result is `not run`, never a pass.

### Do not launch yet
Say it in those words, first, if **any** of these is true:

- The quickstart was not run, or ended in a blocker.
- The product cannot do its one job completely, or nobody in the segment has a reason to choose it.
- A claim or fact the launch depends on has no `ship` row in `proof.md`.
- Price, limits or beta status are not stated.
- Nobody can answer for the first two days, or nobody can roll back.
- The success metric cannot be counted (test the event, or name the source).

```
Do not launch yet.
Blocking: <condition> · evidence
To unblock: <action> · owner · date to re-check
Instead, now: <e.g. a watched first-use session with one person>
```

A date, a waiting audience or effort already spent does not lift a condition. Do not turn it into a launch with caveats, or draft posts "to send anyway". If the scope keeps growing, cut back to the one job and set a date to re-check.

## 3. Bet before assets
Agree the metric, target, floor, sample and measure date with `marketing-wing:measurement`, and lock them. Choose a number near value (people who got the result), not views or stars alone.

## 4. Channels
Pick two or three the segment actually uses.

| Kind | Examples | Use |
|---|---|---|
| Direct and owned | your list, users, people you interviewed, your repo | First. These people already know you or the problem |
| Communities and platforms | HN, Reddit, X, LinkedIn, Product Hunt | Reach, on their rules |
| Borrowed audiences | a newsletter, a podcast, a maintainer you know | A specific, honest ask |

Send channel work to `marketing-wing:hacker-news`, `marketing-wing:reddit`, `marketing-wing:github-open-source`, `marketing-wing:social`, `marketing-wing:emails`, and page copy to `marketing-wing:copywriting`. Read each one before drafting for that channel. **Never draft Hacker News text:** the owner writes it by hand.

**With no audience:** a launch will not create one by itself. Expect little, say so in the bet, and lead with direct messages to named people who have the problem. A quiet first launch to twenty of them teaches more than a public one nobody sees. Keep the big channels for when the first users have confirmed it works.

If the product needs others to be there first (a marketplace, templates, a community), say who fills it on day one, openly.

## 5. Product Hunt, if the segment is there
From its launch guide, checked 2026-12-29: do not ask for upvotes or reward them, and do not pay for votes or comments; ask for feedback; do not drop links in communities you have never taken part in ([promotion rules](https://help.producthunt.com/en/articles/17734384-5-how-to-promote-your-launch-and-what-to-avoid)). A closed beta nobody can join usually is not a good fit, and being featured is an editorial choice ([featuring](https://help.producthunt.com/en/articles/17734341-2-what-kind-of-products-get-featured)). Re-read both before launching.

## 6. The plan
Write `notes/plan.md`, sized to the people who will do it. A small product usually needs one or two weeks, not months.

```
Launching: <one sentence> · for <segment> · date
Bet: <pointer to bet.md>
Before: date · task · owner
Day: time (with zone) · channel · asset file · who answers
After: day 2, day 7, measure_on
Pause if: <errors, signup broken, repeated serious complaint>
Not doing: <channels and why>
```

Then the assets: one file per channel, the page change, a demo script, likely questions with true answers. Customer quotes only with permission. For a launch of code that already shipped, or a launch with a site change, open `references/checks.md`.

## 7. Review, approve, ship
1. Finish all assets. A separately launched session or the owner reviews them with `marketing-wing:marketing-review`. A subagent of the writer does not count.
2. Ask the owner to approve, and wait.
3. Keep live notes (status, replies, problems) in the cycle's `notes/`. They are never published and never hold a new claim. An answer that needs a claim without a `ship` row waits until it has one.
4. The owner publishes, in plan order. Record **each place** with its own `mw ship`: the same approved revision can be shipped many times, one record per place, so the whole launch stays one cycle.
5. Check each link is live before the post that points to it, and that the published text matches what was approved.

**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval.

## 8. After
Answer questions while they arrive. On the measure date record the number and sample as they are, then the lesson and the next action. With few users that is usually a watched first-use session, not another post. Send repeated confusion to the page or product. A launch with no result is still a learning; do not pick a kinder metric afterwards.

## Do not use when
- It is a fix or a small change. A changelog line is enough.
- There is nothing anyone can try yet. Use `marketing-wing:customer-research`.

## A bad result
- A forty-item checklist written for a company with a sales team.
- "Success" defined after launch day.
- Posting the same text everywhere.
- Asking friends to upvote, unmarked accounts, invented urgency.
- An announcement for something that is still behind a flag.

## Credit
Adapted from coreyhaines31/marketingskills `launch` (MIT), which uses Jason Cohen's "simple, lovable, complete" and an owned/rented/borrowed channel model, and from `launch-readiness` in the Product Marketing Toolkit by Hyde & Larkin (github.com/Hyde-and-Larkin/product-marketing-toolkit), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changed: tied to the marketing loop, small-team timeline, zero-audience path, verified platform rules; company stories, enablement material and the paid-audit pitch removed.
