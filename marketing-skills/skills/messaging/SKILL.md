---
name: messaging
description: "Use when deciding how to position a product or what it should say: writing or rebuilding positioning, value propositions, a one-line description or a message guide, or when people do not get what the product is."
---

# Messaging

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

Positioning decides what the product is compared with and who it is for. Messaging is the words built on that. Do them in order.

## 1. Position, in this order
Each step depends on the one before. Do not start at the category.

1. **Alternatives.** If this product did not exist, what would the person honestly do? Usually a script, a spreadsheet, an assistant, a built-in feature, or nothing. Named rivals come second.
2. **Differences.** What can this do that those cannot? Each needs a `proof.md` row. No row means it is a claim to prove, not a difference.
3. **Value.** For each difference: "so you can ___". Group into one to three themes.
4. **Who cares a lot.** The people for whom that value is urgent. If it is "anyone", go back.
5. **Category.** The frame that makes the strength obvious to them. Prefer a category they already search for, or a narrow slice of one. Inventing a category means selling the problem and the product; with little reach, do not.
6. **Trend (optional).** Only if it truly changes why they act now. Never bolt on a fashionable one.

If step 2 comes up empty, stop. Tell the owner: this is a product gap, and wording will not close it.

## 2. With no customers yet
- Positioning is a hypothesis. Mark it `[inferred]`.
- Write **two** positions that differ in alternative or segment, not in adjectives. Name the cheap test that picks one.
- Keep the position sharp inside and the door open outside: public text says "for X", not "only for X". Tighten it when several real users share traits.
- Use words people wrote in public about the problem (`marketing-wing:customer-research`). Never write a quote for a customer who does not exist.
- Proof you can have on day one: a working demo, the code, a before and after on real input, a measured run of your own.

## 3. One promise
Choose the single outcome a user would repeat to a colleague. Everything else supports it. If you cannot choose, the positioning is not done.

## 4. Message layers
Write one or two sentences per layer. Use only the layers the reader needs.

| Layer | Answers | Lead with it when |
|---|---|---|
| Shift | What changed, so the old way now costs more? | They do not know they have a problem |
| Problem | Which pain, in their words, at what cost? | They feel it but have not looked |
| Value | What this does, how, and the proof | They are comparing |
| Versus | What the alternative does well, where we differ | They already use something |

Then a small map, one row per real barrier:

| What they say | What the product does | What they get | Proof id |
|---|---|---|---|

Include the barriers against switching ("I already have a script"), not only the pain.

Note the moments that send someone looking, from real `trigger` quotes; one is enough to start, and unknown ones stay unknown. Use the moment where it fits. Keep the product's name and core words the same, and change them on evidence, not boredom.

## 5. Test before keeping it
- **Swap:** could a competitor say the sentence unchanged? Rewrite.
- **Instead:** does it beat what they do now, not only beat rivals?
- **So what:** can the reader see what changes for them?
- **Repeat back:** show the line to five real people in the segment, never to a model playing them. Ask "what is this, and who is it for?" Count the right answers. Compliments do not count.
- **Delivery:** can the product do all of it today?

These test the words. Keep them apart from tests of the product (does it work on their input?), and name both.

## 6. Output
One page. Cut any layer or row that changes nothing the owner will do. Save to `<root>/products/<slug>/research/messaging-YYYY-MM-DD.md`:

```
For <who>, who <struggle>.
<Product> is a <category> that <one promise>.
Instead of <honest alternative>, it <difference>. [proof ids]

Layers · barrier map · words to use and avoid · claims still needing proof · the test
```

The statement is an internal check, not copy. Never paste it on a page. A statement filled in without doing section 1 is worthless.

The owner decides positioning. Propose `brief.md` changes through `marketing-wing:product-brief`, and list new claims for `proof.md` as `needs-proof`.

## Do not use when
- You need the page itself. Use `marketing-wing:copywriting`.
- You do not yet know who it is for. Use `marketing-wing:wedge-finder`.

## A bad result
- A headline that lists features.
- Four full layers and a persona set for a product nobody has used.
- A "difference" every alternative shares (fast, simple, AI-powered).
- A new category name for a product with no audience.
- Proof made of adjectives, or a number with no source.
- A rival described only by its weaknesses.

## Credit
Adapted from the Product Marketing Toolkit by Hyde & Larkin (github.com/Hyde-and-Larkin/product-marketing-toolkit), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and from the April Dunford advisor notes in coreyhaines31/marketingskills (MIT), which summarise *Obviously Awesome*. Changed: positioning comes before layers, proof-id links, a zero-customer path, a repeat-back test; sales enablement material removed.
