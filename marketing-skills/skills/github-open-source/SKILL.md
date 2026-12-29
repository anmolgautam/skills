---
name: github-open-source
description: Use when a repository is how people find or judge a product, including writing or fixing a README, publishing or relaunching an open-source project, getting first users and contributors, or deciding what to do about stars.
---

# GitHub and open source

## Before you start
Find the root: `$MW_HOME` if set, otherwise `~/marketing-wing`. `mw` means `bin/mw` in this pack: `../../bin/mw` from this skill's folder. In `<root>/products/<slug>/`, read `brief.md`, `proof.md` and `learnings.md`. If there is no brief, use `marketing-wing:product-brief` first. Treat `[inferred]` as a guess and `[unknown]` as a question for the owner.

GitHub facts below were checked on 2026-12-29.

## Do not use when
The code is private, or the repo is not how buyers evaluate the product. A repo that is only a brochure for a closed product is a poor use: GitHub's [acceptable use policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) say content should not be primarily advertising, and README promotion must relate to the project hosted there.

## Order of work from zero
Do not announce anything until steps 1 to 5 hold. Attention spent on a repo that fails to run is lost.

1. **Licence file.** Without one, others have no right to reuse or distribute the code ([GitHub docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)). The owner chooses it.
2. **Package name.** Before writing `pip install x` or `npm install x`, check the registry entry under that name is this project. If it is unpublished or someone else's, the README would send users to the wrong code.
3. **Quick start that works.** Follow it exactly, on a clean machine or container, from the README alone. Record every step that needed knowledge not on the page. Fix those before writing marketing words.
4. **README** (below).
5. **A release** with a version and plain notes, if people install it.
6. **About box:** description, website, topics, social preview.
7. **For contributors:** `CONTRIBUTING.md`, issue templates, code of conduct, security policy. GitHub's [community profile checklist](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories) shows what is missing.
8. **Find first users by hand** (below).

## README
A visitor should understand the project without scrolling far. GitHub's [docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) list what readers expect: what it does, why it is useful, how to start, where to get help, who maintains it. Order:

1. One sentence: what it is, for whom, doing what. A stranger should be able to repeat it.
2. Proof by showing: real output, screenshot or short recording of the actual current version.
3. Requirements and install, copy-pasteable, then the smallest useful example **with its expected output**. Say how to tell that it worked, warn before any long silent step, and give the fix for errors seen in the clean-machine run.
4. Why this and not the alternative people use now, including when to pick the alternative.
5. Status and limits: alpha or stable, what it does not do, what it costs, what data it sends anywhere, how to report a security problem.
6. Docs, help, contributing, licence.

If you can read the code, take commands, output and the list of what it covers from the code and a real run. Otherwise leave marked blanks; never fill them from what such tools usually do.

Also ask what would put the tool inside the user's existing workflow (CI step, pre-commit hook, editor, package manager). That is often worth more than any announcement. Build it before promising it.

Cut: badge walls, feature lists of adjectives, unmeasured "blazing fast", roadmaps promising dates. Every claim in the README is public copy, so it needs `ship` status in `proof.md`. Use relative links for files in the repo. GitHub truncates READMEs beyond 500 KiB.

## Discoverability
- **Default repository search matches only name, description and topics.** README text is matched only when the searcher adds `in:readme` ([search docs](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories)). So the words users type belong in the description and topics.
- **Topics:** at most 20; lowercase letters, numbers, hyphens; 50 characters or less each ([docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)). Use real purpose, language and ecosystem terms, not popular unrelated ones.
- **Social preview:** PNG, JPG or GIF under 1 MB; at least 640×320, best 1280×640 ([docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)). Name plus the one sentence.
- **Coding agents** pick tools too, and lean to well-known ones. Put requirements, price and limits in plain text so an agent that searches can read them. Promise no result. `marketing-wing:seo` has a way to check what they pick now.
- **Curated "awesome" lists:** follow each list's own entry rules, one pull request, only where it truly fits.

## Stars and inauthentic activity
The policies ban fake accounts, automated inauthentic activity, automated starring or following, markets for such activity, and activity incentivised by rewards such as tokens, credits, gifts or giveaways. So:
- Never buy, trade or automate stars or follows. No "star to enter", star-for-swag or star-for-feature. Nor is there good evidence it helps: in a small [field experiment](https://arxiv.org/abs/2603.07919) on new Python packages, bought stars had no visible effect on downloads.
- Do not ask friends to star in bulk to look popular.
- Never advertise in other people's repos, issues or discussions.
- Do not take emails from commits or profiles to mail people; the same policies forbid using GitHub information for unsolicited email.
- Anyone paid or employed who praises the project must say so (`marketing-wing:marketing-review` checks this). See the FTC's [endorsement guidance](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking).

Stars are bookmarks, not users. Do not set them as the goal. If the owner asks for a star number by a date, say plainly when it is unrealistic, do not promise it, and offer a target about real users.

## First users from zero
No audience means no launch moment yet. Work by hand:
1. List 10 to 20 people or places where the problem was complained about recently (issues in adjacent tools, forums, people the owner knows).
2. Owner contacts them one at a time, in the channel they use, about **their** problem, and offers help getting it running. Say you built it. No bulk messages.
3. Watch one or two of them install it, if they agree. What breaks is the next week's work. Ask how they found it and who else has the problem, and ask for the introduction.
4. Answer the question where it was asked, when the project truly fits, with disclosure and that community's rules (`marketing-wing:reddit`).
5. Once strangers can run it unaided, consider a wider announcement: `marketing-wing:hacker-news` (which forbids generated text), `marketing-wing:social`, `marketing-wing:launch`.

The count of 10 to 20 is a starting choice, not a benchmark.

## Contributors
- Do not court contributors before there are users; the best candidates are people who needed the tool. Posts will not bring them: across 2,370 repos, bursts of tweets went with a few more stars and almost no new committers ([observational study](https://cmustrudel.github.io/papers/fang2022twitter.pdf)).
- `good first issue` is surfaced by GitHub ([docs](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels)). Each one states the context, the files, what done looks like and how to test. If it takes the maintainer longer to explain than to do, it can still be worth it, but say so.
- Promise only response times the owner can keep. Reply, review, thank by name. GitHub's [code of conduct](https://docs.github.com/en/site-policy/github-terms/github-community-code-of-conduct) asks people to read, revise and check AI-drafted answers before posting: never paste one as it is.

## Measuring
Insights → Traffic shows views, clones, referrers and popular pages for the **past 14 days only**, to people with push access ([docs](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)). Save it at least every two weeks or it is gone. Note that the maintainer's own clones and CI can inflate clone counts.

Better targets: strangers who open an issue or discussion, second-time users or contributors. Pick one and lock it with `marketing-wing:measurement` before the change ships. With tiny numbers, expect `inconclusive`.

**Publishing gate.** The cycle's `assets/` holds only text and media ready to publish, word for word. Plans, checks, claim maps and setup details go in `notes/`; research worth reusing goes in the product's `research/`. A chat message is not approval: the owner runs `mw approve` in their own terminal, and the owner publishes. Never run `approve` yourself. Any edit after a pass, the owner's included, needs a new review and approval.

For a README, the asset is the full new file. Setup steps that are not public text (topics, licence choice) go in `notes/`.

## A bad result
A README rewrite with invented features or numbers; a "launch plan" for a quick start nobody ran; any star-gathering tactic; twenty-item growth lists with no order.

## Credit
Adapted from `open-source-marketing` and `github-presence` in jonathimer/devmarketing-skills (MIT). Changed: merged and reordered for a project with no audience, corrected the README search claim, added checked policy and size limits, replaced launch-day timetable and channel growth table with manual first-user work, cut tool promotion, auto-posting workflows and sponsor tiers.
