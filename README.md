# IEEE GenAI for Good Challenge — Cities Edition

## IEEE 풀이 엔진 개선 기록 (v7 · 2026-12-02)

**코드 안정성 테스트 수와 공식 문제 해결 수는 다릅니다.** 현재 v7은 두 CSV/표의 명시적 조인·집계 질문을 다르게 표현해도 기존 검증된 계산기를 호출하는 기능을 보강했습니다.

- [개발 진행 이력·공식 성과 구분](docs/IEEE_ENGINE_PROGRESS_2026-12-02.md)
- [동일 합성 입력에서 v6/v7 검증](docs/IEEE_ENGINE_V7_VALIDATION_2026-12-02.md)
- [변경 소스 및 적용 패치](engine/v7/README.md)

**관찰:** 모델 호출을 차단한 새 합성 48문항에서 v6은 0건, v7은 답·양쪽 출처까지 48건 재현. 미지원 요청 16건은 양쪽 모두 보류. 기존 v6 독립 풀이 40건 유지, 전체 코드 검사는 270개 통과. **공식 Train 3/9 개선 여부 및 Test 101건 목표는 아직 재검증하지 않았습니다.** 실제 원본 Mac 평가 폴더와 기존 체크포인트는 변경하지 않았습니다.


IEEE Humanitarian Technologies × UNDP의 **GenAI for Good Challenge: Cities Edition (2026–2027)** 참가 검토를 위한 공개 리서치·킥오프 저장소입니다.

> **상태 (2026-12-02):** 서술형 도시 제안은 리브네와 스코페를 비교 중이며 최종 지원 도시는 미선정입니다. 발표 v1.7과 한글 제안서 v0.5는 심사 검토용 완성도 개정본이지만, 실제 도시 데이터·현지 검증자·참가팀 및 실증 성과는 미확정입니다. Zindi 기술 개발 결과는 별도 진행 기록을 확인해야 하며 현재 Work 개발이 이 공개 저장소에 자동 반영되지는 않습니다. 본 저장소는 IEEE/UNDP의 공식 사이트가 아닙니다.

## 현재 검토본 (2026-12-02)

- **[발표 v1.8 — 구 AIR Document UI 복원 및 근거 중심 재작성](presentations/GenAI_for_Good_Proposal_Review_v1.8.html)**: 18장. 지원금 중단·거주 중 공사·허가와 현장 확인의 차이가 제안을 어떻게 바꾸는지 설명.
- **[제안서 v0.6 — 한글 두 도시·분석 중심](proposals/2026-12-02/revision-v06.html)**: 기존 읽기형 UI 사용, 리브네/스코페 제안서와 선정·평가의 논리 재작성.
- **[문장·논리 검수 이력](docs/PROPOSAL_HISTORY_2026-12-02.md#10-v06--v18-논리사고-밀도-재검수-2026-12-02)**: 제목은 특정 조건과 판단 결과, 본문은 근거와 분석을 담당하도록 교정.

## 사이트에서 자료 찾기

| 자료 | 바로가기 | 읽는 목적 |
|---|---|---|
| **자료 관리 홈** | [IEEE 자료 라이브러리](https://kalmsong.github.io/IEEE/) | 전체 발표·제안·진행 기록 검색 |
| **현재 발표 v1.8** | [근거 중심 발표 18장](presentations/GenAI_for_Good_Proposal_Review_v1.8.html) | v1.4 UI 복원, 사용자 조건·검증 근거에 집중 |
| **현재 제안서 v0.6** | [리브네·스코페 두 도시 제안](proposals/2026-12-02/revision-v06.html) | v0.4 읽기형 UI 유지, 주장·근거·분석 강화 |
| 시제품 계획 | [시제품·팀 역할·평가 계획](docs/PROPOSAL_IMPLEMENTATION_AND_EVALUATION_2026-12-02.md) | 입력자료·완료 기준·협의 조건 |
| 제안서 이력 | [논의·개정 히스토리](docs/PROPOSAL_HISTORY_2026-12-02.md) | 변경 이유, 미해결 리스크 |
| 사이트 관리 | [홈페이지 업데이트 가이드](docs/SITE_MANAGEMENT.md) | 새 버전 등록 및 검수 |

## 한글 제안서 · 심사 검토 (2026-12-02)

- **[v0.5 최신 서술형 개정](proposals/2026-12-02/revision-v05.html)** — 스코페·리브네 각 도시의 사용자 문제·사용 흐름·F.AIR 차별화·실증·예비 예산을 연결하고, 우크라이나 Energodim 신규신청 중단 상황(2026-04-22~)을 리브네 사례에 반영.

- **[v0.4 이전 실행 계획본](proposals/2026-12-02/revision-v04.html)** — 도시별 한 가지 과업, 정확한 MVP 기능, 현지 데이터 확보 조건, 검증 책임, 평가 지표를 구체화. 이전 v0.3은 보존.
- **[시제품·팀·평가 상세](docs/PROPOSAL_IMPLEMENTATION_AND_EVALUATION_2026-12-02.md)** — 실행 조건과 중단 기준.

- **[이전 한글 제안서 v0.3 · 가상 실증 시나리오](https://kalmsong.github.io/IEEE/proposals/2026-12-02/revision-v03.html)** — 스코페의 녹지관리 관점 변경, 리브네의 조건 변경 시 가상 계산·후보 재선정, 두 도시 A/B 실증 평가 계획. 이전 HTML v0.2는 보존.
- **[제안서 히스토리·결정 및 미확정사항](docs/PROPOSAL_HISTORY_2026-12-02.md)** — 논의 변경, 심사 피드백, 다음 검증 과제.
- **[이전 HTML v0.2](https://kalmsong.github.io/IEEE/proposals/2026-12-02/)** — 교수·심사위원 관점의 비판적 피드백, 스코페 GreenScope / 리브네 F.AIR Retrofit 한글 제안서 본문(각 12개 장), 수정 우선순위. 기존 발표자료 v1.4를 변경하지 않는 별도 페이지. **미확정 데이터·팀·성능을 제출 완료로 주장하지 않는 검토용 초안**.
- [HTML 원본 보기](proposals/2026-12-02/index.html) · GitHub Pages가 활성화되어 있어야 위의 독서 페이지가 열립니다.

## 킥오프 발표자료

- **[v1.7 최신 도시 제안 발표](presentations/GenAI_for_Good_Proposal_Review_v1.7.html)**: 16장. 도시 현황과 사용자에게 필요한 판단을 먼저 보여주고 F.AIR 작동 장면·데이터·기술·평가 순서로 연결. 기준 발표는 v1.7로 변경, 이전 버전 보존.

- **[v1.6 교수님 브리핑 이전 개정본](presentations/GenAI_for_Good_Professor_Brief_v1.6.html)**: 17장. 추상적인 제안 문장을 줄이고 도시별 구현·검증 조건, F.AIR 가설과 실제 미검증 항목을 구분.

- **[자료 관리 홈페이지 — GitHub Pages](https://kalmsong.github.io/IEEE/)**: 발표 HTML 6개 버전, 제안 HTML 2개 버전, 관련 기록 13개를 한곳에서 검색·열람합니다. 이제 홈페이지는 발표 자체가 아닌 **자료 라이브러리**입니다.
- **[교수님 발표 기준본 v1.4 직접 열기](presentations/GenAI_for_Good_Professor_Brief_v1.4.html)**: 14장. 내용은 2026-11-28 기준이며 최신 기술 검증 기록을 대체하지 않습니다.

- **[v1 — 확정 백업](presentations/GenAI_for_Good_Kickoff_v1.html)**: v0.2와 v0.3을 병합했던 원본 27장. 내용·구조를 수정하지 않고 보존.
- **[v1.1 — 편집 작업본](presentations/GenAI_for_Good_Kickoff_v1.1.html)**: 기존 27장 유지 + 근거 기반 2장 추가. 순서 재배치, 장수 및 내비게이션 개선, 비공개 Zindi 데이터에 대한 표현 정정.
- **[v1.2 — 도시특화 AI Q&A + GENIE 사전 테스트](presentations/GenAI_for_Good_Kickoff_v1.2.html)**: 총 31장. 기존 29장 보존, 제안 대상과 기술평가의 구분 및 최소 GENIE 검증 범위 2장 추가.
- **[v1.3 — 제출물·검증 결과·도시 제안](presentations/GenAI_for_Good_Kickoff_v1.3.html)**: 총 34장. 교수님 보고용 결과 중심 3장 추가. [바로 보기](https://kalmsong.github.io/IEEE/#slide-31).
- **[교수님 발표 v1.4 — 실험결과·배점·두 도시 제안 목업](presentations/GenAI_for_Good_Professor_Brief_v1.4.html)**: 14장. 현재 Pages 메인으로 복귀. 기존 34장 v1.3은 백업.
- **[v1.5 — 도시 소개·제안서 문안 예시·자료 관리](presentations/GenAI_for_Good_Proposal_Review_v1.5.html)**: 20장. 제안서 예시 실험본(메인에서는 제외). 기존 v1.4 보존.
- [변경 이력](presentations/CHANGELOG.md)

**현재 Pages 메인은 AIR Document 기반 통합 문서 관리 페이지입니다(2026-12-02 변경).** 발표 v1.8(18장)과 제안서 v0.6이 현재 검토 기준입니다. 기존 교수님 발표 v1.4(14장)는 `presentations/` 아래 기준본으로 보존하고, v1.5(20장)는 검토본으로 분리합니다. 발표 버전이 추가되어도 홈페이지를 발표 HTML로 바꾸지 않습니다. 새 파일은 `presentations/` 또는 `proposals/`에 추가하고 [사이트 운영 가이드](docs/SITE_MANAGEMENT.md)에 따라 관리 페이지의 목록·상태·바로가기를 갱신합니다.

## 기술평가 진행 기록

- [실행 기록과 풀이 품질 감사](docs/IEEE_PROGRESS_2026-11-29.md#k-2026-11-30-재검토--답안-생성과-풀이-검증의-구분)에 Train 검증, Test 후보의 한계와 후속 검증 방향을 정리했습니다.

## 연구 및 의사결정 자료

| 자료 | 설명 |
|---|---|
| [공모전 개요](docs/PROGRAM_BRIEF.md) | 목적, 제출물, 지원·심사 과정, 일정 |
| **[교수님 보고용 핵심 브리핑](docs/PROFESSOR_BRIEF_2026-12-03.md)** | 12월 3일 결과 중심 3분 발표 순서·시연 포인트·검증 한계 |
| [도시 과제 분석](docs/CITY_USE_CASES.md) | 스코페·리브네의 최소 필수기능, 데이터 제공 상태, 개발 위험 |\n| **[두 도시 제안서 목업·심사표](docs/PROPOSAL_MOCKUPS_AND_SCORECARD_2026-11-28.md)** | 스코페 vs 리브네 업무 시나리오, GENIE 연동, 팀 역량, 내부 가중 비교 |
| [Zindi 기술시험](docs/ZINDI_ASSESSMENT.md) | 제공 파일 목록, 모델·도구 제한, 평가 및 코드 재현성 |
| [GENIE와 시스템 설계](docs/GENIE_ARCHITECTURE.md) | GENIE·언어모델·ADK·도시 전문도구의 역할 분리 |
| **[GENIE 핵심 Q&A·사전 테스트](docs/GENIE_QA_AND_TEST_PLAN.md)** | Zindi와 GENIE의 시점·역할 구분, 도시특화 AI 시스템, 실제 테스트 방법 |
| [근거 및 출처](docs/SOURCE_REGISTER.md) | 공식 URL, 확인 수준, 조사일 |
| [결정 및 다음 단계](docs/DECISIONS.md) | 확정사항·미결사항·우선 확인 사항 |
| **[기술 개발목표·검증현황·제출 준비 로드맵](docs/DEVELOPMENT_PLAN_AND_STATUS_2026-11-28.md)** | 범용 자료 카탈로그·GIS 도구, Train/Test 구분, 11/30·12/03·12/13 일정, 자료 신청 및 차별화 전략 |
| [공개 저장소 운영 원칙](docs/PUBLIC_REPO_POLICY.md) | 비공개 코드·도시 데이터·시험 파일 관리 원칙 |

## 특히 구분해야 할 세 가지

1. **도시 과제**: 스코페(녹지대장) 또는 리브네(에너지 개선 컨설팅) 등 도시 1곳의 실제 업무 문제 해결.
2. **1차 지원**: IEEE 서술형 제안서 + Zindi 600문항 Markdown 답안. 기술시험은 노트북 제출이 아니며, 코드 재현성은 별도로 검증됨. 도시용 웹서비스의 완성은 첫 접수 시 필수 아님.
3. **GENIE.AI**: 도시용 AI의 공통 오픈소스 기반. IEEE 공식 FAQ는 사용 필수, 모집페이지는 강력 권장으로 표기. 최종 조건 확인 필요. 1차 제안서는 적용 계획, Zindi 시험에서는 사용 요구 없음. 전용 Colima VM에서 프런트엔드만 실행 검증. 전체 백엔드/AI 구성은 아직 미검증.

## 공식 자료

- [IEEE 공식 안내](https://ieeeht.org/get-involved/funding-opportunities/genai-for-good/)
- [Skopje 공식 과제](https://ieeeht.org/wp-content/uploads/2026/11/GAI4GC-Cities-Edition-Use-Case-Green-Infrastructure-AI-Assistant-Skopje-North-Macedonia.pdf)
- [Rivne 공식 과제](https://ieeeht.org/wp-content/uploads/2026/11/GAI4GC-Cities-Edition-Use-Case-Energy-Advisory-AI-Assistant-Rivne-Ukraine.pdf)
- [Zindi 기술시험](https://zindi.world/competitions/GenAI-for-Good-Challenge)
- [Zindi 데이터 안내](https://zindi.world/competitions/GenAI-for-Good-Challenge/data)
- [GENIE 공식 문서](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/welcome/)

## 권리 및 데이터

공모전 공식 PDF·Zindi 원천자료는 **원본을 복제하지 않고 링크와 독자적인 조사 메모**로 관리합니다. Zindi 자료에는 원천별 저작권·라이선스와 Train/Test 분리 규정이 적용됩니다. AIRTECT 운영 코드, 비공개 DB, 키·토큰, 미승인 도시 행정자료는 이 공개 저장소에 저장하지 않습니다. 이 리서치 저장소의 라이선스는 아직 지정하지 않았습니다. 공모전 제출용 오픈소스 코드의 라이선스는 별도로 결정해야 합니다.