---
name: emails
description: Use when writing or auditing email to people who signed up, use or pay for a product, such as welcome, onboarding, activation, launch or update notes, trial and win-back messages, or when mail is ignored or lands in spam.
---

# Lifecycle and launch email

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

## Do not use when
- Cold email to people who never asked: out of scope. Never build lists by scraping or harvesting.
- No signups and no list yet: there is nothing to sequence. Get users first (`marketing-wing:wedge-finder`, `marketing-wing:github-open-source`).
- In-app problems: if users fail at a step, fix the step. Email cannot.

## Find out first
Who is on the list and how they got there; what they agreed to receive; which events the product can actually detect; what tool sends; what they already get. Unknown answers are questions for the owner.

## From zero
With under a few dozen users, send plain emails by hand, one at a time, from the founder: what were you trying to do, what got in the way? Replies teach more than any sequence. Automate only what you have already sent by hand and found useful.

Then add in this order, only when the trigger exists:

| Email | Trigger | Job | Stop when |
|---|---|---|---|
| Welcome | signup | one next step to first value | they reach it |
| Stuck nudge | key step not done after a while | remove the one known obstacle | done, or after one or two tries |
| Activation follow-up | first value reached | the next useful thing, ask for a reply | |
| Trial or payment notices | billing events | state facts, dates, amounts | |
| Release note | a change they would notice | what changed, how to use it | |
| Win-back | cancelled or long quiet | ask why; say what changed, only if it did | one or two, then stop |

Delays are guesses to test, not standards. Set exit rules so nobody is told to do what they already did.

## Each email
- One job, one main link or ask.
- Subject says what is inside. No fake "Re:" or "Fwd:", no false urgency, no deadline that is not real, no condition hidden from the subject.
- Open with why they are getting it. Plain text is a sound default for a small product.
- Thanks, apologies and personal stories: the owner writes them. Give facts, not wording.
- Each email in a sequence adds something new. Segment versions must differ in substance, not only in the name.
- No invented testimonials, user counts or results. Claims need `ship` status in `proof.md`. Missing quote: leave a marked placeholder and say what to collect. The FTC's rule bans [fake testimonials](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers).

## Law and delivery (checked 2026-12-29)
**US, [CAN-SPAM](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business).** Covers commercial email, including business-to-business:
- truthful From and routing details, subject not deceptive;
- say it is an advertisement;
- include a valid physical postal address;
- clear way to opt out that keeps working for at least 30 days after sending ([15 U.S.C. 7704](https://www.law.cornell.edu/uscode/text/15/7704)); honour it within 10 business days; no fee, login or extra steps beyond a reply or one web page.

Purely transactional messages are treated differently, but a mixed message can count as commercial. When unsure, include the opt-out and address.

**Other countries** (EU, UK, Canada and others) often require consent before marketing email. Their rules were **not checked** here: ask the owner where recipients are and check the official source before sending.

**Gmail [sender guidelines](https://support.google.com/a/answer/81126).** All senders: SPF or DKIM, and keep the spam rate in Postmaster Tools below 0.3%. Over 5,000 messages a day to Gmail: SPF, DKIM and DMARC, and on marketing mail both one-click unsubscribe headers and a clearly visible unsubscribe link in the body. Before blaming copy for poor results, check authentication and whether mail arrives at all.

## Output
In `assets/`, one file per email: subject, preview, body and link, as the reader will get them. In `notes/email-setup.md`: each email's trigger, audience, delay, exit rule and metric, and what the owner must set up (events, unsubscribe, address, authentication). Nothing is sent by this skill.

**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval.

## Judging the result
Measure the action the email asks for, and replies. Open rates are a weak signal; do not build the bet on them. Never use unsubscribes or complaints as the bet's metric: there, more would read as better. Agree an upper limit for each before sending, write it in `notes/`, and pause sending if it is passed. With small lists, most tests will be `inconclusive`; read the replies (`marketing-wing:measurement`). For positioning inside the copy see `marketing-wing:copywriting`.

## A bad result
A seven-email drip for a product with nine users, triggers the product cannot fire, urgency or social proof that is made up, or a commercial email with no way out.

## Credit
Adapted from `emails` in coreyhaines31/marketingskills (MIT). Changed: cut sequence lengths, timing and subject-length numbers, vendor table and migration note; added by-hand first stage, exit rules and checked legal and sender requirements.
