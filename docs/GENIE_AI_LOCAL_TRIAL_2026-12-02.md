# GENIE.AI 독립 설치·연동 검증 계획 (2026-12-02)

**상태: 공식 구조 확인·Mac 사전 점검 도구 작성 완료. GENIE.AI 전체 서비스 설치/실행, IEEE 엔진 연동은 아직 미검증.**

## 1. 개념을 구분해야 하는 이유
- 공식 프레임워크: [GENIE.AI](https://opensource.unicc.org/un/itu/genie-ai), UN/ITU/UNICC 오픈소스 공공서비스 RAG 플랫폼. 사용자 UI(Vue), Node/Express BFF, Keycloak, ArangoDB, Docling, OPEA ChatQnA, TEI 임베딩/재랭킹, vLLM 생성, 운영/관측 기능.
- 공식 IEEE GenAI for Good 기술평가는 별도로 Zindi 600문항 문서·표·GIS 문제 풀기. `IEEE One-Click v7`은 현재 **이 기술평가용 독립 풀이 엔진**이고, GENIE.AI 자체가 아니다.
- GENIE.AI 사용 요구사항은 공식 IEEE FAQ의 기술 스택 부분에 표시됨. 제안에서 AI 앱의 기반 프레임워크와 실질적 통합 방식을 구분해야 하며, 현 상태로는 **사용/연동 완료라고 주장하지 않는다**.

## 2. 공식 실행 환경 및 제약
- [설치 가이드](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/install-guide/): 주로 Ubuntu Linux 22.04 검증. Docker Compose/Swarm, Node.js 22+, 최소 개발 기준 8 vCPU/16GB RAM; GPU 또는 외부 모델 서비스가 있어야 본격적인 채팅.
- [FAQ](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/faq/): AI 서비스가 없는 모드는 UI/API가 동작해도 채팅 생성이 제공되지 않을 수 있다.
- Mac은 Linux 서버 환경과 동일한 검증 호스트가 아니므로 Docker 환경을 먼저 확인하고, 공식 소스 복제 후 `.env`와 비밀키를 설정해야 한다.
- 공식 소스 URL: `https://opensource.unicc.org/un/itu/genie-ai.git` (타인의 이름 비슷한 Genie SDK/Google Genie/QC Genie와 혼동하지 말 것).

## 3. 현 시점 검증
- 로컬 Mac은 이 채팅에서 접근 불가하여 **설치·LLM 추론 실제 실행 결과 0건**.
- 대신 다운로드 가능한 별도 `GENIE_AI_Local_Check_Kit_20261202.zip`을 만들어, `GENIE_MAC_CHECK.command` (환경 점검 / 사용자가 확인한 뒤 공식 소스 복제 / .env가 준비됐을 때 Compose 구문 점검)를 구현.
- 실행기는 IEEE 원본, 모델, 체크포인트, Docker 서비스/모델을 **자동 수정·설치·실행하지 않음**. GNU Bash 구문 검사, 도커 없는 Linux 샌드박스에서 사전 검사·보고서 생성 확인. **Mac 실기기 실행은 미검증**.

## 4. 검증할 단계
1. 새 Mac 테스트 폴더에서 ZIP 해제 후 `bash GENIE_MAC_CHECK.command`; 메뉴 1에서 Docker·Git·Node·RAM 확인.
2. 메뉴 2로 공식 소스를 격리된 `GENIE_AI_SOURCE`에 복제. Mac 원본 `~/Documents/IEEE`는 건드리지 않는다.
3. 공식 설치 가이드로 `.env` 비밀값 설정, 메뉴 3에서 Compose 파일 구문 검사. 비밀값 Git 커밋 금지.
4. 공식 Ubuntu/Docker 또는 충분히 호환되는 테스트 호스트에서 현재 공식 Compose 명령으로 서비스 실행; 헬스/API/로그인/문서 수집 및 RAG 질의 별도 검증.
5. IEEE 풀이 엔진을 GENIE.AI의 문서 검색 결과·도구 경로로 연동할 계획을 검토하되, **실제 호출·출처·계산의 E2E 시험 전에는 연동 완료로 보지 않음**.

## 5. 성능 주장 제한
- v7의 모델 비활성 합성 48/48 및 통합 테스트 270/270은 GENIE.AI 설치/연동 성공 지표가 아님.
- 공식 Train 9문항 개선 및 Test 101건 후보 역시 독립 검증 전; GENIE.AI 설치가 그 목표를 자동으로 해결하지 않는다.

## 참고
- [GENIE.AI 시작 문서](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/welcome/)
- [GENIE.AI 설치](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/install-guide/)
- [GENIE.AI 공식 Git](https://opensource.unicc.org/un/itu/genie-ai)
- [IEEE FAQ](https://ieeeht.org/wp-content/uploads/2026/11/FAQ-_-GenAI-for-Good-Challenge_-Cities-Edition.pdf)
