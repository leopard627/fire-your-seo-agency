# GEO — Generative Engine Optimization (ChatGPT · Perplexity · Claude)

Publish sources that AI answers can cite and check whether assistants can find the facts
and the next link. Treat `llms.txt` as a supplementary guide. Test the public pages directly
since support varies by service.

## 1. llms.txt

`/llms.txt` at the site root — a site guide addressed to AI. Format is markdown:

[Alpsoft’s llms.txt](https://www.alpsoft.io/llms.txt) introduces the company and its product.
Here is a shorter example guide for the same homepage.

```markdown
# Alpsoft

> We help companies choose a first AI workflow, connect internal data and evaluate a pilot with their team.

## Key pages
- [Korean homepage](https://www.alpsoft.io/ko) — AI adoption process and an introduction to AlpRouter
- [English homepage](https://www.alpsoft.io/en) — company and service overview in English
```

- [ ] `/llms.txt` (the guide) + `/llms-full.txt` (full key data) if you can afford it
- [ ] Pack it with trust signals: data source, refresh cadence, what you originate
- [ ] Serving it from an app route is fine (it doesn't have to be a static file) —
      keep it always current

## 2. Decide your AI crawler policy

Separate policies by purpose. Browser tokens here are for log analysis.

| Purpose | Representative User-agents | What to check |
|---|---|---|
| **Training and collection** | GPTBot, ClaudeBot, Google-Extended, CCBot, Applebot-Extended, meta-externalagent | Publisher policy on training and product improvement |
| **Search indexing** | OAI-SearchBot, Claude-SearchBot, PerplexityBot, meta-webindexer | Pages intended for search and citation |
| **User-requested fetch** | ChatGPT-User, Perplexity-User, Claude-User, meta-externalfetcher | Response for the requested page |
| **Delegated browser** | Claude-Agent, Google-Agent | Reading and navigating public pages in a browser |

If `User-agent: *` already allows public paths, new assistants need no separate group.
Under the [robots.txt standard](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.2.1),
a specific group does not inherit wildcard exclusions. This **example** allows public
pages and excludes private paths. Enforce access control on the server.

```
User-agent: *
Allow: /
Disallow: /private/
```

Decide training policy separately. Meta uses `meta-externalagent` for training and product
indexing, `meta-webindexer` for AI search and `meta-externalfetcher` for user requests.
Check browser access such as `Claude-Agent` in the [personal assistant audit](agents.md).
Review the official documentation quarterly.

> Last verified: 2026-12-15 — [OpenAI](https://developers.openai.com/api/docs/bots) ·
> [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) ·
> [Claude-Agent](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf) ·
> [Meta](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers) ·
> [Google-Extended](https://developers.google.com/crawling/docs/google-extended) ·
> [Google-Agent](https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers) ·
> [Perplexity](https://docs.perplexity.ai/guides/bots) · [Apple](https://support.apple.com/en-us/119829) ·
> [Common Crawl](https://commoncrawl.org/ccbot)

- `Google-Extended` and `Applebot-Extended` are **robots.txt control tokens**. No request ever
  arrives under those names, so don't look for them in logs — Googlebot and Applebot do the
  crawling, and these tokens only decide whether that data may be used for training (for
  Google, also grounding in Gemini Apps and Vertex AI)
- Blocking `Google-Extended` leaves Google Search untouched — AI Overviews and AI Mode are
  part of Search and are governed by your Googlebot rules. To limit what AI features show,
  use `nosnippet`, `data-nosnippet` and `max-snippet`
- `ChatGPT-User`, `Perplexity-User`, `meta-externalfetcher` and `Google-Agent` fetch on a user's request, and their
  vendors say they **may not follow robots.txt**. Don't assume a Disallow stops them
  (`Claude-User` is documented as honoring robots.txt)
- ⚠️ **Your CDN/WAF decides first**: if a bot-blocking setting (Cloudflare and the like)
  rejects AI crawlers, robots.txt Allow lines mean nothing. Check your host's bot settings,
  and check your logs for 403/429 responses to the user agents above

- [ ] **Check your Bing index**: ChatGPT search relies on the Bing index on top of its own
      crawler. If you're not in Bing Webmaster Tools, start with section 0 of
      `references/aeo.md` (or `references/en/aeo.md`)

## 3. Becoming the primary source — the heart of GEO

Generative engines trace "where did this number originate." A page summarizing someone
else's data loses the citation to the original.

- [ ] Define which numbers only you compute or collect (in-house metrics, aggregations,
      observations)
- [ ] Name that number and always serve it from the same page (stable URL = citation address)
- [ ] Paragraph-level citability: when each paragraph carries
      [subject + number + as-of date + methodology], it gets cited as a unit — measured:
      both Naver AI Briefing and Perplexity clip at exactly this granularity

## 4. Verification

- Ask real questions in Perplexity and ChatGPT (search mode) and check whether your domain
  appears in the source list
- If missing, check crawler access, initial HTML and competing original sources in order.
