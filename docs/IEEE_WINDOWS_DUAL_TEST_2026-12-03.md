# 2026-12-03 · Windows에서 IEEE v7 + GENIE.AI 분리 검증

**실행 결과 상태: 아직 사용자 Windows PC에서 미실행.** 안내·사전 점검 키트 제작만 완료. Mac 로컬 평가 폴더 및 IEEE Test 원본 미변경.

## A. IEEE One-Click v7
- 독립 폴더 예시: `C:\IEEE_Test_v7`; 이 대화에서 전달한 `IEEE_OneClick_v7_20261202.zip`을 해제.
- Python 3.12 설치 후 `START_WINDOWS.cmd` 실행. 실행기가 전용 `.venv`에 의존 패키지를 설치한다.
- 메뉴 **2: 합성·회귀 코드 검사 → 9: v6 범용 합성 → 10: v7 조인·표현 변형 합성**.
- 실제 Train은 원본 `data\`, `models\`를 별도 폴더로 **복사**, Ollama를 설치하고 원본 자료/모델 digest 검증 후 메뉴 **3 → 4**. v7이 사용하는 별도 Ollama 포트: `11439`.
- Train 결과 공유 대상: `results\checks.json`, `results\train\summary.json`, `results\train\predictions.json`, `results\PROBLEM_LIST.md`. 공식 600 Test는 Train 검수·중복 실행 여부 확인 전 실행 보류.
- 지난 v7의 270/270 코드 테스트, 48/48 합성 계산은 **공식 Train·Test 성능이 아니다**.

## B. GENIE.AI (UNICC/ITU 오픈소스 플랫폼)
- 독립 폴더 예시: `C:\GENIE_AI_Test`; 이 대화의 `GENIE_AI_Windows_Check_20261203.zip`을 해제 후 `GENIE_WINDOWS_CHECK.cmd` 실행.
- 메뉴 1은 **Windows·WSL·Docker Desktop·Git·Node 상태 읽기 검사**, 메뉴 2는 `CLONE` 수동 승인 후 공식 URL `https://opensource.unicc.org/un/itu/genie-ai.git` 복제, 메뉴 3은 공식 `.env`가 준비됐을 때 루트 Compose 문법만 점검한다.
- **Docker 서비스/모델 자동 설치·실행 없음**. `docker compose config --quiet` 통과는 실제 서비스·RAG 동작 증거가 아니다.
- GENIE.AI 공식 문서는 **Windows WSL2를 local dev로 안내**하고, 운영 서버는 Ubuntu 기반을 권장. 최신 단일 호스트 Compose 가이드는 루트 `docker-compose.yaml`·`.env` 구성 후 `docker compose up -d`를 사용한다. 단, 필수 비밀값을 모두 채우고 하드웨어·포트 충돌·서비스 구성을 확인한 뒤 본인이 수동 실행. `docker compose up -d`의 기본 Core UI/API는 채팅용 OPEA/LLM 모델 전체 동작을 의미하지 않음.
- 문서와 공식 설치 정보: [공식 소스](https://opensource.unicc.org/un/itu/genie-ai), [Compose 단일 호스트](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/), [초기 설치](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/install-guide/), [Windows Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/), [WSL2](https://docs.docker.com/desktop/features/wsl/).
- 환경 점검은 일반적인 Windows PowerShell 5.1 구문으로 작성; **Windows 실제 실행 테스트는 아직 수행하지 못함**.
- 공유 가능: `diagnostics\windows_preflight_*.txt` 내용 중 개인 정보 제거본. **절대 공유 금지**: `.env`, 토큰, 비밀번호, 내부 데이터.

## 테스트 통과 조건
1. IEEE v7 코드 검증 통과 및 기존 합성 시험 재현, 실제 Train 9문항의 새 버전 결과·근거 독립 점검.
2. GENIE.AI Windows Docker·WSL 준비 확인, 공식 코드 복제 및 설정 유효성 확인, 이후 실제 UI/API·인증·문서 인덱스·출처 RAG 질의 개별 검증.
3. **GENIE.AI 실행 여부와 IEEE 600문항 성능은 별개**, GENIE.AI가 v7 엔진을 호출하고 증거를 전달하는 연결까지 시험하기 전에는 `통합 완료`라고 기록하지 않는다.
