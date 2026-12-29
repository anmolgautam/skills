---
name: hacker-news
description: Use when considering Hacker News for a product, project or article, preparing a Show HN or Launch HN, handling a live HN thread, or working out why an HN post was flagged, died or drew no response.
---

# Hacker News

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

All HN rules below were checked on 2026-12-29. HN changes; reopen the [guidelines](https://news.ycombinator.com/newsguidelines.html) before posting.

## The rule that shapes everything: you write none of it

HN's guidelines say not to put generated text in posts, and not to post generated or AI-edited comments. The moderator's [Show HN tips](https://news.ycombinator.com/item?id=22336638) (edit dated 2026-03-28) go further: do not use an LLM for any of the text, not even to polish it.

So for anything that will appear on HN (title, post text, first comment, every reply):
- **Do not draft it, rewrite it, or suggest replacement wording.** A draft "for the owner to put in their own words" is also out.
- The owner types it by hand. You may check facts and point out a rule problem or a missing fact. You may not hand back a fixed sentence.
- Never automate posting or replying.

What you **may** produce, in the cycle's `notes/`:
- `hn-facts.md`: bare facts the owner can consult (what it does, how to try it, versions, limits, measured results with `ship` status in `proof.md`).
- `hn-prep.md`: the questions the owner should answer in their own post, likely hard questions from readers, and the checklist below.

The owner saves their own final text in `assets/`, so the review and approval cover it. The text there is theirs alone.

**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval.

The same limit holds for any other skill working on this text: a review may name a factual or rule problem but supplies no wording.

If the owner asks you to write the post anyway, say why not, and give them the fact sheet and questions.

## Do not use when
- Nothing can be tried, and there is no article that teaches something.
- The audience is not technical or curious about how it works.
- The owner cannot be in the thread for several hours after posting.
- The real aim is a traffic spike or backlinks. The guidelines say not to use HN primarily for promotion.

## Which kind of post

| You have | Post as |
|---|---|
| Something you made that people can run or hold | Show HN |
| An article, write-up, benchmark, post-mortem | A normal link submission with its original title |
| A YC company launching | [Launch HN](https://news.ycombinator.com/yli.html) |
| A question for moderators | Email hn@ycombinator.com, do not post it |

**Launch HN is only for YC startups.** It is curated with the HN team, each startup gets one, and it uses the title format `Launch HN: <company> (YC S24) - <tagline>`, 80 characters or less. A non-YC product uses Show HN, though the same writing advice applies.

**[Show HN](https://news.ycombinator.com/showhn.html) requirements:**
- People can try it. Landing pages, sign-up pages, newsletters, lists, blog posts and fundraisers do not count.
- Non-trivial, made by the poster, who is around to discuss it. Quickly generated one-offs are not wanted.
- Easy to try, ideally with no signup or email.
- Title begins with "Show HN".
- Minor version releases generally do not qualify; a major overhaul probably does.

**Check for new-account limits first.** On 2026-12-29 HN's [showlim page](https://news.ycombinator.com/showlim) said Show HNs were temporarily restricted because of an influx, mostly from people new to the site. If the owner's account is new, plan to take part first and post later. Do not make another account or relabel the post to get around it.

## Starting from zero
1. The account belongs to a person, not a brand. The tips page asks that the username not be the company or project name.
2. Read HN and comment where the owner knows something. This is worth doing for itself; there is no comment count that unlocks anything that we could verify.
3. Put an email in the profile. Moderators sometimes send a repost invite for work they think deserved more.
4. Search [hn.algolia.com](https://hn.algolia.com) for earlier threads on the same problem. Write down what readers objected to. Those are the questions to be ready for.

## Before the owner posts
- [ ] A stranger can go from the link to a working result. Run it yourself on a clean setup and record what broke.
- [ ] The repo or site says in one sentence what it is.
- [ ] Every factual claim the owner plans to make, not only numbers, is `ship` in `proof.md`: what it does, works with, does not send.
- [ ] Known limits, licence, pricing or how it makes money: written down, not hidden.
- [ ] No "fastest", "first", "best" unless proven and truly needed.
- [ ] Title: plain statement of what it is. No capitals for emphasis, exclamation marks or praise.
- [ ] Nobody has been asked to upvote or comment, and nobody will be.
- [ ] The owner has hours free. Do not tie the post to a press date or another announcement.

**Questions the owner's post should answer, in their words:** What is it? What problem did you hit that led to it? How does it work, and what is different from the obvious alternative? What does it not do yet? What kind of feedback do you want? The text belongs in the submission; if it does not show, add it as the first comment.

## Hard rules
- No asking anyone for upvotes or comments, anywhere: not in chat, email, Slack or social posts. HN's [FAQ](https://news.ycombinator.com/newsfaq.html) says it penalises or bans submissions, accounts and sites that do.
- No booster comments from friends, staff or users. No extra accounts.
- Do not delete and repost. A small number of reposts is fine only if the story had no significant attention in about a year.
- The same project as Show HN again: only for a significantly different version, with a link to the earlier thread.

## In the thread (advice to the owner)
- Reply when comments appear and keep coming back.
- Answer the strongest reading of a criticism. Find what is right in it first. Concede real gaps plainly.
- Readers beyond the critic are the audience. Do not try to win.
- Do not comment on votes or accuse anyone of shilling. Report abuse to hn@ycombinator.com.

## Reading the result
**Expect little, and put that in the bet:** in 2026 the median Show HN had 2 points and under 2% reached 100 ([an AI-written count of 50,857](https://dev.to/errata_desk/i-counted-every-show-hn-of-2026-the-typical-launch-got-two-points-k3g), checked 2026-12-29). Treat silence as information about the title, the fit or the timing, not as permission to push harder. HN does not publish a formula you can game: rank uses points and age, plus flags, anti-abuse software, penalties for heated threads and moderator action.

- **Flagged or [dead]:** check the rules above; email hn@ycombinator.com if it looks mistaken.
- **No replies:** could people try it? Did the title say what it is? Do not repost soon.
- **Thread stuck on one objection:** record it in the cycle's `notes/`, and bring it into the lesson once the result is in. It is often a product or positioning problem.

Measure something the product cares about (working installs, issues from strangers, replies worth following up), not points. GitHub shows only the past 14 days of repo traffic, so record it in time (`marketing-wing:github-open-source`).

## A bad result
Any sentence written for pasting into HN, a plan to "get early upvotes", a best-hour-to-post claim, or a Show HN for a waitlist.

## Credit
Adapted from `hacker-news-strategy` in jonathimer/devmarketing-skills (MIT). Changed: removed drafting and comment templates (HN forbids generated text), limited Launch HN to YC startups, cut posting-time, karma and ranking claims and tool promotion, added checked rules and the fact-sheet method.
