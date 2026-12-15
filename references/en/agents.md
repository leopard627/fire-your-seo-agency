# Can a personal AI assistant read a public page and find the next step?

Write down one task a visitor might delegate. For example, “Find the per-person dinner price
and the link to check available times. Stop before booking.” Verify the current price and URL
against the business records first. Repeat the same task before and after the change.

## 1. Find facts and links in the first response

Run these commands from the skill repository root. When auditing another project, use the
absolute path to this skill's `tools/agent_readability.py`. Replace the example URLs and
expected values with the ones for your site.

```bash
set -o pipefail
curl -fsSL --compressed --max-time 20 https://www.alpsoft.io/ko |
  python3 tools/agent_readability.py --text '기업의 AI 전환을 돕습니다.' --link '/ko/contact'
curl -fsSL --compressed --max-time 20 https://www.alpsoft.io/ko/contact |
  python3 tools/agent_readability.py --field '문의 유형' --field '이메일 *' --button '상담 요청 보내기'
```

- `--text` looks for a substring in whitespace-normalized body text. Include the item and unit
  to avoid matching another item's price. Scripts, JSON-LD, image alt text and content marked
  hidden cannot supply the fact on their own.
- `--link` matches the exact href of a named `<a>`. It accepts relative paths, absolute URLs,
  `tel:` and `mailto:`. For local fragments such as `#consultation`, it also checks the target ID.
  Check the destination separately. The script never follows links.
- `--field` and `--button` match exact names after whitespace normalization. Repeat any flag
  as needed. Empty body text or any unmet expectation returns exit code 1. Omit the flags for counts only.
- Supply UTF-8 HTML. The check cannot compute external CSS, run JavaScript or reproduce the full
  browser accessibility tree. A login or challenge page can return HTTP 200, so specify text
  that belongs to the task.

## 2. Fix the public template

- [ ] Render the public facts needed for the task in the initial HTML. Include prices with currency
      and units, hours with time zone, address and phone where relevant. Start with facts trapped in
      images or apps. Timestamp volatile values, link to current details and use one source for
      visible text and JSON-LD.
- [ ] Use [descriptive links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
      from lists to details and from details to booking or contact. Show public terms and next steps
      before login. Use `a href` for navigation and `button` for actions.
- [ ] [Label form controls](https://www.w3.org/WAI/tutorials/forms/labels/). Explain requirements,
      errors and sold-out states in text. Keep the selected branch and total visible after changes
      to the date or party size.

This example uses a fictional restaurant. Bind the real template to business data. Opening the
availability URL must have no side effects such as confirming a booking.

```html
<main>
  <h1>Gangnam dinner menu</h1>
  <p>KRW 29,000 per person · Daily 17:00–22:00 KST</p>
  <a href="/gangnam/booking">Check available times in Gangnam</a>
</main>
```

## 3. Check access by service

| Target | How to check |
|---|---|
| [Meta Muse](https://www.meta.com/help/superintelligence/2124746764949121/) | Open the public URL in the assistant's browser. A Meta search crawler visit alone cannot establish a Muse visit. |
| [Claude Duet](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf) | Verify the hosted browser's `Claude-Agent` against Anthropic's published IP list. The robots.txt preferences for `Claude-User` are independent. |
| [ChatGPT Dots](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) | If the cloud browser is blocked, follow [OpenAI's access guide](https://developers.openai.com/commerce/agent-access) to check Web Bot Auth signature verification at the CDN. |
| Pickle, Keyring, Instinct and others | Use the same URL and task. Until a vendor documents an identifier, avoid guessing a product token for robots.txt or firewall rules. |

See [GEO](geo.md) for search, training and user-request policies. Investigate unexpected
403/429 responses and repeated challenges on public routes. Never grant access based on
User-Agent alone. Keep authentication, authorization, rate limits and private routes protected.

## 4. Recheck in a browser and with actual assistants

1. Open the URL in a fresh browser session. Use the keyboard and accessibility tree to check
   link destinations and control names. Reload and verify the selected product or branch.
   Stop before payment, booking, submitting an inquiry or making a call.
2. Give each available assistant the public URL and the same task. Check the facts and link it
   returns against the source. Measure **discovery** without a supplied URL separately.
3. Record static HTML, browser and per-service results separately in the [measurement loop](measure.md).
   Mark unavailable services as untested.
