# 🔥 fire-your-seo-agency

**한국어** · [English](./README.md)

[![GitHub stars](https://img.shields.io/github/stars/leopard627/fire-your-seo-agency?style=flat&logo=github)](https://github.com/leopard627/fire-your-seo-agency/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/leopard627/fire-your-seo-agency?style=flat&logo=github)](https://github.com/leopard627/fire-your-seo-agency/fork)
[![Latest release](https://img.shields.io/github/v/release/leopard627/fire-your-seo-agency?style=flat&label=release)](https://github.com/leopard627/fire-your-seo-agency/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat)](./LICENSE)

![fire-your-seo-agency](./assets/social-preview.png)

> **월 50~350만 원짜리 SEO·AEO 대행, 해고하세요. 당신의 AI 에이전트가 직접 합니다.**

"AI 시대 검색 최적화", "챗GPT 인용 보장", "네이버 상위 노출" — 이런 문구로 월 구독료를 받는
대행 서비스가 쏟아지고 있습니다. 그런데 그들이 하는 일의 대부분은 **공개된 표준 문서와
반복 가능한 체크리스트**입니다. 사람이 하면 용역이지만, AI 에이전트가 하면 스킬입니다.

이 스킬은 Codex와 [Claude Code](https://claude.com/claude-code)에서 사용할 수 있습니다. 설치하면 당신의 에이전트가
사이트를 진단하고, 고칠 것을 직접 고치고, 결과를 측정합니다.

## v1.5.0 · AI 개인비서도 예약 링크를 찾을 수 있을까요?

“저녁 코스 가격이랑 예약 링크를 찾아주세요.” 뮤즈(Muse), 클로드 듀엣(Claude Duet),
닷(ChatGPT Dots), 피클(Pickle), 키링(Keyring), 인스팅트(Instinct) 등 개인비서가
이런 요청을 받았을 때 필요한 정보를 점검합니다. 스킬이 빠진 정보를 찾아 공개 페이지를
수정하고, 같은 조건으로 다시 검사합니다.

2026년 12월 15일, [알프소프트 홈페이지](https://www.alpsoft.io/ko)의 첫 HTML에서 상담 링크를,
[상담 페이지](https://www.alpsoft.io/ko/contact)에서 입력란 6개의 이름과 전송 버튼을 확인했습니다.
아래 명령으로 저장소 루트에서 재현할 수 있습니다.

```bash
set -o pipefail
curl -fsSL --compressed --max-time 20 https://www.alpsoft.io/ko |
  python3 tools/agent_readability.py --text '기업의 AI 전환을 돕습니다.' --link '/ko/contact'
curl -fsSL --compressed --max-time 20 https://www.alpsoft.io/ko/contact |
  python3 tools/agent_readability.py --field '문의 유형' --field '이메일 *' --button '상담 요청 보내기'
```

위 결과는 HTML 검사입니다. 브라우저 이동과 실제 비서별 답변은
[개인비서 진단 가이드](./references/agents.md)에 따라 별도로 측정합니다.

## 진단 예시 · 알프소프트 홈페이지

2026년 12월 4일, 자바스크립트를 실행하지 않고 [알프소프트 한국어 홈페이지](https://www.alpsoft.io/ko)를 조회했습니다.

| 레인 | 홈페이지에서 확인한 내용 |
|---|---|
| SEO | 한국어 페이지가 HTTP 200으로 응답합니다. HTML의 canonical과 [사이트맵](https://www.alpsoft.io/sitemap.xml)에 같은 한국어 URL이 있습니다. |
| AEO | 첫 제목은 “기업의 AI 전환을 돕습니다.”입니다. 바로 다음 문단에서 첫 적용 업무를 고르고 사내 데이터를 연결하는 과정을 설명합니다. |
| GEO | [robots.txt](https://www.alpsoft.io/robots.txt)는 GPTBot과 PerplexityBot을 명시적으로 허용합니다. [llms.txt](https://www.alpsoft.io/llms.txt)에는 회사와 AlpRouter 소개가 있습니다. |
| LLMO | Organization 구조화 데이터에 영문명 `Alpsoft`와 한국어 이름 `알프소프트`가 함께 들어 있습니다. 모델이 두 이름을 같은 회사로 인식하는지는 별도 질의로 확인해야 합니다. |
| NEO | HTML에 네이버 소유 확인 메타 태그가 있습니다. 색인 상태는 서치어드바이저에서, AI 브리핑 인용은 실제 검색 결과에서 확인해야 합니다. |
| 콘텐츠 | HTML이 [한국어 뉴스레터 RSS](https://www.alpsoft.io/ko/newsletter/feed.xml)를 안내하고, 피드가 HTTP 200으로 응답합니다. |

## 다섯 레인

같은 "검색 최적화"라도 상대하는 엔진이 다릅니다. 이 스킬은 다섯 레인을 구분해서 각각 최적화합니다.

| 레인 | 상대 | 핵심 질문 |
|---|---|---|
| **SEO** | 구글·빙 크롤러 | 크롤러가 내 콘텐츠를 읽고 색인할 수 있는가? |
| **AEO** (Answer Engine) | 구글 AI Overviews, 빙 Copilot | 검색 결과 위 AI 답변이 나를 인용하는가? |
| **GEO** (Generative Engine) | ChatGPT, Perplexity, Claude | 생성 AI가 브라우징할 때 나를 1차 소스로 쓰는가? |
| **LLMO** (LLM Optimization) | 모델 자체의 지식 | 모델이 내 브랜드를 알고, 정확히 아는가? |
| **NEO** (Naver Engine) | 네이버 검색·AI 브리핑 | 한국 시장의 절반, 네이버가 나를 인용하는가? |

**NEO는 이 스킬의 차별점입니다.** 글로벌 AEO 가이드는 네이버를 다루지 않지만,
한국 서비스라면 트래픽의 절반이 네이버에서 옵니다.

**거기에 콘텐츠 엔진.** 대행비의 대부분은 "월 N건 포스팅"에 나갑니다. 이 스킬은 그 일을
파이프라인으로 대체합니다: 내 검색 데이터에서 뽑은 질문 백로그, JSON-LD까지 생성하는
frontmatter 콘텐츠 모델, 모든 글이 통과해야 하는 발행 게이트, 글이 썩지 않게 하는
갱신·병합 정책. 성과는 "발행 건수"가 아니라 "노출·인용된 글의 비율"로 잽니다.

## 설치

### Codex

터미널에서 이 저장소의 마켓플레이스를 등록하고 플러그인을 설치합니다.

```bash
codex plugin marketplace add leopard627/fire-your-seo-agency
codex plugin add fire-your-seo-agency@fire-your-seo-agency
```

로컬 체크아웃에서 설치하려면 첫 번째 명령을 저장소 루트에서 `codex plugin marketplace add .`로 실행하세요. 설치 후 Codex 대화에서 스킬을 호출할 수 있습니다.

```text
$fire-your-seo-agency:fire-your-seo-agency https://www.alpsoft.io/ko 진단해줘
```

독립 스킬로 설치할 경우, 아래 두 경로 중 하나를 선택하세요.

```bash
git clone https://github.com/leopard627/fire-your-seo-agency.git .agents/skills/fire-your-seo-agency   # 프로젝트
git clone https://github.com/leopard627/fire-your-seo-agency.git ~/.agents/skills/fire-your-seo-agency # 개인
```

### Claude Code

플러그인으로 (권장 — 한 줄 설치, 업데이트 쉬움):

```
/plugin marketplace add leopard627/fire-your-seo-agency
/plugin install fire-your-seo-agency@fire-your-seo-agency
```

또는 git clone으로:

```bash
# 프로젝트 스킬로 (해당 프로젝트에서만)
git clone https://github.com/leopard627/fire-your-seo-agency.git .claude/skills/fire-your-seo-agency

# 또는 개인 스킬로 (모든 프로젝트에서)
git clone https://github.com/leopard627/fire-your-seo-agency.git ~/.claude/skills/fire-your-seo-agency
```

플러그인 설치 후 Claude Code에서 위 예시를 다시 진단할 수 있습니다. 다른 사이트를 진단하려면 주소를 바꾸세요.

```
/fire-your-seo-agency:fire-your-seo-agency https://www.alpsoft.io/ko 진단해줘
```

git clone으로 스킬을 설치했다면 명령 이름은 `/fire-your-seo-agency`입니다.

## 무엇을 하나

1. **진단** — 사이트를 크롤러의 눈으로 읽고(자바스크립트 없이), 다섯 레인 각각의 현재 상태를 측정합니다
2. **기술 기반** — SSR 노출, 사이트맵, 메타, 구조화 데이터를 고칩니다
3. **의도 랜딩** — "질문 하나 = 페이지 하나" 원칙으로 검색 의도별 페이지를 설계합니다
4. **기계 가독** — llms.txt, JSON-LD, 인용 가능한 문단 구조를 만듭니다
5. **네이버** — 서치어드바이저 등록부터 AI 브리핑 인용 요건까지
6. **콘텐츠 엔진** — 서브 블로그 세팅, 질문 백로그, 발행 게이트, 갱신·병합 정책
7. **측정 루프** — 고치고 끝이 아니라, 재측정 일정을 잡고 숫자로 확인합니다

## 하지 않는 것

- ❌ 백링크 구매, 품앗이 자동화, 콘텐츠 스팸 — **검색엔진과 싸우지 않습니다**
- ❌ "상위 노출 보장" 같은 약속 — 측정 없이는 주장하지 않습니다
- ❌ 키워드 스터핑, 숨긴 텍스트, 클로킹 — 걸리면 계정이 죽는 일은 하지 않습니다

이 스킬의 철학은 하나입니다: **AI가 인용하는 것은 잘 쓴 글이 아니라 정확한 데이터입니다.**
당신이 어떤 숫자의 1차 소스가 되면, 인용은 따라옵니다.

## 구조

```
SKILL.md              ← 에이전트 운영 절차 (진단 → 구현 → 측정)
references/
  seo.md              ← 기술 SEO 체크리스트 + 실전 함정
  aeo.md              ← 답변엔진 최적화 (Bing 등록·AI Overviews·Copilot·E-E-A-T)
  geo.md              ← 생성엔진 최적화 (AI 크롤러 정책·llms.txt·1차 소스)
  agents.md           ← AI 개인비서가 공개 정보·링크·입력란을 찾는지 진단
  llmo.md             ← 모델 인지 최적화 (브랜드 엔티티)
  neo-naver.md        ← 네이버 (서치어드바이저·AI 브리핑·블로그 투트랙)
  content.md          ← 콘텐츠 운영 (서브 블로그·콘텐츠 모델·백로그·발행 게이트·갱신)
  measure.md          ← 측정 루프 (고치고 끝이 아니다)
  en/                 ← 전체 레퍼런스 영문 미러 (사람 독자용)
.codex-plugin/        ← Codex 플러그인 매니페스트
.agents/plugins/      ← Codex 마켓플레이스 목록
.claude-plugin/       ← 플러그인·마켓플레이스 매니페스트 (/plugin 설치 지원)
tools/                ← 개인비서 HTML 검사(agent_readability.py) + 저장소 검사(validate.py) + 외부 도메인 허용 목록
tests/                ← 검사별 단위 테스트
.github/workflows/    ← 푸시·PR마다 검사·테스트, 매월 크롤러 표 신선도 점검
```

> `references/`의 한국어 문서가 정본이고(에이전트가 읽는 것), `references/en/`은
> 사람 독자를 위한 영문 미러입니다.

## 저장소 검사

`.github/workflows/validate.yml`이 푸시·PR마다 돌리는 검사입니다 (표준 라이브러리만 사용):

```bash
python3 tools/validate.py                   # 저장소 검사
python3 -m unittest discover -s tests -t .  # 검사기 테스트
python3 tools/validate.py --max-age 100     # 크롤러 표 확인일이 100일 넘었는가 (매월 자동)
```

- **도메인** — 문서에 나오는 모든 외부 URL·도메인은 `tools/allowed-domains.txt`에 있어야
  합니다. 새 도메인은 그 파일을 고치는 diff로만 들어옵니다
- **크롤러** — `geo.md`의 AI 크롤러 표와 `measure.md`의 로그 집계 명령이 같은 User-agent를
  다루는지 (한/영 모두)
- **릴리스** — `SKILL.md`·`plugin.json`·`marketplace.json`·`CHANGELOG.md`의 이름·버전 일치
- **미러** — 영문 미러가 한국어 정본과 구조(제목·절 번호·표·체크박스)와 외부 출처가 같은지
- **링크·스킬** — 상대 링크·앵커·경로 언급이 실재하는지, `SKILL.md` frontmatter 한도

기여 기준은 [CONTRIBUTING.md](./CONTRIBUTING.md)에 있습니다.

## Star History

<a href="https://www.star-history.com/#leopard627/fire-your-seo-agency&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=leopard627/fire-your-seo-agency&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=leopard627/fire-your-seo-agency&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=leopard627/fire-your-seo-agency&type=Date" />
  </picture>
</a>

## 라이선스

MIT — 마음껏 쓰고, 대행비는 아끼세요.
