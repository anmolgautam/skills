---
name: social
description: Use when planning or writing X or LinkedIn posts, threads or replies for a founder or product, turning shipped work into posts, building an audience from zero, or judging a tool that automates social activity.
---

# Social: X and LinkedIn

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

## Do not use when
- The audience is not on either network in any way you can show.
- Nobody will answer replies.
- The goal is follower count. Followers who will never use the product are not progress.

Other networks, video and paid promotion are outside this skill.

## Pick one place first
Choose where the wedge audience already talks about the problem, by looking, not by assumption. A network is only a candidate until you find five real threads about the problem there (five is a working choice).

Post from the **person's** account. A new brand account with no followers has almost nobody to speak to.

## Rules (checked 2026-12-29)
- **LinkedIn:** its [User Agreement](https://www.linkedin.com/legal/user-agreement) (8.2) bans bots and unauthorised automation that post, comment, like, share or message, and software or extensions that scrape. Its [help page](https://www.linkedin.com/help/linkedin/answer/a1341387) includes AI agents that automate the website; approved tools through official APIs are allowed. Its [community policies](https://www.linkedin.com/legal/professional-community-policies) forbid fake profiles, spam, artificially raising engagement, and agreeing ahead of time to like or reshare each other's posts.
- **X:** the [terms](https://x.com/en/tos) bar access other than through published interfaces, including scraping. The [developer guidelines](https://docs.x.com/developer-guidelines) say browser automation brings permanent suspension, automated likes are prohibited, and bot accounts must be labelled. Since 23 February 2026, self-serve API replies are only allowed when the author mentioned or quoted the replier ([changelog](https://docs.x.com/changelog)).
- **X AI reply bots:** the developer guidelines say no written approval is needed; a search excerpt of the help-centre automation rules (page blocked to us) says approval is required. Do not run one.
- **X engagement pods:** X's authenticity help page, seen only as a search excerpt, bars coordinating to exchange likes, reposts or follows. Do not do it on either network.
- **LinkedIn and AI text:** LinkedIn [says](https://news.linkedin.com/2026/keeping-conversations-real-on-linkedin) posts that look AI-generated and lack a clear perspective are less likely to travel beyond your own network. Start each draft from a view or detail only the owner has. If there is none, ask; do not post. The owner writes comments and replies themselves.
- **X's feed code is [public](https://github.com/xai-org/x-algorithm).** For You drops posts older than 48 hours, shows an author's repeat posts less, and discounts posts to people who do not follow you. Reports count heavily against a post. So do not post in bursts, and do not annoy people.
- **Disclosure:** posts promoting your own product or employer should make the link clear in the post ([FTC](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)).

So: no auto-likes, auto-follows, auto-comments, auto-DMs, pods or bought engagement. You write drafts; the owner publishes.

## Starting from zero
1. Profile says what the owner makes and for whom. Pin one post that shows the product working.
2. Find 10 to 20 accounts where the audience gathers. The owner replies by hand with something useful: an answer, a data point, a respectful disagreement. With no followers, replies are the main way to be seen: they show under the other person's post, though X's For You feed does not push them to strangers. Answer every real comment on your own posts.
3. Post from real work: a bug and its cause, a decision and the trade-off, a before and after, a limit you found.
4. Choose a pace the owner can keep for a month. There is no verified best frequency or hour; test and record.

## Turning work into posts
From commits, issues or support messages pick one moment that changed something. Ask: who cares, what did we learn, what can we show? A version bump is not a post. Never publish private code, customer names or messages without permission.

## Writing
- One idea per post. First line states the actual point, truthfully; no bait.
- Specific beats general: the real error, command, number or screenshot.
- Show the thing. An image or short clip of the real product beats a description. For a clip: start on the result, show one task in the real product, cut everything else. It needs no studio.
- Threads only when the material needs the space. Each part must add something.
- End with a question only if the owner wants the answers. No "like if you agree".
- Keep the owner's voice from `brief.md`. Cut: "not X, it's Y", "game-changer", "here's the thing", rows of one-line paragraphs, emoji bullets, stacked hashtags.
- Never invent a story, customer, metric or "I was wrong" arc. Every factual claim needs `ship` status in `proof.md`, not only numbers: "works offline" is a claim. A roadmap item or an issue is not proof.
- X: write text a person can read; code as an image needs alt text or a link to the source.
- LinkedIn: say what happened at work and what follows for the reader, not a lesson dressed as confession.

Posts with links usually reach fewer people ([LinkedIn data](https://buffer.com/resources/data-linkedin-links/), from a scheduling vendor, not an experiment). Put the substance in the post so it works without a click, and judge by visits. We make no claim about best formats or times.

## Output
In `assets/`: one file per post, holding only the final text, and any image. In `notes/`: the account, the proof id of each claim, and what reply would count as success.

**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval.

## Judging the result
Count what the bet names: relevant replies, conversations started, visits that did something. Impressions and likes are weak evidence. Low numbers on a new account are expected; change one thing at a time over several posts before concluding (`marketing-wing:measurement`).

## A bad result
Ten generic "tips" posts, a calendar with no source material, drafts that could belong to any product, or any scheme to fake attention.

## Credit
Adapted from `social` in coreyhaines31/marketingskills (MIT) and `x-devs` and `linkedin-technical` in jonathimer/devmarketing-skills (MIT). Changed: cut algorithm, timing, frequency and benchmark claims, other networks, templates with invented examples and tool promotion; added checked automation and authenticity rules and a from-zero path.
