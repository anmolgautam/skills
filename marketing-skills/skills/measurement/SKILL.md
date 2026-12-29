---
name: measurement
description: Use when choosing a metric, baseline, target, floor or sample for a marketing bet, setting up a way to count something, recording or reading a result, judging whether a change is real, or when numbers are small, disputed or look too good.
---

# Measurement

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

A bet is locked before the work so that nobody can move the target after seeing the result. This skill fills in those fields, and later reads the number without flattering it.

## 1. Pick one number near real value
Ask: **if this number went up and nothing else did, would the owner be glad?** Work back from what the product is for, and take the closest step you can count.

| Closer to value | Further away | Vanity on its own |
|---|---|---|
| Came back and used it again; paid | Finished one real task; asked a real question | Views, impressions, likes, stars, followers |

For a free or open-source product, value is use: a finished first run, a second week, an issue from a stranger. A vanity number can sit in `observe` notes. It cannot be the metric.

**Can you count it today?** Trigger the event yourself and find it in the source. Check that it does not also count you, CI, bots or repeats, and that it fires on success, not on start. If you cannot count it, change the metric or build the counter first. Do not lock a bet on a number nobody can read. Do not add tracking the user is not told about. **Package downloads are not users:** they can include automated installs and repeats. Check what your registry filters out.

**Do people come back?** If the job recurs, check that before betting on more reach, once each person has had another occasion to need it: a week for a daily tool, a quarter for a quarterly one. With a few users, list them and ask the ones who left. If they had the occasion and did not return, the next bet is the product or its first run, not traffic. For a one-off job, count people who finished it. If you cannot see returns, write `unknown`.

## 2. Fill in the bet

| Field | How to choose it |
|---|---|
| `metric_type` | `count` for how many. `rate` for a share of a known group, as a fraction: 30% is `0.3` |
| `success_event` | The exact event, so that two people would count the same |
| `eligible` | Who could have done it. For a rate, this is the denominator |
| `window` | How long each person gets, and the dates. Everyone counted must have had the full window |
| `source` | The log, page or query, so anyone can read it again |
| `baseline` | The same number over a past window of the same length. `0` only if the thing did not exist. If you have never counted it, count first and bet later |
| `target` | The smallest result that would make the owner do more of this |
| `floor` | Below this you stop, with no debate |
| `min_sample` | See below |
| `measure_on` | Last person's window, plus time for the data to arrive |

Set target and floor by the decision, not by other companies' averages. **We keep no benchmarks here:** a "typical conversion rate" comes from someone else's traffic. Ask the owner two questions: "What number would make you spend another week on this?" and "What number would make you drop it?" If target and floor lead to the same action, there is no bet.

## 3. Small numbers
Most new products have a handful of users. Two checks before you lock:

**Can you reach it?** Count who you can really get in front of. If `min_sample` is more than that, the bet will end `inconclusive`. Pick a commoner event, a longer window, or a different method.

**Could one or two people flip the verdict?** Move the result by two people. If the verdict changes, the sample is too small for that target and floor. Widen the gap or raise the sample.

How unsure a 30% result is (95% Wilson interval, calculated):

| Eligible | Succeeded | Could plausibly be |
|---|---|---|
| 10 | 3 | 11% to 60% |
| 40 | 12 | 18% to 45% |
| 100 | 30 | 22% to 40% |
| 400 | 120 | 26% to 35% |

So below about 100 people, only large differences mean anything. Skip A/B tests: ship the better version and compare it with a clear floor.

Below about 20 people, counting is the wrong tool. **Watch people instead.** Three to five watched first uses show where it breaks. The bet can be a count of people who finish without help. Write the reason in `sample_why`: for example, "five people are enough to find a step that blocks most of them, not enough to know a rate".

## 4. Read the result
On or after `measure_on`:

1. Open the `source` and count again from the raw rows. Get the same answer two ways.
2. Compare the live text with `shipped/`. Answer `--live-matches` honestly.
3. Record it. `mw` works out the verdict:
   - `mw result <slug> <n> --value V --sample S --live-matches yes|no`
   - for a rate: `mw result <slug> <n> --count C --eligible E --live-matches yes|no`
4. Report the raw numbers first ("12 of 40"), then the verdict, then what it does not show.

**Early looks** go in `mw observe`. They never count as a result, however good they are. The same goes for numbers that expire before `measure_on`: save them on time.

**If the number is wrong** (a broken counter, the owner's own clicks, the wrong dates), say so before you record it. A counter that never worked gives no result: explain it to the owner, and abandon the cycle with that reason. Do not estimate. Once recorded, a result stays.

## 5. What a number cannot tell you
- **One post before, a rise after** is not proof that the post did it. Say "after", not "because of". List what else happened that week.
- **Sources undercount.** People copy links, switch devices and block trackers. A tagged link gives a minimum. Ask new users "where did you hear about us?" and keep both answers.
- **Totals hide the mix.** One big thread can look like growth. Check without the largest source.
- **A group you found afterwards** ("it worked for designers") is an idea for the next bet, not a finding from this one.
- **Near misses.** 19 against 20 is `hold`. The locked line is what makes the other verdicts worth believing. If the target was wrong, write that as the lesson and set a better one next time.
- **Too good.** A result far above what you expected is a counting fault until you have looked for one. Repeat a win before spending more on it.

## Do not use when
- There is no decision waiting on the number. Do not build a dashboard nobody will act on.
- You need reasons rather than counts: `marketing-wing:customer-research`.
- You are choosing what to bet on: `marketing-wing:marketing-loop`.

## A bad result
"Impressions up 300%." A target chosen after a peek. A rate with no denominator. "Directionally positive" about nine people. A borrowed industry average used as the target. A metric that also counts the owner's test runs.

## Credit
Adapted from `launch-scorecard`, Hyde & Larkin Product Marketing Toolkit (CC BY 4.0) and `analytics` and `ab-testing`, coreyhaines31/marketingskills (MIT). Changed: written for products with few users, absolute floor and target instead of ranking past launches, calculated intervals; benchmarks, tool setup guides and experiment-velocity targets were removed.
