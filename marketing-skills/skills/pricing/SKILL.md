---
name: pricing
description: "Use when deciding what to charge or what the offer is: a first price, free versus paid, tiers, open source monetisation, a price change, or an offer that people like but do not buy."
---

# Pricing and offer

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

Price is the owner's decision. Give a recommendation, its reasons and a way to test it.

## 1. Facts first
- What does the person do today, and what does it cost in money and hours?
- What does one user cost us per month? Count model calls, compute, storage, fees and support. A plan that loses money on its heaviest users needs a limit.
- Who pays: the user, their manager, procurement?
- Has anyone paid, or tried to?

Cost is the floor. The alternative and the value set the range. A rival's price is one data point, not the answer.

## 2. Is it the price or the offer?
When people like it but do not buy, ask which is weak before touching the number:

| Weak point | Fix |
|---|---|
| They do not want the outcome enough | Segment or positioning (`marketing-wing:wedge-finder`) |
| They doubt it will work for them | Proof, demo on their data, fair guarantee |
| Value arrives too late | Faster first result |
| Switching or setup is too much work | Do the migration or setup for them |
| It really costs more than the problem | Lower price or smaller package |

For a service, course, or anything sold with a conversation, open `references/offer.md`.

## 3. Choose what to charge for
The unit should rise when the user gets more value, be easy to predict, and be hard to game.

| Model | Fits when | Watch |
|---|---|---|
| Flat | One kind of user, simple product | Heavy users cost you |
| Per seat | Value grows with people | Teams share logins |
| Usage or credits | Value or cost grows with volume | Surprise bills. Cap on by default, usage visible, a warning before the limit |
| Tiers | Clearly different segments | Do not invent segments |
| Per outcome | The result is measurable and clearly yours | Disputes over credit |

Never say "unlimited" if anything limits it (Cursor [apologised and offered refunds](https://cursor.com/blog/june-2025-pricing) after being unclear about it), and say what one typical task costs.

Start with the simplest that does not lose money. One or two plans until real users show you a third.

## 4. Free, paid and open source
- A free tier is worth it when free users cost little and bring something back: reach, feedback, a path to paid. Otherwise use a trial.
- Open source: keep what one person needs to get value free. Charge for what an organisation needs (hosting, access control, audit, support, guarantees).
- Never move a free feature behind payment quietly. Check the licence before any open-core plan, and tell the owner.
- "Free for now" is fine if said plainly. Do not promise "free forever" without the owner's word.

## 5. First price, no customers
You cannot optimise yet. Pick a price you can learn from.

- Start from what the alternative costs the buyer, choose a round number in that order of magnitude, and write down why.
- Avoid a token price meant only to remove friction: it tells you nothing about whether the value is worth paying for.
- **Ask for money, not opinions:** a paid pilot, a deposit, a pre-order with a refund. "I'd pay for that" is not data.
- Decide the reading in advance: "offer <price> to <n> people by <date>; raise if nobody hesitates, rethink if fewer than <k> pay." With a handful of people this is a signal, not a measurement.
- Use `marketing-wing:measurement` to set it as a bet.

For surveys, price changes and existing customers, open `references/research-and-changes.md`.

## 6. Output
Save to `<root>/products/<slug>/research/pricing-YYYY-MM-DD.md`:

```
Recommendation: <plans, price, unit>
Why: alternative cost · value · our cost per user and margin
What is free and why
Guesses, ranked by risk
Test: <offer> · <who, how many> · <date> · keep or change if <numbers>
```

## Do not use when
- Nobody wants to try the product. A price will not fix that.
- You need the pricing page written. Use `marketing-wing:copywriting`.

## A bad result
- A three-tier grid with features invented to fill the columns.
- A price copied from a rival, or cost plus a margin with no value argument.
- No cost per user for a product that pays per use.
- A discount as the first answer to "not buying". It hides which part is weak.
- Fake deadlines, fake "regular" prices, renewal or cancellation terms hidden from the buyer.

## Credit
Adapted from coreyhaines31/marketingskills `pricing` and `offers` (MIT). The value equation is from Alex Hormozi's *$100M Offers*. Changed: cost-per-use check, open source and zero-customer paths, money-over-opinions test; benchmarks, lift estimates, company stories, psychology tricks and SaaS tier templates removed.
