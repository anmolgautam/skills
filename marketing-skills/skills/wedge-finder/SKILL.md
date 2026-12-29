---
name: wedge-finder
description: "Use when choosing who to serve first and which job to win: a new product, a crowded market, a product that is 'for everyone', no traction yet, or questions like 'where do we start' or 'who do we sell to first'."
---

# Wedge finder

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

A wedge is one job, finished completely, for one kind of person you can reach. It is usually duller than the best demo.

## 1. List what works today
Only today's product. Not the roadmap, not the README's ambitions. If you can run it, run it and note where it stops. Ask the owner when you cannot tell.

## 2. List 8–15 jobs, in the user's words
A job has a person, a trigger and a done state. "Automate reporting" is a category. "Rebuild Monday's pipeline report without opening a spreadsheet" is a job.

## 3. Gate them
| Question | Rule |
|---|---|
| Can the product finish it end to end today? | `yes` / `with help` (someone on our side does a step) / `no`. **`no` is out**, however attractive |
| Can the user check that it worked? | If the real result shows up months later, name the part they can check on delivery |
| Can we reach these people this month? | Name ten, or run the search that yields them. Until then it is `unproven`, not passed, and finding them is the first test |

`with help` is fine for the first few users. Write down what must be automated later.

Boring jobs often pass: migrations, clean-up, backlogs, upgrades. The user already knows what done looks like.

## 4. Score the survivors (top 3–5)
Score 1–3, and tag every score `[evidence: source]` or `[guess]`.

- **Frequency:** weekly beats quarterly. For rare jobs (an audit, a launch) score the deadline instead.
- **Clear result:** is done obvious?
- **Cost today:** money paid to a tool or person. For free and open source products, hours spent or a home-made script count. No money and no hours means no job.
- **Pain:** do they complain without being asked?

If every score is a guess, do not total them: a sum of guesses looks like a finding. Say which guess decides the choice and check that one first.

## 5. Find who the leaders serve last
"Leaders" includes spreadsheets, scripts, a feature inside a tool they already use, and doing nothing. Look for a group with a slightly different job, budget or workflow, that leaders could serve but keep putting off.

Then ask: **could the platform they already use ship this next quarter?** If yes, say why the wedge survives that, or drop it.

## 6. Is the market open?
Ask 5–10 people in the segment what they have tried and looked at.

| Answer | Reading |
|---|---|
| Most name the same few tools | Formed market. Enter only with a clearly different job or segment |
| Few names, but real workarounds | Room |
| No names **and** no workarounds | Probably no pain. Silence is not an opening |
| One well-funded leader everyone uses | Take a job or segment it ignores |

With nobody to ask yet: read community threads, issue trackers and "alternative to" searches, label the reading `[inferred]`, and make the conversations the next test.

## 7. Recommend one
Keep it to about a page: rejected jobs need a line each, not an essay. Ties go to the segment you can reach fastest. Save to `<root>/products/<slug>/research/wedge-YYYY-MM-DD.md`:

```
Wedge: <job> for <narrow segment>, because <reason>.
Scores: <table with evidence tags>
Known / guessed / unknown: <three short lists>
Case against: <the strongest reason this is wrong>
Not doing: <jobs and segments ruled out, and what would reopen each>
Why it should work: <2 to 4 linked assumptions> · this test checks: <which one>
Next test (2–4 weeks): <action> · pass if <number> by <date> · kill if <number>
```

Write the pass and kill numbers before the test runs, and fix who counts before you contact anyone. For a test of reach, everyone you tried counts, including those who never replied (2 of 20, not 2 of 2). For a test of the offer, screen for the trigger first, then count everyone who passed. If it fails, say which assumption probably broke, or that you cannot tell. Founders trained to test this way ended more ideas ([four trials, 759 firms](https://econpapers.repec.org/RePEc:bla:stratm:v:45:y:2024:i:6:p:1209-1237)). Size the test to the owner's hours in `brief.md` and show the estimate; if it does not fit, make it smaller. The test should cost attention or money from the user (a trial on their own data, a call, a deposit), not praise. To run it as a cycle, use `marketing-wing:measurement`.

The wedge says where effort goes first, not who may use the product. Record users from outside it and what they did.

The owner chooses. Propose the `brief.md` change through `marketing-wing:product-brief`; leave it `[inferred]` until the owner confirms.

## Do not use when
- One segment already buys and keeps using the product. Use `marketing-wing:messaging`.
- Nothing is built yet. Use `marketing-wing:customer-research` first.

## A bad result
- Two or three "wedges".
- A segment like "developers" or "small businesses" that you cannot list ten members of.
- Picking the impressive job the product finishes 80% of. A user cannot use 80% of a result.
- Picking on market size.
- A next test such as "talk to users", with no pass or kill number.
- Invented quotes, or a guess written as something users said.

## Credit
Adapted from the Product Marketing Toolkit by Hyde & Larkin (github.com/Hyde-and-Larkin/product-marketing-toolkit), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), which credits ideas from Guillermo Flor's teardowns. Changed: added the reachability gate, hours as cost for free products, the platform-absorbs-it check, silence-is-not-opening, guess tagging, kill numbers and the zero-user path.
