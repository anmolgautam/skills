---
name: content-strategy
description: Use when deciding what to publish and why, choosing between article, docs, tutorial or demo ideas, planning technical content for developers, starting content with no traffic, or asking why published content brought no users.
---

# Content strategy

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

## Do not use when
- Nobody knows who the product is for: use `marketing-wing:wedge-finder` and `marketing-wing:customer-research`.
- The first-run experience is broken or undocumented: fix that; it is the content that matters.
- The owner needs users this week: talk to people directly. Search content is slow.
- Writing one page: `marketing-wing:copywriting`.

## Starting from zero
With no traffic there is no data, so start from real questions:
1. Collect them: what people asked when shown the product, support messages, issues, forum threads about the problem. Keep the exact words and the link.
2. **Fill docs gaps first:** quick start, the main task, the comparison people ask about, limits and pricing. These serve every other channel.
3. Then one piece per cycle, with its distribution chosen **before** writing. A piece with no route to a reader is not ready: who will see it, where, and why would they pass it on?

## Gate for every idea
Answer all five in one line each. A missing answer means no.
1. Who is the reader, and what are they trying to do?
2. Where did this question come from? (a quote or link, not "people want this")
3. What does ours add that existing pages do not: our data, a working example, a tool, a tested answer, an honest opinion from experience? Read the current top results before saying.
4. How does it reach them?
5. What would the reader do next, and how will we see it?

Choose among survivors by: how close the reader is to needing the product, how strong answer 3 is, and effort. Judge with words, not invented scores.

## Pick the kind that fits the need
| Reader needs | Make | Bar |
|---|---|---|
| To learn by doing | tutorial | works start to finish on a clean setup |
| To solve a task | how-to | starts from the goal, no theory lecture |
| To look something up | reference | complete and current |
| To understand a choice | explanation or design write-up | states trade-offs and when not to |
| To compare | comparison | sourced, dated, says where others win (`marketing-wing:competitive-intel`) |
| To trust you | post-mortem, benchmark, build story | method shown so it can be checked |

## Technical content
- Run every command and snippet before publishing. State versions and environment.
- Show expected output and the common error with its fix.
- Benchmarks: publish the script, data, hardware and what you did not test. Otherwise do not publish numbers.
- Mention the product where it is the honest answer. A tutorial that only works by buying something should say so at the top.
- Dates and versions on the page; decide who updates it. Stale instructions cost trust.

## Search and AI answers
Google's [spam policies](https://developers.google.com/search/docs/essentials/spam-policies) (checked 2026-12-29) call mass pages made mainly to manipulate rankings, however produced, scaled content abuse. Its [guide for AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) asks for content with a unique point of view that is not a recap of what already exists. So never plan batches of near-identical keyword pages. When Google shows an AI summary, people click a result about half as often (8% of visits against 15%, among 900 US adults in March 2025, observational: [Pew](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/)). Before writing for search, name what the reader still needs the page for: a tool, data, a working example, first-hand detail. See `marketing-wing:seo`.

## Reusing a piece
Make one solid piece, then adapt the parts that stand alone: a chart, a snippet, a lesson. Rewrite for each place and follow its rules (`marketing-wing:social`, `marketing-wing:hacker-news` forbids generated text, `marketing-wing:reddit`, `marketing-wing:emails`). Owned places (your docs, site, list) keep the value; others can change their rules.

## Output
A short plan in `notes/content-plan.md`: the chosen idea with its five answers, outline, distribution steps, metric and check date. List rejected ideas only if there was a real choice. Not a quarter-long calendar. The finished piece goes in `assets/`.

**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval.

## Judging the result
Decide the measure before publishing (`marketing-wing:measurement`): trials or installs from the page, replies, qualified referrals. For search pieces, set a check date months out; a quiet first week says little. If three pieces bring the wrong readers or none, question the audience and distribution before writing a fourth.

## A bad result
Pillar diagrams and a 40-title calendar for a product with no readers; topics nobody asked about; search volumes nobody measured; "thought leadership" with nothing to say.

## Credit
Adapted from `content-strategy` in coreyhaines31/marketingskills (MIT) and `devrel-content` in jonathimer/devmarketing-skills (MIT). Changed: replaced pillars, weighted scoring, calendar ratios, vendor link statistics and CMS guide with a from-zero method and an idea gate; kept the information-gain test and technical-content discipline.
