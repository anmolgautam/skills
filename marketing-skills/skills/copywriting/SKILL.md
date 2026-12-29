---
name: copywriting
description: "Use when writing, rewriting or editing page copy: a homepage, landing page, pricing or feature page, a headline, or a draft that sounds generic, salesy or machine-written."
---

# Copywriting

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

## The claim rule
Public copy may state only claims marked `ship` in `proof.md`. Where the page needs something you do not have (a URL, real output, a price), write `[NEED: short label]` in place. A requested claim you cannot support gets **no slot on the page**: no empty "Time saved" line. Put it in the NEED list with what would unlock it. Do not drop it silently.

A claim sneaks back in four ways:
- **A condition goes missing.** "Up to 40% on annual plans" is not "40% off".
- **An implication becomes a fact.** "Syncs hourly" is not "always up to date".
- **A softer echo.** An uncitable user count returns as "trusted by teams".
- **A credential or absolute nobody supplied.** "Expert", "secure", "every", "never".

"Free", "open source", "private", "works with X" are claims too. So is a comparison with a rival.

## 1. Decide how much to change
| Given | Do |
|---|---|
| A one-line ask, or generic company-speak | Build from the brief. Free on angle, never on facts |
| A draft with a real voice | Keep its argument, words and emphasis. Fix the buried point, vague lines and structure |
| "Fix this line" | Change that line and the minimum around it. Note any serious problem elsewhere in one sentence |

Say which case it is, in one line.

## 2. Set up
One reader, where they came from, what they already know, their main doubt, and the **one** action. If the page needs two actions for two audiences, it may need two pages.

## 3. Draft
The first screen answers: what is this, is it for me, what changes for me, what do I do next. A good order is the discomfort they have now, the better state, the step that gets them there.

- Headline: the one promise. Draft three from different angles and pick one. Make at least one show the failure itself, as the reader would meet it (the error, the wrong line, the lost evening). A real one from a `ship` row beats a description of the category.
- Name the category and audience plainly somewhere above the fold.
- Use the common word, and keep the technical terms this reader uses. Readers scan, so each heading states its section's point.
- Each section answers the next doubt: how does it work, why believe it, what about my case, what does it cost, how do I leave.
- Stop when the doubts run out. Do not add sections because pages usually have them.
- Button text says what happens: "Run it on your repo", not "Get started".
- A link must go somewhere real. With no destination, write `[NEED: URL]` in your notes, never a dead or invented link.

## 4. An early product
No users means no logos, counts or testimonials. Use what exists: a real screenshot or command and its output, a short recording, the source, your own measured run with its conditions, a plain "beta", and who it is **not** for. Never write a sample testimonial, even as a placeholder that looks real.

## 5. Test each line
1. Can the reader picture it?
2. Could it be shown true or false?
3. Could a competitor say it unchanged? Then it says nothing.

Fail two and rewrite from the facts. Also ask of each feature "so what changes for them?" and of each benefit "where is the proof?"

## 6. Edit in passes
Clarity, then voice, then so-what and proof, then the path to action (unanswered doubts, surprise costs, unclear next step). Then open `references/ai-tells.md` and run its check on every draft.

For each edit, can you say why it is better, not just different? If not, revert it. Keep their words ("ship" stays "ship"). Remove hedges, but never a fact's own condition.

## 7. Deliver
Write the copy to the cycle's `assets/`.

**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval.

Give these with it, in `notes/`:

```
Claim map: each factual statement → proof id, as [P3] (status)
NEED list: gap · what would unlock it
Two alternative headlines, if asked for a new page
```

Two cases, handled differently:
- **Unsupported** (no evidence, or `cut`): leave it off the page.
- **True per `brief.md` `[confirmed]`, but no `ship` row yet** (what it does, what it needs, what it cannot do): keep the sentence in the draft with `[NEED: proof row]` after it, say what file, command or page would show it, and ask `marketing-wing:product-brief` to add the row. Plain facts and limits need a `ship` row too. An emptied page helps nobody review it, and hiding limits misleads.

The page cannot pass review while any `[NEED` marker remains. Remove a marker only when its `ship` row exists or the sentence goes with it. Keep explanations and notes outside the copy.

If the page is not what stands between the product and its goal (nobody would arrive on it yet), say so in one line. If asked for a file in a fixed form (HTML, a component), put only that in the file.

Then have a separately launched session, or the owner, review it with `marketing-wing:marketing-review`. You and your subagents cannot review your own copy.

## Do not use when
- Who it is for or what makes it different is not decided. Use `marketing-wing:messaging`.
- It is an email. Use `marketing-wing:emails`.
- It is a channel post. Use `marketing-wing:social`, `marketing-wing:hacker-news`, `marketing-wing:reddit` or `marketing-wing:github-open-source`.

## A bad result
- Fills gaps with plausible numbers or names.
- Reads fine for any product in the category.
- Every line punches, so none does.
- A full landing-page template for a tool that needs a headline, a command and a demo.
- Fake deadlines, guilt on the decline button, hidden terms.
- A rewrite when a line edit was asked for.
- Promises a conversion lift, or polishes words when nobody arrives.

## Credit
Adapted from coreyhaines31/marketingskills `copywriting` and `copy-editing` (MIT), including material that source adapted from Profound's `skills-marketing-library` (MIT). Changed: claims tied to `proof.md` with a claim map, early-product proof, shorter process; headline formula banks, conversion figures, company stories and self-scoring panels removed.
