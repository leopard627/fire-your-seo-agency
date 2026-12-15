# AI 개인비서가 공개 페이지를 읽고 다음 단계까지 찾을 수 있는가

사용자가 비서에게 맡길 일을 한 문장으로 쓴다. 예를 들어 “저녁 코스 1인 가격과 예약 가능
시간을 확인할 링크를 찾아줘. 예약은 하지 마.” 답을 대조할 최신 가격과 URL은 운영 데이터에서
먼저 확인한다. 사이트마다 대표 과제 하나를 정하고, 같은 과제로 수정 전후를 비교한다.

## 1. 첫 응답에서 사실과 링크 찾기

스킬 저장소 루트에서 실행한다. 다른 프로젝트를 진단할 때는 `tools/agent_readability.py`를
이 스킬의 절대 경로로 지정한다. 예시의 URL과 기댓값을 대상 사이트에 맞게 바꾼다.

```bash
set -o pipefail
curl -fsSL --compressed --max-time 20 https://www.alpsoft.io/ko |
  python3 tools/agent_readability.py --text '기업의 AI 전환을 돕습니다.' --link '/ko/contact'
curl -fsSL --compressed --max-time 20 https://www.alpsoft.io/ko/contact |
  python3 tools/agent_readability.py --field '문의 유형' --field '이메일 *' --button '상담 요청 보내기'
```

- `--text`는 공백을 정리한 본문에 문구가 들어 있는지 본다. 숫자 앞에 항목명·단위를 붙여
  다른 상품의 가격이 우연히 일치하는 일을 줄인다. 스크립트·JSON-LD·이미지 alt·숨김 속성만으로는 통과하지 않는다.
- `--link`는 이름이 있는 `<a>`의 실제 href와 정확히 비교한다. 상대 경로, 절대 URL,
  `tel:`과 `mailto:`를 지원한다. `#consultation`처럼 페이지 안에서 이동할 때는 대상 ID도 검사한다.
  링크를 따라가지는 않으니 목적지도 별도로 확인한다.
- `--field`와 `--button`은 공백을 정리한 이름과 정확히 비교한다. 각 옵션을 반복할 수 있다.
  본문이 비었거나 기댓값 하나라도 빠지면 종료 코드 1이다. 옵션을 생략하면 개수만 요약한다.
- 입력은 UTF-8 HTML이다. 이 검사는 외부 CSS, 자바스크립트 실행 결과, 브라우저의 전체 접근성 트리를
  계산하지 않는다. HTTP 200이어도 로그인·보안 확인 화면일 수 있으니 실제 과제의 문구를 지정한다.

## 2. 공개 템플릿 고치기

- [ ] 가격·통화·과금 단위, 영업시간·시간대, 주소·전화 등 과제에 필요한 공개 사실을 첫 HTML에
      텍스트로 렌더한다. 이미지나 앱을 열어야만 보이는 정보부터 고친다. 변동값은 기준 시각과
      현재 상태를 확인할 상세 링크를 표시하고 화면과 JSON-LD에 같은 원본을 쓴다.
- [ ] 목록에서 상세, 상세에서 예약·문의로 가는 경로에 [설명적인 링크](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)를 쓴다.
      로그인 전에도 공개 조건과 다음 단계가 보이게 한다. 이동에는 `a href`, 동작에는 `button`을 쓴다.
- [ ] 입력란에 [이름을 연결](https://www.w3.org/WAI/tutorials/forms/labels/)하고 필수 조건·오류·마감 상태를
      텍스트로 쓴다. 날짜와 인원을 바꿔도 선택한 지점과 총액을 확인할 수 있게 한다.

가상의 식당 예시다. 실제 템플릿에는 운영 데이터를 넣고, 조회용 주소는 열기만 해도 예약이
확정되는 부작용이 없어야 한다.

```html
<main>
  <h1>강남점 저녁 코스</h1>
  <p>1인 29,000원 · 매일 17:00–22:00 (한국 시간)</p>
  <a href="/gangnam/booking">강남점 예약 가능 시간 보기</a>
</main>
```

## 3. 서비스별 접근 확인

| 대상 | 확인 방법 |
|---|---|
| [Meta Muse](https://www.meta.com/help/superintelligence/2124746764949121/) | 비서의 브라우저에서 공개 URL을 열어 본다. Meta 검색 크롤러가 방문했다는 사실만으로 Muse가 페이지를 읽었다고 집계하지 않는다. |
| [Claude Duet](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf) | Anthropic 호스팅 브라우저의 `Claude-Agent`는 공식 IP 목록과 대조한다. `Claude-User`의 robots.txt 규칙과 별개다. |
| [ChatGPT Dots(닷)](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) | 클라우드 브라우저가 막히면 [OpenAI 접근 가이드](https://developers.openai.com/commerce/agent-access)에 따라 CDN의 Web Bot Auth 서명 검증 결과를 확인한다. |
| 피클(Pickle)·키링(Keyring)·인스팅트(Instinct) 등 | 동일한 URL과 과제로 확인한다. 공식 식별자를 확인하지 못한 서비스는 제품명을 추측해 robots.txt나 방화벽에 등록하지 않는다. |

검색 색인·학습·사용자 요청의 정책은 [GEO](geo.md)에서 확인한다. 공개 경로의 의도치 않은
403·429, 반복 인증 화면을 조사하되 User-Agent 문자열만 보고 허용하지 않는다. 로그인, 권한 검사,
요청 제한과 비공개 경로 보호는 유지한다.

## 4. 브라우저와 실제 비서에서 재검사

1. 새 브라우저 세션에서 직접 URL을 열고 키보드와 접근성 트리로 링크·입력란의 이름과 목적지를 확인한다.
   새로고침 후에도 선택한 상품·지점이 맞는지 본다. 결제·예약 확정·문의 전송·전화 발신 전에 멈춘다.
2. 사용할 수 있는 비서에 공개 URL과 같은 과제를 준다. 반환한 사실과 링크를 원본에 대조한다.
   URL 없이 사이트를 **발견**하는 실험은 따로 기록한다.
3. [측정 루프](measure.md)에 HTML 검사, 브라우저 확인, 서비스별 실측을 나눠 기록한다.
   접근할 수 없는 서비스는 미측정으로 둔다.
