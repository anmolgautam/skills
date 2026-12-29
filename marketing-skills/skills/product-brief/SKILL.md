---
name: product-brief
description: Use when a product has no brief.md yet, when its audience, price, features or positioning changed, when a claim, number or customer quote needs a proof row, or when another marketing skill finds the brief missing, thin or contradicting the product.
---

# Product brief

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. If `<root>/products/<slug>/` does not exist, run `mw init <slug> --name "<name>"`. It creates `brief.md`, `proof.md`, `learnings.md` and `research/` (interviews, competitor notes, strategy). If they exist, read all of them and update; do not start again. If the products live in another folder, put `MW_HOME=<that folder>` in front of every `mw` command.

Every other skill trusts these two files. A wrong line here becomes a false claim on a page. A blank is safer than a guess.

## 1. Draft it yourself first
Read, in this order: the code and config, a real run if you can do one, the docs and README, every public page (site, repository description and settings, package page, CI status, and whether the security contact works), then exports or notes the owner gave you. **When they disagree, the code and the run win.** The README is a list of claims to check, not a source of proof. Old briefs and research in the repository are notes to recheck, not facts. Run the product only in a throwaway copy with its own data folder, never the owner's live one; if you cannot isolate it, do not run it. Never open `.env` files or credentials. Note the version or commit you read at the top of the brief.

Tag every fact in `brief.md`:

| Tag | Use it when |
|---|---|
| `[confirmed: who or what, date]` | The owner said it, a source anyone can open shows it, or you saw it in the code or a run at a named commit |
| `[inferred: from what]` | You worked it out. Name what from |
| `[unknown]` | Nobody has said. Leave it, do not fill it |

Write the audience as a role in a situation ("solo maintainers who check screenshots by eye before a release"), not a label ("developers"). List doing nothing and a home-made script among the alternatives. Write what it is **not**, and who it is not for.

## 2. Fill in proof.md
One row per claim, ids `P1`, `P2`, … never reused. Seed a row for:
- each thing it can do today, worded no wider than what you saw;
- each requirement (runtime, account, network, operating system, price, licence);
- each known limit, including the embarrassing ones: data it sends, what breaks it;
- each claim already public in the README or site, **even if false**, so nobody brings it back. A true one can share the row of the fact it states.

| Status | Test |
|---|---|
| `ship` | Someone else could open the source today, or repeat your run, and see the claim is true as worded. A requirement, licence or limit can rest on the code or docs. Something it *does* needs a run or a passing test you ran, and with another tool, a run with that real tool |
| `needs-proof` | May be true. The evidence column says what would settle it |
| `cut` | False, stale, or a slogan nobody could check |

`evidence` is what you saw; `source` is where, with the version or commit. Save your run's commands and output in `research/`. Write a `|` inside a cell as `\|`.

**The owner's word confirms the brief. It does not make a proof row `ship`.** "About 500 teams" goes in the brief as said by the owner, and in proof as `needs-proof` until there is a count someone can open. This holds when the owner says to mark it `ship`: tell them what would settle it.

Watch for:
- **Stars, downloads and visits are not users.** Say what was counted, over what dates, and that installs include CI.
- **A source you did not open is not a source.** Recompute any number from its data.
- **"Runs on X"** needs a run on X, not a package label.
- **Words that stretch:** "up to", "only", "first", "fastest", "secure", "private", "offline".

## 3. Customer words
Only exact words, with who said them, where, the date, and permission to publish. A retelling ("Priya said it saved them") is a note, not a quote. **If there is no quote, the section stays `none yet`.** Do not write a sample, a composite or a "placeholder" quote. Offer the owner a two-line message to send the customer instead.

## 4. Ask the owner little
At most **three** questions, and only ones where the answer changes what marketing does next and the files cannot answer. Ask in this order and skip what you already know:

1. Who did you build this for? Name one real person who has the problem.
2. What do they do today instead, and why would they switch?
3. What one thing should marketing change, and by when?

Give each a best guess they can correct ("I think it is freelancers handing over client sites. Right?"). Product bugs are not interview questions: report the ones that make a claim false separately. Put everything else under Open questions in the brief.

## 5. Finish
- Run `mw check <slug>`.
- Add a line under Changes: what changed and why.
- When a fact changes later, change its row here first. A reviewed asset that cites the row will need a new review, and that is intended.
- If a public claim is now false, tell the owner which page and line to correct.

Send the owner at most ten short lines, in whole sentences: what can be said today, what must come down, then the questions. The rest is in the files; do not squeeze it in.

## Do not use when
- You are choosing which audience or job to win first: `marketing-wing:wedge-finder`.
- You are writing the positioning or page itself: `marketing-wing:messaging`, `marketing-wing:copywriting`.
- You want to learn from customers: `marketing-wing:customer-research`. Bring what it finds back here.

## A bad result
A complete-looking brief with no `[unknown]` in it. README slogans copied in as `[confirmed]`. A `ship` row whose source is "owner said so". An invented persona with a name and a favourite podcast. Twenty questions sent to a busy owner.

## Credit
Adapted from `product-marketing`, coreyhaines31/marketingskills (MIT) and the `context/` templates and `claims-proof-audit`, Hyde & Larkin Product Marketing Toolkit (CC BY 4.0). Changed: two files instead of many, a tag on every fact, proof rows for plain facts and limits, three questions instead of a long interview; personas, brand values and paid-ads sections were removed.
