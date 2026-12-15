# GEO — 생성엔진 최적화 (ChatGPT · Perplexity · Claude)

생성 AI가 답변에 인용할 원출처를 제공하고, 개인비서가 필요한 사실과 다음 링크를 찾는지 확인한다.
`llms.txt`는 보조 안내서다. 각 서비스가 읽는다고 가정하지 말고 공개 페이지 자체를 검사한다.

## 1. llms.txt

사이트 루트에 `/llms.txt` — AI에게 주는 사이트 안내서다. 형식은 마크다운:

[알프소프트의 llms.txt](https://www.alpsoft.io/llms.txt)를 열면 회사 소개와 제품 안내를 볼 수 있다.
같은 홈페이지를 대상으로 짧은 안내서를 작성하면 다음과 같다.

```markdown
# 알프소프트

> 기업의 첫 AI 적용 업무를 선정하고 사내 데이터를 연결해 현업과 함께 검증합니다.

## 핵심 페이지
- [한국어 홈페이지](https://www.alpsoft.io/ko) — AI 도입 절차와 AlpRouter 소개
- [영문 홈페이지](https://www.alpsoft.io/en) — 영어로 읽는 회사와 서비스 소개
```

- [ ] `/llms.txt` (안내서) + 여력이 되면 `/llms-full.txt` (핵심 데이터 전문)
- [ ] 신뢰 신호를 담아라: 데이터 출처, 갱신 주기, 무엇의 원출처인지
- [ ] 앱 라우트로 서빙해도 된다(정적 파일일 필요 없음) — 항상 최신이 되게

## 2. AI 크롤러 정책 결정

공개 페이지를 읽는 목적에 따라 정책을 나눈다. 브라우저 식별자는 로그 확인용이다.

| 용도 | 대표 User-agent | 확인할 내용 |
|---|---|---|
| **학습·데이터 수집** | GPTBot, ClaudeBot, Google-Extended, CCBot, Applebot-Extended, meta-externalagent | 학습·제품 개선에 대한 운영자 정책 |
| **검색 색인** | OAI-SearchBot, Claude-SearchBot, PerplexityBot, meta-webindexer | 검색 결과와 인용에 쓰일 페이지 |
| **사용자 요청으로 열람** | ChatGPT-User, Perplexity-User, Claude-User, meta-externalfetcher | 요청한 페이지의 응답 |
| **사용자 위임 브라우저** | Claude-Agent, Google-Agent | 실제 브라우저에서 공개 페이지를 읽고 이동할 수 있는지 |

기존 `User-agent: *`가 공개 경로를 허용한다면 새 비서마다 규칙을 추가할 필요가 없다.
[robots.txt 표준](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.2.1)에 따라 전용 그룹이
있으면 공통 그룹의 제외 경로가 자동으로 상속되지 않는다. 아래는 공개 페이지를 허용하고
비공개 경로를 제외하는 **예시**다. 실제 접근 권한은 서버에서 검사한다.

```
User-agent: *
Allow: /
Disallow: /private/
```

학습 정책은 별도로 결정한다. Meta의 `meta-externalagent`는 학습과 제품 개선용 색인에,
`meta-webindexer`는 AI 검색에, `meta-externalfetcher`는 사용자 요청에 쓰인다.
`Claude-Agent` 등 브라우저 접근은 [개인비서 진단](agents.md)에서 따로 확인한다.
분기마다 공식 문서를 다시 확인한다.

> 확인일: 2026-12-15 — [OpenAI](https://developers.openai.com/api/docs/bots) ·
> [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) ·
> [Claude-Agent](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf) ·
> [Meta](https://developers.facebook.com/documentation/sharing/webmasters/web-crawlers) ·
> [Google-Extended](https://developers.google.com/crawling/docs/google-extended) ·
> [Google-Agent](https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers) ·
> [Perplexity](https://docs.perplexity.ai/guides/bots) · [Apple](https://support.apple.com/en-us/119829) ·
> [Common Crawl](https://commoncrawl.org/ccbot)

- `Google-Extended`·`Applebot-Extended`는 **robots.txt 제어 토큰**이다. 이 이름으로 오는 요청은
  없으니 로그에서 찾지 마라 — 수집은 Googlebot·Applebot이 하고, 이 토큰은 그 데이터를 학습
  (구글은 Gemini 앱·Vertex AI 그라운딩 포함)에 쓸지만 정한다
- `Google-Extended`를 막아도 구글 검색 노출은 그대로다 — AI Overviews·AI 모드는 검색의 일부라
  Googlebot 규칙이 통제한다. AI 기능에 보이는 범위를 줄이려면 `nosnippet`·`data-nosnippet`·
  `max-snippet`을 쓴다
- `ChatGPT-User`·`Perplexity-User`·`meta-externalfetcher`·`Google-Agent`는 사용자 요청으로 오기 때문에 **robots.txt를
  따르지 않을 수 있다**고 각사가 밝힌다. Disallow로 막힌다고 가정하지 마라
  (`Claude-User`는 robots.txt를 따른다고 명시)
- ⚠️ **CDN·WAF가 먼저 막는다**: Cloudflare 등의 봇 차단 설정이 AI 크롤러를 거부하면 robots.txt의
  Allow는 의미가 없다. 호스팅 대시보드의 봇 설정을 보고, 로그에서 위 User-agent의 응답 코드가
  403·429인지 확인하라

- [ ] **Bing 색인 확인**: ChatGPT 검색은 자체 크롤러에 더해 Bing 색인에 의존한다.
      Bing Webmaster Tools 등록이 안 돼 있으면 `references/aeo.md`의 0번부터 하라

## 3. 1차 소스 되기 — GEO의 본체

생성엔진은 "어디서 이 숫자가 시작됐나"를 추적한다. 남의 데이터를 요약한 페이지는
원출처에게 인용을 뺏긴다.

- [ ] 우리만 계산·수집하는 숫자가 무엇인지 정의하라 (자체 산출 지표·집계·관측)
- [ ] 그 숫자에 이름을 붙이고 항상 같은 페이지에서 서빙하라 (안정 URL = 인용 주소)
- [ ] 문단 단위 인용 가능성: 각 문단이 [주어 + 수치 + 기준일 + 산출 방식]을 갖추면
      그 문단째로 인용된다 — 실측으로 네이버 AI 브리핑·Perplexity 모두 이 단위로 잘라 간다

## 4. 검증

- Perplexity·ChatGPT(검색 모드)에 실제 질문을 던져 출처 목록에 도메인이 뜨는지 확인
- 인용이 없으면 크롤러 접근, 해당 페이지의 첫 HTML, 경쟁 원출처 순서로 점검
