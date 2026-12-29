# Being named in AI answers

For questions about whether assistants name a product, why they name others or get facts wrong, and whether `llms.txt`, crawler rules or "GEO" tactics matter. With no public pages yet there is nothing to find: do the basics in this skill and `marketing-wing:github-open-source` first.

Platform facts were checked on 2026-12-29. We make no claim about what any assistant "prefers to cite": no platform page we found supports the common recipes.

## What Google says
From its [guide to AI features in Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide):
- Ordinary SEO still applies; AI Overviews and AI Mode draw on the Search index.
- A page must be indexed and eligible for a snippet, and the site must be included in Search generative AI features in Search Console. Check that setting.
- Not needed for Google: `llms.txt` or other AI files, special markup or schema, chopping text into chunks, rewriting for machines. Keep an `llms.txt` only if some other service you use reads it.
- Do not chase inauthentic mentions. Do not spin up pages for every query variation; that is scaled content abuse.
- What helps: original, first-hand, accurate content that people find useful.
- Search Console has a performance report for these features. Check what it counts before you use it: at launch it showed impressions, not clicks.

Bing Webmaster Tools has an [AI Performance report](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview) (public preview when announced, February 2026) showing citations in Copilot and Bing's AI summaries.

## Crawlers: separate search from training
Check robots.txt and any firewall or bot-blocking rule. Whether to allow training is the owner's decision; do not change it silently.

| Company | For search answers | For training | Fetches a user asks for |
|---|---|---|---|
| [OpenAI](https://developers.openai.com/api/docs/bots) | `OAI-SearchBot` | `GPTBot` | `ChatGPT-User` |
| [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | `Claude-SearchBot` | `ClaudeBot` | `Claude-User` |
| [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) | `PerplexityBot` | not this bot | `Perplexity-User` |

OpenAI says sites that opt out of `OAI-SearchBot` are not shown in ChatGPT search answers. OpenAI and Perplexity say robots.txt may not apply to user-requested fetches. Google's [`Google-Extended`](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) token does not affect Google Search.

## Measure before changing anything
1. Write 10 to 20 prompts a real buyer would ask: the problem, "best tool for X", "alternative to Y", and "what is <product>". Use their words from research. Freeze the list. The count is a practical choice, not a standard.
2. The owner runs them by hand in the assistants their audience uses, in a fresh session, search on where offered. Do not script consumer chat apps against their terms.
3. Record date, assistant, settings, named or not, what was said, who else was named, URLs cited.
4. Answers vary between runs. Run each more than once and report "named in 3 of 24 answers", never "we rank second". 3 of 24 fits anything from about 4% to 31%, so a small rise is not a result.
5. Report prompts that name the product apart from those that do not. A new product should expect about zero on the second kind. That is a starting point, not a failure, and a poor first bet.

For a bet, this is a `rate` metric: the success event is an answer that names the product, eligible is every answer collected, and `min_sample` is a number of answers (`marketing-wing:measurement`). It shows what happened, not why.

## Then act, in order
1. **Fix wrong facts.** Find the cited page. Correct your own pages; ask others politely with evidence. Make price, limits and description agree across site, docs, repo and profiles.
2. **Fix access:** indexing, snippets, crawler blocks, text only visible after script or login. The main AI crawlers did not run JavaScript when [tested in 2024](https://vercel.com/blog/the-rise-of-the-ai-crawler).
3. **State it plainly** on a public page: what it is, for whom, what it does not do, price, how it differs. An assistant cannot repeat what is nowhere written.
4. **Earn real mentions** where the cited pages are: useful answers with disclosure, honest reviews, a listing that fits. No paid or fake mentions, planted forum posts or "best X" lists that rank yourself first, under any name: Google's [spam policies](https://developers.google.com/search/docs/essentials/spam-policies) now cover attempts to manipulate its AI answers. An honest comparison that says where others win is fine (`marketing-wing:reddit`).
5. Re-run the same prompts on the locked date.

## Coding agents (developer tools)
In a fresh scratch project, give the agents your users use the task, without naming the product. Record what they pick or build themselves, and why. They favour established tools, so a new one may simply be missing. No tactic is proven to change that. What helps any reader also helps them: install steps, price, limits and "when not to use this", in plain text in the README and docs.

## Referrals
Look for visits from assistant domains in analytics and Search Console. An answer may produce no click, and a visit may arrive untagged, so treat it as a lower bound. Asking new users "how did you hear about us" helps.

## A bad result
A visibility score from one run; promises of citation; `llms.txt` sold as a ranking fix; a batch of generated comparison pages.
