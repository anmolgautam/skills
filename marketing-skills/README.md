# Marketing skills

18 marketing skills for coding agents, and a small script, `mw`, that keeps them to one loop:

`brief → bet → make → review → approve → ship → measure → learn → next bet`

An agent can write marketing quickly. It can also invent a number, call a weak result a win, or publish something nobody checked. The loop is there to catch that:

- **Every claim needs proof.** Each product has a table of claims. The skills use only the ones someone else could check, and `mw` refuses to pass a text whose review cites an unproven one.
- **The target is locked first.** After that, `mw` refuses a changed goal. The verdict is computed from the numbers, never typed.
- **Someone else reviews.** You need a second agent or person for this. `mw` refuses a reviewer with the writer's name, but it cannot tell whether they are really independent.
- **You approve and you publish.** You read the full text, name its weakest part, then see the proof and the review and type a code. `mw` will not record something as shipped without that approval. It cannot stop anyone publishing outside it.

It is made for one person or a small team with a product and few or no users yet. It needs no paid tool.

**Early version.** The script is tested, and Codex and Grok reviewed the skills. We have not finished a real marketing cycle with it yet, so we cannot say that it brings users.

## Install in Claude Code

```
/plugin marketplace add anmolgautam/skills
/plugin install marketing-wing@anmolgautam-skills
```

Start a new session. It worked if typing `/marketing-wing:` lists the skills. You need Python 3.9 or later; the script uses only its standard library. Tested on macOS. It should work on Linux, but we have not run it there yet. Windows is not supported.

**Other agents:** clone this repository, keep the `marketing-skills` folder whole, and ask your agent to read `marketing-skills/skills/marketing-loop/SKILL.md`. Only the Claude Code install has been tried.

## Start

Ask your agent:

> Use marketing-wing:product-brief to write the brief for my product in this folder.

It reads your code and public pages, lists what you can honestly say, and asks you at most three questions. Then:

> Use marketing-wing:marketing-loop. What should we do next?

`mw` stores product files locally, in `~/marketing-wing/products/` by default. Set `MW_HOME` to use another folder. Your agent reads those files, so its own privacy settings apply.

## The skills

| Job | Skills |
|---|---|
| Run the loop | `marketing-loop`, `product-brief`, `marketing-review`, `measurement` |
| Decide who it is for and what to say | `wedge-finder`, `customer-research`, `competitive-intel`, `messaging`, `pricing` |
| Make the text | `copywriting`, `content-strategy`, `emails`, `launch`, `social` |
| Use one channel well | `github-open-source`, `hacker-news`, `reddit`, `seo` |

## What it does not do

- It does not publish, send or spend anything.
- `mw` cannot tell who is typing. An agent that ignores its instructions could run the approval, so read what you approve and publish it yourself.
- It cannot know whether a result is true or a reviewer missed something. `mw --help` lists the limits.
- Platform rules change. We checked the main ones on the platforms' own pages in December 2026. A few pages could not be read, and the skills say which: check those yourself before posting, and check any rule again after 90 days.

## Inspiration and credits

This pack would not exist without three open ones. We kept their best judgement, rewrote it around one brief and one loop, checked the claims and dropped what we could not support.

- **[marketingskills](https://github.com/coreyhaines31/marketingskills)** by Corey Haines (MIT)
- **[Product Marketing Toolkit](https://github.com/Hyde-and-Larkin/product-marketing-toolkit)** by Hyde & Larkin (CC BY 4.0)
- **[devmarketing-skills](https://github.com/jonathimer/devmarketing-skills)** by Jonathan Reimer (MIT)

The copywriting skill also has ideas from Profound's [skills-marketing-library](https://github.com/retieedra-profound/skills-marketing-library) (MIT), by way of Corey Haines's pack.

[CREDITS.md](CREDITS.md) says which skill came from where. None of these authors endorses this pack. [docs/research.md](docs/research.md) lists the research behind the advice, and [docs/spec.md](docs/spec.md) the rules `mw` enforces.

## Tests

```
cd marketing-skills
python3 -m unittest discover -s tests
```

## Licence

[MIT](LICENSE) for our work. Parts adapted from the packs above keep their authors' notices, in [licenses/](licenses/). If you reuse a skill adapted from Hyde & Larkin, keep their credit and say what you changed, as CC BY 4.0 asks.
