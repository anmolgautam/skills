---
name: reddit
description: Use when looking for users or feedback on Reddit, deciding whether to mention a product in a subreddit, drafting a post or reply, or understanding why one was removed, downvoted or got an account actioned.
---

# Reddit

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

## What is checked and what is not
Reddit asks automated tools not to read its site, so **nothing about Reddit's own rules is checked here**. Before the first post, the owner opens the [Reddit Rules](https://redditinc.com/policies/reddit-rules) and Reddit's help pages on spam and vote manipulation, and tells you anything that affects the plan. This skill gives no ratio of promotional to other posts, and no karma or account-age threshold. Treat any such number you have heard as unverified. The hard rules below are ours.

**Subreddit rules decide.** Each community sets its own on self-promotion, links, AI-written text and showcase days. You may not be able to read Reddit: ask the owner to paste the sidebar, wiki and pinned posts. No rules in hand, no draft.

## Do not use when
- The product has no subreddit where its problem comes up.
- The owner only wants to drop links and leave.
- The aim is to get AI assistants to cite you. Posting for that is unproven, and reads as spam.
- The owner will not use their own account and name their connection to the product.

## Hard rules
- One account per person, used by that person. No extra accounts, no borrowed or bought accounts.
- Never ask for upvotes or comments, or arrange them. No team or friend pile-ons.
- **Always disclose** ("I built this", "I work on this") in the post or comment itself, not only in the profile. The [FTC](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) expects a material connection to be clear where the endorsement appears.
- No posing as a neutral user, no planted "what do you use?" questions.
- The owner posts by hand. Nothing here posts, replies, messages or votes.
- After a removal or ban, do not repost or use another account. Ask the moderators politely, once.

## AI-written text
We found no checked site-wide statement either way. Do not assume it is welcome.
- If the subreddit bans AI-written content: give the owner facts and questions only. Write no sentences for posting.
- Otherwise: a draft is raw material. The owner rewrites it in their own voice and adds what only they know. Keep the draft in `notes/`, with that instruction at the top.
- Either way, the owner's exact final text is saved in `assets/`, then reviewed and approved before it is posted. A live reply cannot wait for that: the owner writes it, using only claims that are already `ship`.

**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval.

## Starting from zero
1. List 3 to 5 subreddits where the wedge audience asks about the **problem** (not where founders promote to each other).
2. For each, record: rules on self-promotion and AI text, showcase threads, what gets removed, and two or three recent threads about the problem. Save as `<root>/products/<slug>/research/reddit-map-YYYY-MM-DD.md`.
3. Owner reads and answers questions for a while with no mention of the product. The aim is to learn words and objections (feed `marketing-wing:customer-research`) and to be a real participant.
4. Mention the product only where it answers what was asked, after the useful answer, with disclosure, and with alternatives named fairly.
5. For a standalone post: use the showcase thread if there is one. Otherwise ask the moderators first. Saying what you want to post costs little and a removal costs more.

## A post worth making
- Teaches or shows something on its own: the problem, what was tried, what failed, how it works, limits.
- Readable without clicking the link.
- Title states the content plainly, in that community's style.
- Ends with a specific question the owner actually wants answered.
- Written for that one community. The same text in several subreddits reads as spam.

## Replies
Answer the objection, concede what is true, do not argue with moderators or downvoters. A reply that only says "check out X" helps nobody and reads as an advert.

## Failure signs
| Sign | Likely cause | Do |
|---|---|---|
| Removed quickly | Rule or filter | Reread rules, message the moderators |
| Visible to the owner but not when logged out | Removed or filtered | Ask the moderators; do not repost |
| Downvoted, "this is an ad" | Product first, value second | Stop posting; go back to answering |
| No replies | Wrong community or nothing to discuss | Record it, try a different angle later |

Measure qualified replies, trials or issues from that thread, not upvotes. Lock the target first (`marketing-wing:measurement`).

## A bad result
A draft without disclosure, a plan based on a made-up posting ratio, the same text for five subreddits, or anything that hides who is speaking.

## Credit
Adapted from `reddit-engagement` in jonathimer/devmarketing-skills (MIT). Changed: removed unverified subreddit sizes, tolerance ratings, ratios and month-by-month schedule, comment templates that pitched, ads advice and tool promotion; added disclosure, AI-text handling and the subreddit map.
