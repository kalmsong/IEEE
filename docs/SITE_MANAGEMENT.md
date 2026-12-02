# IEEE 문서 관리 페이지 — 운영 가이드

**관리 페이지:** [https://kalmsong.github.io/IEEE/](https://kalmsong.github.io/IEEE/)  
**실제 진입 파일:** 저장소 루트 `index.html`  
**구축일:** 2026-12-02 · AIR Document 06 Editorial/Research 스타일  
**관리 목적:** 발표자료와 제안서의 **현재 기준·검토 중·보존본**을 쉽게 구분하여 열람하고, 연구기록을 연결한다.

## 1. 현재 카탈로그

| 분류 | 파일 | 상태 / 직접 링크 |
|---|---|---|
| 발표 | `presentations/GenAI_for_Good_Proposal_Review_v1.8.html` | **현재 개정**, 18장. 기존 v1.4 UI 복원·제안 논리 전면 재작성 |
| 발표 | `presentations/GenAI_for_Good_Proposal_Review_v1.7.html` | **최신 서술형 발표**, 16장. 도시의 사용자 문제·실증·F.AIR 사례 중심 |
| 발표 | `presentations/GenAI_for_Good_Professor_Brief_v1.6.html` | **최신 검토 기준본**, 17장. 시제품/평가·문장 전면 개정 |
| 발표 | `presentations/GenAI_for_Good_Professor_Brief_v1.4.html` | **발표 기준본**, 14장. 내용은 2026-11-28 기준으로 최신 기술개발 결과를 반영하지 않음 |
| 발표 | `presentations/GenAI_for_Good_Proposal_Review_v1.5.html` | **검토본**, 20장. 확정 발표 아님 |
| 발표 | `presentations/GenAI_for_Good_Kickoff_v1.3.html` | 전체 34장 참고 |
| 발표 | `presentations/GenAI_for_Good_Kickoff_v1.2.html` | GENIE·시스템 전략, 31장 |
| 발표 | `presentations/GenAI_for_Good_Kickoff_v1.1.html` | 자료 확보·검증, 29장 |
| 발표 | `presentations/GenAI_for_Good_Kickoff_v1.html` | 원본 27장 보존 |
| 제안서 | `proposals/2026-12-02/revision-v06.html` | **현재 개정**, 리브네 `#rivne`, 스코페 `#skopje`, 심사 `#evaluation`. v0.4 CSS 유지 |
| 제안서 | `proposals/2026-12-02/revision-v05.html` | **최신 서술형 제안서**, 리브네 `#rivne`, 스코페 `#skopje`, 비교 `#review` |
| 제안서 | `proposals/2026-12-02/revision-v04.html` | **최신 검토 기준본**, 스코페 `#skopje`, 리브네 `#rivne`, 팀·실증 `#evaluation` |
| 제안서 | `proposals/2026-12-02/revision-v03.html` | **최신 한글 개정본**. 스코페 `#skopje`, 리브네 `#rivne`, 심사 피드백 `#review`. 공식 제출본 아님 |
| 제안서 | `proposals/2026-12-02/index.html` | v0.2 이전 검토본. 역시 두 도시를 포함 |
| 연구·기록 | `docs/` 내부 Markdown 14종 | 제안서 히스토리·기술 진행·공식 자료 분석·GENIE·Zindi 등 |

사이트는 총 **28개 파일 항목**을 제공하며, 두 도시 제안서로의 앵커 링크는 동일한 제안서 HTML 내부의 별도 진입점이다. 따라서 도시별 링크가 있어도 파일 개수는 늘어나지 않는다.

## 2. 화면 기능과 배포 원리

- 첫 화면에서 중요 자료 3종(최신 도시 제안 발표 v1.8 / 최신 제안서 v0.6 / 제안서 이력) 바로가기.
- **자료 카탈로그**: 발표, 제안서, 연구·기록을 구분해 탐색.
- 버전·도시·주제어를 검색. 카탈로그 제목과 설명, 내장 검색 키워드를 기준으로 **클라이언트에서만** 검색함.
- 발표·제안 링크는 실제 버전별 HTML을 직접 연다. Markdown 연구·기록은 **GitHub에서 렌더링된 문서 화면**으로 열리도록 연결한다. 오래된 파일의 본문은 이 작업으로 수정하지 않음.
- 서버·DB·외부 API 없음. 접근 권한 관리/편집 기능은 제공하지 않으며 원본 편집은 GitHub에서 수행.
- 사이트가 계속 최신 파일을 자동 발견하는 방식은 아님. **새 발표·제안 파일이 추가될 때 카탈로그도 업데이트**해야 함.

## 3. 새 버전 등록 규칙

1. 기존 발표·제안서 HTML은 삭제하거나 덮어쓰지 말고 `presentations/` 또는 날짜별 `proposals/` 경로에 별도 저장.
2. 루트 `index.html`의 카탈로그에서 알맞은 분류의 자료 카드/행을 추가. 이름, 버전, 내용, 상태, 경로와 검색 키워드를 모두 갱신.
3. 첫 화면 추천 카드가 변경되어야 하면 링크와 설명을 함께 변경. **파일의 버전 번호가 더 높다는 이유로 확정본으로 지정하지 않음**.
4. 목록·필터 수량(발표/제안서/기록)과 결과 안내의 정적 개수를 같이 갱신.
5. **상대경로**로 실제 파일 존재 여부 확인: `presentations/...`, `proposals/...`, `docs/...`. 도시는 `#skopje`/`#rivne` 앵커까지 확인.
6. 데스크톱·모바일에서 카드·탭·검색·바로가기 검수. 발표 스크롤/키보드 전환과 제안서 앵커 이동 확인.
7. `README.md`, 발표 `presentations/CHANGELOG.md`, 제안서 `docs/PROPOSAL_HISTORY_2026-12-02.md`에 변경 사유 기록.

## 4. 현재 상태를 잘못 표시하지 않기

- v1.8은 **현재 근거 중심 제안 발표 기준본**이다. v1.4의 UI를 복원해 사용했고 v1.7의 콘텐츠·디자인은 이력으로 보존한다. 이전 v1.6은 구현 항목 설명이 중심인 검토본으로 남겼다. 실제 Work의 최신 기술 로그를 자동 반영한 자료는 아니다. v1.4는 **이전 발표 기준본**으로 보존했다. 시험 진전은 [기술 진행 기록](IEEE_PROGRESS_2026-11-29.md)으로 확인.
- v1.5는 예시 문안 검토본. 최종 교수님 발표나 공식 제출 자료가 아니다.
- v0.3~v0.6의 가상 비용·절감, 수목 수치 및 사용자 장면은 **가상 시연값**. 실제 리브네·스코페 도시 원본 데이터가 아니다.
- 공모전 제출용 답안, 비공개 Test/Train 원문, 개인 실행 경로 상세, 비공개 도시자료, 운영 소스와 비밀값은 이 공개 저장소에 게시하지 않는다.

## 5. 구조와 근거

- 디자인: [AIR Document 06](https://github.com/kalmsong/AIR-Document). 이 저장소에서 사용한 것은 **읽기용 자료 관리 UI**이며, 기존 발표·제안서의 내부 레이아웃을 일괄 변환한 것이 아니다.
- `index.html`: 단일 HTML/CSS/JS 문서. 필터·검색 JS는 파일 목록의 `data-category`와 `data-search`에 작동.
- [README](../README.md), [발표 CHANGELOG](../presentations/CHANGELOG.md), [제안서 히스토리](PROPOSAL_HISTORY_2026-12-02.md).
