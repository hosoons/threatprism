# 분기 출처 리뷰 2027-01-02 (KST)

- 대상: `ops/sources.yaml` (version 2026-11-17 → 2027-01-02)
- 실행: 무인 분기 작업. 웹 증거는 이번 실행에서 직접 연 페이지만 인정
- 결과 요약: 네이버 제휴 확인 0 · 미확인 28 · 검토 필요 2(연합뉴스 2개 도메인) · T1 추가 2

## 1. 변경 사항 (증거 링크)

| 구분 | 도메인 | 변경 | 근거 (열람 페이지, 날짜) |
|---|---|---|---|
| T1 추가 | bacs.admin.ch | 스위스 연방 사이버보안청(BACS, 영문명 NCSC). 2024-01-01 연방 부처로 승격, 연방 행정 도메인 admin.ch | https://www.bacs.admin.ch/en/about-ncsc (2027-01-02 열람) |
| T1 추가 | incibe.es | 스페인 국가사이버보안원(INCIBE). "디지털전환·공공부문부 산하 공공기관" | https://www.incibe.es/en/incibe/corporate-information/what-is-incibe (2027-01-02 열람) |
| 검토 표시 | yna.co.kr, yonhapnews.co.kr | 항목은 유지, `# REVIEW: drop?` 주석 추가(T2 적용은 그대로) | 하단 2-2 참조 |
| 버전 | version | 2027-01-02로 갱신 | — |

- 두 T1 도메인은 최근 3개월 수집 데이터에서 교차확인 URL로 실제 사용됨(bacs.admin.ch 1회, incibe.es 1회)
- 국내 언론 28개 도메인의 주석 변경은 없음. 직접 연 평판 있는 근거가 없어 모두 `naver: unverified`로 유지
- `data/sources/registry.*`는 이번 커밋 대상이 아님. 사본에서 `build_registry.py`로 파싱해 정상 생성 확인, 다음 파이프라인 실행 때 재생성 필요

## 2. 국내 언론 네이버 제휴 점검

### 2-1. 확인 시도와 한계
- 네이버 언론사 페이지(media.naver.com/press/…)는 검색 결과에 색인되지 않음. 직접 입력한 URL은 무인 실행에서 승인 대기로 철회되어 열람 불가
- 네이버 뉴스제휴위원회 2026년 심사 결과(2026-11-18): 607개사 신청, 신규 통과 0곳. 기존 제휴사의 재평가·제재는 기사에 언급 없음
  - https://journalist.or.kr/news/article.html?no=62103 (2026-11-18)
- 2027년 심사 공지(2026-12-28): 통과 기준 콘텐츠 85점·검색 75점으로 하향, 운영평가 감점 첫 반영. 감점 통보 매체는 "다수"라고만 하고 실명은 없음
  - https://journalist.or.kr/news/article.html?no=62387 (2026-12-28)
- 참고용 2차 자료(근거로 채택하지 않음): 개인 블로그(gobooki.net, 2026-10-15 기준)의 '네이버 언론사 편집판' 구독자 표
  - 표에 있음(20개): 연합뉴스, 전자신문, 지디넷코리아, 한국경제, 매일경제, 조선일보, 중앙일보, 동아일보, 한겨레, 한국일보, 뉴시스, 뉴스1, 이데일리, 디지털타임스, 아이뉴스24, 디지털데일리, 블로터, 세계일보, 헤럴드경제, 머니투데이
  - 표에 없음(7개): 보안뉴스, 데일리시큐, 아이티데일리, 뉴데일리, 디지털투데이, 머니투데이방송(MTN), 뉴스핌. 검색제휴 가능성이 있으나 미확인
  - 블로그는 검증 가능한 출처 기준에 미달해 주석 변경 근거로 쓰지 않음. 다음 리뷰 때 네이버 언론사 페이지로 직접 확인 필요

### 2-2. 검토 필요 (REVIEW: drop?)
- 연합뉴스(yna.co.kr, yonhapnews.co.kr)
  - 제재 이력: 2021-11 제평위 재평가 탈락, 네이버 콘텐츠제휴에서 뉴스스탠드로 강등
    - https://www.journalist.or.kr/m/m_article.html?no=50454 (2021-11-12)
  - 이후 경과: 2021-12-24 법원 가처분 인용("본안 판결 확정 시까지 계약해지 효력 정지")으로 서비스 재개
    - https://www.journalist.or.kr/m/m_article.html?no=50767 (2022-01-04)
  - 판단: 제재 근거가 있어 규칙상 검토 표시. 다만 가처분으로 지위가 회복됐고 국가기간통신사라 즉시 제외할 근거는 약함. 본안 소송 결과를 확인한 뒤 사람이 결정 권고
  - 이에 따라 koreancenter.or.kr(연합뉴스 한민족센터) T2 추가 여부도 같은 결정에 연동

### 2-3. 미확인 잔여 (28개, 전부 `naver: unverified` 유지)
- yna.co.kr, etnews.com, zdnet.co.kr, hankyung.com, mk.co.kr, chosun.com, joongang.co.kr, donga.com, hani.co.kr, hankookilbo.com, newsis.com, news1.kr, edaily.co.kr, dt.co.kr, inews24.com, ddaily.co.kr, boannews.com, dailysecu.com, itdaily.kr, newdaily.co.kr, yonhapnews.co.kr, bloter.net, digitaltoday.co.kr, segye.com, heraldcorp.com, mt.co.kr, mtn.co.kr, newspim.com
- 다음 리뷰 권고: 사람이 연 네이버 언론사 페이지 URL을 작업 프롬프트에 넣거나, WebFetch 허용 목록에 media.naver.com 추가 필요

## 3. 도메인 변경(리브랜드·리다이렉트) 점검
- 셸에서는 외부 사이트 접속이 차단되어(프록시 403) 전수 리다이렉트 점검 불가
- 관찰 1: 보안뉴스 구형 모바일 URL(m.boannews.com/html/detail.html?idx=…)이 **http**://www.boannews.com/news/articleView.html?idxno=…로 302 리다이렉트됨
  - 수집 단계에서 http URL을 sourceUrl로 쓰면 블랙리스트("not https")에 걸릴 수 있음. 수집기가 https 최종 URL을 쓰는지 확인 필요
- 관찰 2: 스위스 NCSC → BACS 개편(2024-01-01), 도메인 ncsc.admin.ch와 bacs.admin.ch 병존. ncsc.admin.ch는 직접 열지 않아 미등록
- 관찰 3: 수집 데이터의 호스트(biz.heraldcorp.com, news.mtn.co.kr, biz.newdaily.co.kr, mobile.newsis.com 등)는 모두 등록 도메인의 하위 도메인이라 정상 매칭
- 그 외 등록 도메인의 리브랜드 근거는 찾지 못함

## 4. 미등록(T3) 상위 10개 도메인 — 권고만, 미반영
- 집계: 2026-10~2027-01 ops/runs/*.json + data/daily/*.json의 source·sourceUrl·crossCheckUrls 필드 (파일 87개)
- 동률(3회) 도메인은 sourceUrl 사용 횟수 순으로 정렬. 나머지 3회 동률: thenextweb.com, g-enews.com, rescana.com, benton.org, chipdispatch.com

| # | 도메인 | 빈도 | 성격 | 권고 | 근거 |
|---|---|---|---|---|---|
| 1 | etoday.co.kr | 6 | 국내 경제지(이투데이) | T2 후보 (네이버 제휴 확인 후) | 국내 기준은 네이버 제휴. 이번 실행에서 미확인 |
| 2 | cybersecuritynews.com | 5 | 해외 보안 뉴스 | T3 유지 | about 페이지: 정정 정책은 있으나 운영 주체·편집자 실명·주소 미공개 (https://cybersecuritynews.com/about-us/) |
| 3 | koreancenter.or.kr | 5 | 연합뉴스 한민족센터 | T2 후보 (연합뉴스 REVIEW 결론에 연동) | 연합뉴스 운영 확인 (https://www.koreancenter.or.kr/com/com-1.html) |
| 4 | securityonline.info | 4 | 해외 보안 뉴스 | T3 유지 | 운영 주체·정정 정책을 확인하지 못함 |
| 5 | asiatoday.co.kr | 4 | 국내 일간지(아시아투데이) | T2 후보 (네이버 제휴 확인 후) | 이번 실행에서 미확인 |
| 6 | telecomlead.com | 4 | 통신 업계 매체 | T3 유지 (재검토) | 기자 실명·소유 구조를 확인하지 못함 |
| 7 | biz.sbs.co.kr | 4 | SBS Biz (지상파 계열) | T2 후보 (sbs.co.kr, 네이버 제휴 확인 후) | 이번 실행에서 미확인 |
| 8 | newsway.co.kr | 3 | 국내 경제지(뉴스웨이) | T2 후보 (네이버 제휴 확인 후) | 이번 실행에서 미확인 |
| 9 | windowsforum.com | 3 | 포럼 'News Desk' | **BLOCK** | "AI systems may research, draft, illustrate, and automatically publish … without individual human review" = AI 대량 생성 (https://windowsforum.com/pages/news-desk/) |
| 10 | byline.network | 3 | 국내 IT 전문지(바이라인네트워크) | T2 후보 (네이버 제휴·기준 확인 후) | 이번 실행에서 미확인 |

- 참고: 공식 기관·프로젝트 성격의 T3 도메인(drupal.org 2회, digital.nhs.uk 1회, fidoalliance.org 1회)은 T1 후보. 공식성은 미검증이라 이번에는 미반영

## 5. 다음 분기 과제
- 연합뉴스 REVIEW 결정(본안 소송 결과 확인)
- 네이버 언론사 페이지 직접 열람 경로 확보 후 28개 도메인 일괄 확인
- 보안뉴스 http 리다이렉트가 수집에 미치는 영향 점검
- registry.json/csv 재생성
