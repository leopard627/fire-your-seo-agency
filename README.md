# 🔥 fire-your-seo-agency

[한국어](./README.ko.md) · **English**

[![GitHub stars](https://img.shields.io/github/stars/leopard627/fire-your-seo-agency?style=flat&logo=github)](https://github.com/leopard627/fire-your-seo-agency/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/leopard627/fire-your-seo-agency?style=flat&logo=github)](https://github.com/leopard627/fire-your-seo-agency/fork)
[![Latest release](https://img.shields.io/github/v/release/leopard627/fire-your-seo-agency?style=flat&label=release)](https://github.com/leopard627/fire-your-seo-agency/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat)](./LICENSE)

![fire-your-seo-agency](./assets/social-preview.png)

> **Paying $400–$2,500/month for an SEO or "AI visibility" agency? Fire them. Your AI agent can do the work.**

A wave of services now charges monthly retainers for "AI-era search optimization",
"guaranteed ChatGPT citations", and "LLM visibility". Most of what they actually do is
**public standards and repeatable checklists**. When a human does it, it's a retainer.
When your agent does it, it's a skill.

This skill runs in Codex and [Claude Code](https://claude.com/claude-code). Install it and
your agent audits your site, fixes what's broken, and measures the results.

## v1.5.0 · Can a personal AI assistant find your booking link?

“Find the dinner price and a link to book.” Check the information needed for requests like
this in Meta Muse, Claude Duet, ChatGPT Dots, Pickle, Keyring, Instinct and other assistants.
The skill finds missing facts and links, fixes the public page and repeats the check.

On December 15, 2026, we found a consultation link in the initial HTML of the
[Alpsoft homepage](https://www.alpsoft.io/ko) and six labeled fields and a submit button
on the [contact page](https://www.alpsoft.io/ko/contact). Run from this repository's root.

```bash
set -o pipefail
curl -fsSL --compressed --max-time 20 https://www.alpsoft.io/ko |
  python3 tools/agent_readability.py --text '기업의 AI 전환을 돕습니다.' --link '/ko/contact'
curl -fsSL --compressed --max-time 20 https://www.alpsoft.io/ko/contact |
  python3 tools/agent_readability.py --field '문의 유형' --field '이메일 *' --button '상담 요청 보내기'
```

These results cover the HTML check. Follow the [personal assistant guide](./references/en/agents.md)
to measure browser navigation and actual answers from each assistant separately.

## Example audit · Alpsoft homepage

On December 4, 2026, we checked the [Korean homepage for Alpsoft](https://www.alpsoft.io/ko) without running JavaScript.

| Lane | What the public page shows |
|---|---|
| SEO | The Korean page returns HTTP 200. Its canonical URL matches the Korean homepage entry in the [sitemap](https://www.alpsoft.io/sitemap.xml). |
| AEO | The first heading says “기업의 AI 전환을 돕습니다.” (“We help businesses adopt AI.”). The next paragraph explains how the team picks a workflow and connects internal data. |
| GEO | The [robots.txt](https://www.alpsoft.io/robots.txt) explicitly allows GPTBot and PerplexityBot. The [llms.txt](https://www.alpsoft.io/llms.txt) introduces the company and AlpRouter. |
| LLMO | The Organization markup pairs the English name `Alpsoft` with the Korean name `알프소프트`. Testing whether a model recognizes both names requires a separate query. |
| NEO | The HTML includes a Naver site-verification tag. Indexing status requires a Search Advisor check, and AI Briefing citations require checking actual search results. |
| Content | The HTML links to the [Korean newsletter RSS feed](https://www.alpsoft.io/ko/newsletter/feed.xml), which returns HTTP 200. |

## The five lanes

"Search optimization" means different things to different engines. This skill treats them
as five distinct lanes:

| Lane | Target | The question it answers |
|---|---|---|
| **SEO** | Google & Bing crawlers | Can crawlers read and index my content at all? |
| **AEO** (Answer Engine) | Google AI Overviews, Bing Copilot | Does the AI answer box above the results cite me? |
| **GEO** (Generative Engine) | ChatGPT, Perplexity, Claude | When generative AI browses, am I the primary source? |
| **LLMO** (LLM Optimization) | The model's own knowledge | Does the model know my brand — and know it correctly? |
| **NEO** (Naver Engine) | Naver search & AI Briefing | Half of the Korean market — does Naver cite me? |

**NEO is what makes this skill different.** Global AEO guides ignore Naver entirely,
but if you serve the Korean market, half your traffic lives there.

**Plus a content engine.** Most of a retainer pays for "N posts a month". This skill
replaces that with a pipeline: a question backlog pulled from your own search data, a
frontmatter content model that generates the JSON-LD, a publish gate every post must pass,
and a refresh/merge policy so posts don't rot. Output is measured as "posts that get seen
and cited", not "posts published".

## Install

### Codex

Register the repository marketplace and install the plugin from your terminal.

```bash
codex plugin marketplace add leopard627/fire-your-seo-agency
codex plugin add fire-your-seo-agency@fire-your-seo-agency
```

To install from a local checkout, run `codex plugin marketplace add .` from the repository root for the first command. After installation, invoke the skill in a Codex conversation.

```text
$fire-your-seo-agency:fire-your-seo-agency audit https://www.alpsoft.io/ko
```

For a standalone skill install, choose one of these two locations.

```bash
git clone https://github.com/leopard627/fire-your-seo-agency.git .agents/skills/fire-your-seo-agency   # project
git clone https://github.com/leopard627/fire-your-seo-agency.git ~/.agents/skills/fire-your-seo-agency # personal
```

### Claude Code

As a plugin (recommended — one command, easy updates):

```
/plugin marketplace add leopard627/fire-your-seo-agency
/plugin install fire-your-seo-agency@fire-your-seo-agency
```

Or via git clone:

```bash
# As a project skill (this project only)
git clone https://github.com/leopard627/fire-your-seo-agency.git .claude/skills/fire-your-seo-agency

# Or as a personal skill (every project)
git clone https://github.com/leopard627/fire-your-seo-agency.git ~/.claude/skills/fire-your-seo-agency
```

After installing the plugin, run the example audit in Claude Code. Replace the URL to audit your own site.

```
/fire-your-seo-agency:fire-your-seo-agency audit https://www.alpsoft.io/ko
```

For a skill installed via git clone, use the command name `/fire-your-seo-agency`.

## What it does

1. **Audit** — reads your site the way a crawler does (no JavaScript) and scores all five lanes
2. **Technical base** — fixes SSR exposure, sitemaps, meta, structured data
3. **Intent landing pages** — designs pages on the "one question = one page" principle
4. **Machine readability** — llms.txt, JSON-LD, citation-ready paragraph structure
5. **Naver** — from Search Advisor registration to AI Briefing citation requirements
6. **Content engine** — sub-blog setup, question backlog, publish gate, refresh & merge policy
7. **Measurement loop** — schedules a re-measurement and proves the change with numbers

## What it refuses to do

- ❌ Buying backlinks, engagement pods, content spam — **we don't fight the search engine**
- ❌ "Guaranteed rankings" promises — no claims without measurement
- ❌ Keyword stuffing, hidden text, cloaking — nothing that gets your domain killed

The whole philosophy fits in one line: **AI doesn't cite good writing. AI cites accurate data.**
Become the primary source for a number, and the citations follow.

## Structure

```
SKILL.md              ← agent operating procedure (audit → implement → measure)
references/
  seo.md              ← technical SEO checklist + real-world traps
  aeo.md              ← answer engine optimization (Bing WMT · AI Overviews · Copilot · E-E-A-T)
  geo.md              ← generative engine optimization (AI crawler policy · llms.txt · primary source)
  agents.md           ← personal assistant checks for facts, links and form fields
  llmo.md             ← model-knowledge optimization (brand entity)
  neo-naver.md        ← Naver (Search Advisor · AI Briefing · blog two-track)
  content.md          ← content ops (sub-blog · content model · backlog · publish gate · refresh)
  measure.md          ← the measurement loop (fixing it is not the finish line)
  en/                 ← English mirrors of all reference docs (for human readers)
.codex-plugin/        ← Codex plugin manifest
.agents/plugins/      ← Codex marketplace catalog
.claude-plugin/       ← plugin & marketplace manifests (/plugin install support)
tools/                ← assistant HTML checks (agent_readability.py) + repository checks (validate.py) + outbound domain allowlist
tests/                ← unit tests for the checks
.github/workflows/    ← CI: checks and tests on every push/PR, monthly crawler-table freshness
```

> The Korean documents under `references/` are canonical (the agent reads those);
> `references/en/` mirrors them in English for human readers.

## Repository checks

`.github/workflows/validate.yml` runs these on every push and pull request (standard
library only):

```bash
python3 tools/validate.py                   # repository checks
python3 -m unittest discover -s tests -t .  # tests for the checker
python3 tools/validate.py --max-age 100     # is the crawler table older than 100 days? (monthly)
```

- **Domains** — every outbound URL or domain in the docs must be on
  `tools/allowed-domains.txt`; a new domain only gets in through a diff to that file
- **Crawlers** — the AI crawler table in `geo.md` and the log command in `measure.md`
  cover the same user agents, in both languages
- **Release** — `SKILL.md`, `plugin.json`, `marketplace.json` and `CHANGELOG.md` agree on
  name and version
- **Mirror** — each English mirror keeps the Korean original's structure (headings,
  section numbers, tables, checkboxes) and cites the same outbound hosts
- **Links and skill** — relative links, anchors and path mentions resolve; `SKILL.md`
  frontmatter limits

Contribution rules are in [CONTRIBUTING.md](./CONTRIBUTING.md).

## Star History

<a href="https://www.star-history.com/#leopard627/fire-your-seo-agency&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=leopard627/fire-your-seo-agency&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=leopard627/fire-your-seo-agency&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=leopard627/fire-your-seo-agency&type=Date" />
  </picture>
</a>

## License

MIT — use it freely, and keep the retainer money.
