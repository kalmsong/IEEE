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


## 사용자 Windows PC에서 확인된 GENIE.AI 실행 로그 (2026-12-03 오전)

**출처:** 사용자가 전달한 Windows 사전 점검 및 메뉴 실행 출력. 개인 사용자명/로컬 상세 경로/기기 식별 정보는 공개 문서에서 제외.

| 검증 | 관찰 결과 |
|---|---|
| Windows | NT 10.0.26200.0 |
| RAM | 31.5GiB |
| 저장 공간 | 34.5GiB 여유 |
| Git, Docker CLI, Node/npm, WSL CLI | 모두 설치됨 |
| Node | v26.14.0 |
| Docker Compose | 5.8.1 |
| WSL | 버전 출력은 있으나 콘솔 문자 인코딩 깨짐. **실제 Linux 배포판이 WSL2인지 별도 미확인** |
| Docker Engine 접속 | **실패 [NOT READY]** (Docker Desktop/WSL 엔진 미연결 가능성, 원인 확정 전) |
| 공식 GENIE.AI GitLab 코드 | **복제 성공**, 104,009개 Git 객체·약 429MiB 수신 / 4,154개 파일 체크아웃 |
| `.env` | **없어서** 메뉴 3 Compose 검사 중단. 실제 Compose 구성 미검증 |
| Docker 컨테이너/서비스/AI 추론 | 사용자 로그에는 실행 성공 증거 없음. **미실행·미검증** |

**다음 안전 절차:**
1. Windows Docker Desktop 실행 및 Settings > General의 **Use WSL 2 based engine** 확인. Linux container 모드. PowerShell에서 `docker version`의 **Server** 섹션 / `docker info` 확인. 오류면 `docker context ls`, `wsl -l -v`, Docker Desktop 상태·진단 확인. WSL 버전 출력 깨짐은 PowerShell 인코딩 문제일 수 있으며 Docker Engine 오류의 원인으로 단정하지 않는다.
2. 복제된 `GENIE_AI_SOURCE` 루트에서 공식 `env` 템플릿 확인 후 PowerShell: `Copy-Item .\\env .\\.env`, `notepad .env`. **서로 다른 강한 비밀번호/클라이언트 시크릿**을 필수 변수에 배정하고 localhost URL을 설정. `.env`는 외부에 전송하거나 Git에 올리지 않음.
3. `docker compose config --quiet`와 Windows 점검 도구의 메뉴 3을 다시 시도. Compose 구문 성공은 서비스 구동 성공이 아님.
4. 디스크 여유 34.5GiB이므로 대규모 GPU 이미지/모델은 보류. 필요한 경우 여유 용량 확보 후 Core만 `docker compose up -d` (사용자가 명시적으로 실행할 때)로 시작; `docker compose ps`, `https://localhost/api/health`로 검증.
5. 이미 수동 복제에 성공했으므로 **메뉴 2 재실행할 필요 없음**.

문서 검증 출처: [공식 GENIE Docker Compose 설정](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/), [Docker WSL2 엔진 사용](https://docs.docker.com/desktop/features/wsl/).

**공식 Test 600문항 실행 건수는 이 GENIE 설치 로그로 추론하지 않는다.**


## 2026-12-03 · GENIE.AI Windows .env 간편 설정 추가
- 사용자 피드백: 공식 `env` 템플릿에 비밀번호·시크릿이 너무 많아 직접 작성이 어려움.
- 별도 `GENIE_AI_Env_OneClick_Windows_20261203.zip` 준비: `CREATE_ENV_WINDOWS.cmd`, `CREATE_ENV_WINDOWS.ps1`, 한국어 안내서. 이미 복제한 `GENIE_AI_SOURCE`의 **상위 폴더**에서 더블클릭하면 템플릿 `env`를 기반으로 `.env`를 새로 생성한다.
- 내부 DB/인증 시크릿은 Windows CSPRNG로 개별 생성하여 `.env`에만 저장. 기존 `.env`는 절대 덮어쓰지 않고, 시크릿을 콘솔/리포트/GitHub로 전송·기록하지 않는다. 로컬 URL은 `localhost`.
- **자동화 범위의 한계:** EMAIL_* 실제 SMTP 계정, HF 모델 접근 토큰, 외부 VLLM API 키는 자동 생성하지 않는다. `docker compose config` 성공이 전체 서비스 실행/이메일 인증/RAG 성공을 보장하지 않는다.
- ZIP 3개 파일 무결성 검증. PowerShell 5.1 문법에 맞춰 기본 타입 생성부를 정리했으나 **실제 Windows PC에서의 실행은 아직 미검증**. Docker Engine 접속 불가 상태도 별도로 해결해야 한다.
- 사용자 작업 대상: 이미 복제한 공식 소스에만 적용하며 IEEE 원본, 공식 Train/Test 자료, 현재 평가·체크포인트에는 변화 없음.


## 2026-12-03 · Windows Compose 메뉴 3 실제 통과

**근거:** 사용자가 전달한 Compose 구성검사 로그(95줄). 비밀값/로컬 계정 경로는 저장하지 않음.

- GENIE.AI 소스 루트에서 `.env` 파일이 확인되고 `docker compose config --quiet`가 끝까지 완료되며 마지막 메시지 `[OK] Compose syntax parsed. NO containers started. Model/API still unverified.` 확인.
- 로그 전반의 WARN: Swarm 전용 `deploy.placement`, `deploy.mode`, `ports[].mode=host` 무시 및 `restart` 대 `deploy.restart_policy` 차이. **문법 검사 실패가 아닌 경고**. 실제 단일 호스트 컨테이너 기동·실서비스 정상 동작 증거는 아님.
- 예전에 Docker Engine 미연결 이력이 있으므로 `docker version`에서 Server 섹션/엔진 정상 연결을 다시 확인해야 함. `docker compose config`는 Docker Engine 연결 없이 성공할 수 있음.
- **비밀값 유의:** 이전 자동 생성기 실행 결과 `Existing .env detected / Exit code 3`였으므로 기존 `.env`의 기본 비밀번호/빈 시크릿 여부가 남아 있음. 유효성 확인 및 백업 없이 전체 실행 권고하지 않음. 내용을 업로드/공개하지 말 것.
- 공식 [Docker Compose 설치 절차](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/)에서 core만 실행하는 명령은 `docker compose up -d`. OPEA/`gpu-models` 프로필을 선택하지 않으면 대형 모델 컨테이너가 추가되지 않음. 단, 34.5GiB 디스크 여유를 고려해 이미지 다운로드 전에 공간과 엔진 준비 확인 필요.
- **현재 판정:** Docker 설정 문법 검사 통과 / 컨테이너 및 UI·API·RAG 미검증 / 공식 IEEE Test 성적과 무관.


## 2026-12-03 · GENIE.AI Windows 이미지 다운로드 실제 진행 증거 (사용자 로그)

- 사용자 로그에 `docker version`의 Docker Desktop **Server 4.101.0**, Docker Engine **29.10.1 linux/amd64**, `desktop-linux` context가 확인됨. **이전 Docker Engine 미연결 문제 해소**.
- `GENIE_AI_SOURCE`에서 `docker compose config --quiet`를 실행해 Swarm 전용 옵션 경고만 출력. 파싱 오류 없음.
- 같은 루트에서 `docker compose up -d`를 시작했고 마지막 관찰 시점 `[+] up 69/89` 단계로 이미지 다운로드가 진행 중. `kong:3.9.3`, `arangodb:3.12.14`, `keycloak:26.8.2`, `otel collector` 등 **Pulled** 표시가 있으며 `genie-ai-backend:main`, `genie-ai-frontend:main`, DB 등은 **Pulling**. 첨부 로그 244행에서 끝나고 쉘 프롬프트/최종 성공/최종 오류가 없으므로 **실행 완료 또는 UI·API 정상 동작으로 기록하면 안 됨**.
- 과거 디스크 여유 **34.5GiB**였으므로 모델 이미지/대형 서비스 추가 다운로드 전 공간 확인 필요. 진행 중 `docker compose up -d` **중복 시작 금지**.
- 다음 점검: 기존 명령 완료/최종 오류 확인 → 별도 PowerShell에서 `docker ps -a --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"`, `docker system df`, `Get-PSDrive C` 확인. 오류가 있으면 이미지 pull/port/health별로 분리 진단. 별도 `--profile gpu-models` 실행 금지.
- 이전에 자동 생성기가 `Existing .env`를 보고 중단했으므로 **비밀번호 초기값/강도 확인은 별도 미해결**. 공개 접근 차단 및 비밀파일 비공개 원칙 유지.
- 공식 Train·Test 코드 성능과 GENIE.AI Docker 이미지 다운로드는 독립된 성과.


## 2026-12-03 · GENIE.AI Windows 실제 `docker compose up -d` 실패 원인 분리 필요

**근거:** 사용자 Docker/PowerShell 로그. 첨부된 출력 중 민감한 환경값은 기록하지 않음.

- `dependency failed to start: container genie_ai_source-postgres-1 is unhealthy` 오류가 발생함.
- `docker ps -a`: `postgres` **Exited (1)**, `redis-cache` **Exited (1)**, `keycloak` **Exited (2)**, `postgres-init` **Up**. `frontend`와 `clamav`는 **Up (healthy)**. `backend`, `nginx`, `kong`, `db-migrations` 등은 **Created** 상태로 아직 기동하지 않음. `docker compose ps`는 종료 컨테이너를 기본적으로 모두 보여주지 않을 수 있음.
- 이미지 17개 총 **7.617GB**, 컨테이너 23개 중 활성 3개로 보고됨. 디스크의 **현재 여유 공간은 아직 미확인**. `Get-PSDrive Cdocker compose ps`는 PowerShell 두 명령을 한 줄로 붙인 문법 실수이며 시스템 오류 아님.
- Swarm 경고는 Compose 구성 파싱 과정에서 발생하는 별도 경고로, PostgreSQL 종료 사유를 증명하지 않음.
- **원인 미확정:** DB 초기화/권한/유효하지 않은 필수 환경변수, 캐시 비밀번호 누락, Docker 디스크·메모리 등 가능성. 로그 없이는 하나로 단정 금지. 기존 `.env`가 실제 시크릿으로 채워졌는지도 미검증.
- 다음 비파괴 진단(기존 GENIE_AI_SOURCE 루트에서 또는 컨테이너명으로): 
  `docker logs --tail 80 genie_ai_source-postgres-1`, `docker logs --tail 80 genie_ai_source-postgres-init-1`, `docker logs --tail 80 genie_ai_source-redis-cache-1`, `docker logs --tail 80 genie_ai_source-keycloak-1`, `Get-PSDrive -Name C`.
- **절대 우선 실행하지 말 것:** `docker compose down -v`/볼륨 삭제, `docker system prune --volumes`, `.env` 삭제·재생성, 반복 `docker compose up -d`, `--profile opea`/GPU 서비스 실행.
- 에러 로그에는 비밀번호·토큰·개인 식별정보가 포함될 수 있어 공유 전 가리도록 안내. 진단 이후 상태에 따라 가장 좁은 범위만 고쳐 다시 시작.
- 근거: [공식 Compose 문제 해결 문서](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/), [공식 개발자 빠른 시작](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/quickstart-developer/).


## 2026-12-03 · GENIE.AI 컨테이너 실패 원인 확정 및 .env 비파괴 복구 도구

사용자 실제 Docker 로그:
- `postgres`: `Database is uninitialized and superuser password is not specified` → **`POSTGRES_PASSWORD` 공란**.
- `redis-cache`: `requirepass` 인수 누락 → **`TRANSLATION_CACHE_PASSWORD`가 빈 값으로 전달**.
- `keycloak`: `bootstrap-admin-username available only when bootstrap admin password is set` → **`KEYCLOAK_ADMIN_PASSWORD` 누락으로 KC 부트스트랩 비밀번호 공란**.
- `postgres-init`: `PostgreSQL not ready after 30 attempts`는 DB 시작 실패에 연쇄된 현상.
- C 드라이브 여유 **36.44GB**. 디스크 부족이 현재 로그의 직접 원인이라는 증거는 없음.
- 공식 GENIE.AI 설치 문서도 `docker compose config`는 공란 비밀번호를 오류로 감지하지 않고, 실제 컨테이너 시작 시 비로소 실패한다고 명시함: https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/install-guide/

**복구안:** 별도 다운로드 키트 `GENIE_AI_Repair_Env_Windows_20261203.zip`에는 `REPAIR_GENIE_ENV.cmd`와 `.ps1` 및 한국어 가이드가 들어 있음. 기존 루트 `.env`가 있을 때에만 실행. 우선 Git 작업폴더 밖의 `GENIE_PRIVATE_BACKUPS_DO_NOT_SHARE`에 백업을 만들고, 내부 서비스용 10개 필수 키 중 **누락·공란·알려진 예시값**만 CSPRNG의 서로 다른 임의 값으로 채움. 기존 비어 있지 않은 실사용 값은 보존. `.env`/백업은 업로드·Git에 추가 금지.
- 복구 키트 자체는 **Windows PowerShell 5.1 실기기 테스트를 아직 못 했으며** ZIP 구조·파일 무결성만 검사함. Windows에서 실행 실패 시 비밀값을 가린 메시지만 확인.
- Docker를 자동으로 실행하거나 볼륨을 지우지 않음. 적용 순서: `docker compose stop`(볼륨 보존) → 새 도구 더블클릭 → `docker compose config --quiet` → `docker compose up -d` → `docker compose ps -a`. 기존 DB가 이미 초기화된 운영 환경에서 비밀번호를 바꾸는 데 사용하면 안 되며 이 PC는 새 설치 평가용.
- **`docker compose down -v`/볼륨 삭제/전체 `.env` 재생성 금지.** SMTP와 외부 모델 API 토큰은 자동 설정 대상이 아니며, 실제 서비스/인증/RAG 성공은 아직 미검증.


## 2026-12-03 · DB/Redis/Keycloak 복구 후 Kong 재시작

**사용자가 제출한 로컬 Docker Compose 실행·컨테이너 상태 로그에 기반. 실제 실행을 내가 대신 수행한 것은 아님.**

- `docker compose up -d`에 `[+] up 23/23` 출력 뒤 `dependency failed to start: container genie_ai_source-kong-1 is unhealthy` 오류가 발생. 따라서 전체 서비스 완료가 아니다.
- 이전 비밀번호 장애 3개는 **실제 복구**: `postgres`, `redis-cache`, `keycloak` 모두 `Up (healthy)`; `postgres-init` 및 `kong-migrations`는 `Exited (0)` (초기화 작업 정상 종료의 가능성이 높음). `frontend`도 `Up (healthy)`.
- `kong`는 `Restarting (1)`이며 `kong-config`, `nginx`, `backend`는 `Created`. Kong 재시작의 실제 내부 오류는 **아직 미확인**.
- `arango-vector-db`는 `Up (health: starting)`. 아직 `unhealthy`나 `Exited`가 아니므로 ArangoDB 실패를 단정하지 않음. `keycloak-config`도 `Up (health: starting)`.
- **다음 비파괴 진단**: `docker logs --tail 80 genie_ai_source-kong-1`, `docker logs --tail 50 genie_ai_source-arango-vector-db-1`, `docker inspect --format '{{.State.Health.Status}}' genie_ai_source-arango-vector-db-1`. 민감한 토큰·키·비밀번호 포함 여부 확인 후 공유.
- `docker compose up -d` 반복, `down -v`, 캐시·DB 볼륨 초기화, `.env` 재생성 금지. 동일 비밀번호를 추측하여 덮어쓰지 말 것.
- 공식 [단일 호스트 Compose](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/)에 따르면 `kong-migrations` 종료 후 Kong 본체가 healthy 되어야 `kong-config`가 라우트를 설정한다. 로그 원인 진단 후 필요한 서비스만 재생성/재시작.
- 추가 보안 점검: `arango-vector-db`가 `0.0.0.0:8529`로 호스트 전 인터페이스에 노출된 로그가 있음. 로컬 실험은 방화벽·포트 바인딩을 검토하고 외부 네트워크 접근을 허용하지 말 것.
- v7 공식 Train/Test 점수 및 GENIE.AI RAG 동작은 여전히 미검증.


## 2026-12-03 · Kong 재시작의 실제 원인 확인: Nginx 버퍼 설정이 boolean `true`

**근거:** 사용자가 제출한 Kong `docker logs --tail 80`와 ArangoDB 로그.
- Kong `init_by_lua error ... nginx_http_proxy_buffers is not a string: 'true'`, `nginx_http_proxy_max_temp_file_size is not a string: 'true'`, `nginx_http_proxy_buffer_size is not a string: 'true'`; Kong 3.9.3 반복 `Restarting (1)`을 설명하는 **잘못된 문자열/값 형식**으로 판정. 실제 값이 `.env` 또는 Compose 어디에서 공급되는지는 추적 전. 로그의 일반 `user directive` 경고는 근본 원인 아님.
- ArangoDB: `Initializing root user`, `server will now shut down due to upgrade, database initialization or admin restoration`, `Initializing database`은 초기 부팅 시퀀스를 보여줌. 이 짧은 로그만으로 실패를 단정하지 않고 별도로 `docker inspect --format '{{.State.Health.Status}}' genie_ai_source-arango-vector-db-1` 확인.
- 공식 문서: [Kong Nginx directives](https://developer.konghq.com/gateway/nginx-directives/); [GENIE.AI 버퍼 설정](https://genie-ai-7e342b.opensource.unicc.org/docs/operate/okf-large-repositories/)에서는 `KONG_NGINX_HTTP_PROXY_BUFFER_SIZE=1m`, `KONG_NGINX_HTTP_PROXY_BUFFERS=8 1m`, `KONG_NGINX_HTTP_PROXY_MAX_TEMP_FILE_SIZE=0` 같은 **문자열 형식 값**을 안내.
- **예정 최소 수정:** 원본 `docker-compose.yaml`·비밀값 파일 `.env`·볼륨을 건드리지 않고, 기존 `docker-compose.override.yaml`이 없는지 확인한 뒤 *Kong 서비스에만* 위 세 환경변수를 문자열로 덮어쓰기. Docker Compose의 병합 결과에서 이 세 항목만 선택 출력하여 비밀값 노출 방지. 이미 존재하는 override는 덮어쓰지 않고 검토.
- 변경 적용 시 `docker compose up -d --no-deps --force-recreate kong`, `docker inspect --format '{{.State.Health.Status}}' genie_ai_source-kong-1`, `docker logs --tail 40 genie_ai_source-kong-1`; 실제 실행 성공 여부는 다음 사용자 결과를 기다려 확인.
- 전체 서비스 재기동·RAG 검증은 Kong 정상화 및 ArangoDB health 확인 후. 이번 로그만으로 실제 웹·RAG 정상 작동을 주장하지 않는다.


## 2026-12-03 · Kong 단독 재생성 후 부팅 정상화 확인
- 사용자가 공식 GENIE.AI 소스 루트에 **`docker-compose.override.yaml`**을 추가해 Kong에만 세 개의 환경변수를 문자열로 지정함: `KONG_NGINX_HTTP_PROXY_BUFFER_SIZE="1m"`, `KONG_NGINX_HTTP_PROXY_BUFFERS="8 1m"`, `KONG_NGINX_HTTP_PROXY_MAX_TEMP_FILE_SIZE="0"`. `docker compose config --format json`에서 세 값 확인됨.
- `docker compose up -d --no-deps --force-recreate kong` → `[+] up 1/1`, `Container genie_ai_source-kong-1 Started` 확인. `docker ps`에서는 실행 2초 후 **Up (health: starting)**.
- 같은 시점 `docker logs --tail 30 genie_ai_source-kong-1`: `services` core cache preload 완료, worker #0~#13 ready / event broker 연결. 기존 `nginx_http_proxy_* is not a string: 'true'` 오류가 **새 로그에는 보이지 않음**.
- **아직 미검증:** Kong 최종 `healthy` 판정, ArangoDB 최종 `healthy`, `kong-config`, `backend`, `nginx` 기동, 웹 UI/인증/RAG. 실행 후 2초 출력만으로 완전 복구 주장 금지.
- 다음은 비파괴로 `docker inspect --format '{{.State.Health.Status}}' genie_ai_source-kong-1` 및 ArangoDB, `docker ps -a --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"` 확인. **두 선행 서비스 healthy 이후**, 이미 실행 중인 `docker compose up -d`가 없을 때만 프로젝트 루트에서 `docker compose up -d`. 서비스 의존 실패 시 로그를 먼저 수집.
- 웹 접속 포트는 `docker compose ps`의 실제 Nginx `Ports` 바인딩을 보고 안내. 원본 데이터/비밀값/볼륨은 건드리지 않음.
- 보안 유의: 기존 ArangoDB 8529 외부 인터페이스 노출 확인. 실제 서비스 준비 중 Windows 방화벽 및 localhost 전용 바인딩 검토.
- IEEE v7 공식 Train/Test 지표와 GENIE.AI Docker 구동은 별개의 성과.


## 2026-12-03 · Windows GENIE.AI 핵심 DB/Gateway 정상화 후 Keycloak 설정 서비스 미통과

- 사용자 로그에서 `docker inspect` 결과: `genie_ai_source-kong-1` = **healthy**, `genie_ai_source-arango-vector-db-1` = **healthy**. 이전 Kong 문자열 타입 장애의 해결이 최종 health 결과로도 확인됨.
- `docker compose up -d`의 컨테이너 상태: `redis-cache`, `frontend`, `arango-vector-db`, `keycloak`, `postgres` = **healthy**; `kong` = **Running**; `postgres-init` Started, `db-migrations` Exited (종료 코드 미표시), `keycloak-config` **Error**.
- 마지막 **확정된 장애**: `dependency failed to start: container genie_ai_source-keycloak-config-1 is unhealthy`. 따라서 `kong-config`, `nginx`, `document-repository`, `backend` 의존 서비스가 시작하지 못했고 웹 UI/인증/RAG가 사용 가능하다고 선언할 수 없음.
- 첫 시작 시 발생할 수 있는 Keycloak realm import 오류, 인증·환경변수 불일치, 초기화 시간 초과 중 실제 원인 미확정. 오류 내용은 **`keycloak-config` 컨테이너 로그를 먼저 조회해야만 판정 가능**.
- 다음 비파괴 진단: `docker logs --tail 100 genie_ai_source-keycloak-config-1` 및 `docker inspect --format '{{json .State.Health}}' genie_ai_source-keycloak-config-1`. 로그에서 비밀번호, 토큰, 개인 계정 정보 등은 지운 뒤 공유. `docker logs --tail 40 genie_ai_source-keycloak-1`은 보충 단서.
- **금지:** `docker compose down -v`, Postgres/Keycloak 볼륨 삭제, `.env` 재생성, 추측만으로 관리자 비밀번호 변경, 독립적 문제로 전체 재설치. 공식 가이드의 일반 오류 복구 제안도 현재 원인 검증과 백업 없이 적용 금지.
- 참조 [GENIE.AI Docker Compose Setup](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/), [Keycloak Admin Guide](https://genie-ai-7e342b.opensource.unicc.org/docs/configure/keycloak-admin-guide/).
- 이 결과는 GENIE.AI 설치 검증이며 IEEE 공식 Train 9 / Test 600의 정확도·답변 재현 성과와 무관.


## 2026-12-03 · Keycloak realm 초기화 실패 원인: EMAIL_FROM null
- 사용자가 전달한 `docker logs --tail 100 genie_ai_source-keycloak-config-1`: Spring Boot config tool starts successfully, Keycloak version 26.8.2 API 연결 성공, `genie-realm.yaml` import 때 `Cannot create realm 'genie': HTTP 400 Bad Request ... Invalid sender address 'null'`가 반복 발생(로그에 attempt 4/10, 5/10). `docker inspect ... .State.Health`는 그 시점 `starting`, health probes ExitCode 1 지속.
- **원인 확정:** Keycloak realm의 SMTP `from` 발신자 값이 null/유효하지 않아 realm 생성 400. 현재 시점에는 Keycloak 서버 자체·DB 인증 장애가 아님.
- 공식 GENIE.AI 환경변수 문서 [Environment variables](https://genie-ai-7e342b.opensource.unicc.org/docs/reference/env-vars/)에 `EMAIL_FROM` 항목 명시. 공식 배포 가이드 [Deployer Quickstart](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/quickstart-deployer/)에 SMTP 미구성 시 `KEYCLOAK_VERIFY_EMAIL=false` 지시. Ansible README는 realm `smtpServer` 블록이 항상 포함되므로 `EMAIL_FROM`이 빈 경우 import 단계에서 실패한다고 명시.
- **로컬 전용 보수적 복구:** `GENIE_AI_SOURCE/.env` 백업을 repo **밖의** 설치 도구 폴더에 저장 → 파일의 `EMAIL_FROM`을 유효한 형식의 발신자 메일(예: `noreply@example.com`, 테스트용이며 실제 발송 불가)로 설정 → 실제 SMTP가 없다면 `KEYCLOAK_VERIFY_EMAIL=false` 설정. 실메일 없이 암호 재설정 기능을 사용하지 않을 경우 `KEYCLOAK_RESET_PASSWORD=false`도 권장. 중복 활성 변수 정의에 유의. 비밀번호·토큰 원본 업로드 금지.
- `docker compose config`에서 `services.keycloak-config.environment`의 `EMAIL_FROM` 또는 해당 변수 전달 경로(템플릿 치환/설정)에만 선택적으로 유효값이 반영되는지 확인. **파일 전체 Compose JSON은 민감정보를 포함할 수 있어 출력·업로드 금지**.
- 변경 후 `docker compose up -d --no-deps --force-recreate keycloak-config`, 로그에서 realm import 성공을 확인. 그 후 필요 시 `docker compose up -d`로 종속 서비스 시작. 실제 성공·웹 접속/AI 답변은 아직 미확인.
- 도메인 `example.com`은 실제 이메일 발신 수단이 아니므로 **로컬 테스트에만 사용**, 실서비스에서는 소유한 발신주소·SMTP 제공자 연결 및 이메일 검증 다시 활성화 필요. `down -v`/볼륨 초기화/다른 정상 DB 시크릿 수정 금지.


## 2026-12-03 · EMAIL_FROM 설정 변경 이후에도 keycloak-config unhealthy
**근거:** 사용자가 붙여 넣은 Windows 로그 `docker compose up -d --no-deps --force-recreate keycloak-config` 및 후속 `docker compose up -d`.

- 새 `keycloak-config` 컨테이너는 `[+] up 1/1 Started` 확인. 사용자가 출력한 **그 직후의 짧은** `docker logs --tail 40`에는 `Attempt 1/10`, `Started KeycloakConfigApplication`, `Importing file 'file:/config/genie-realm.yaml'`까지만 있고 최종 결과는 없음.
- 그 후 `docker compose up -d`는 `[+] up 23/23` 과정에서 `dependency failed to start: container genie_ai_source-keycloak-config-1 is unhealthy`로 종료. **발신자 null 에러가 재발했는지 여부는 이 로그에 없음**. 이전 `EMAIL_FROM` 수정이 실제 realm 템플릿에 반영됐다는 증거도 없음.
- `kong`, `arango-vector-db`, `postgres`, `redis-cache`, `keycloak`, `frontend`는 건강한 상태. `kong-config`·`nginx`는 Started이지만 health/route/HTTP 응답 미검증; `backend`, `document-repository`는 Keycloak 설정 의존성으로 기동하지 못함.
- **다음 비파괴 판별**: 최신 `docker logs --tail 400 genie_ai_source-keycloak-config-1`에서 ERROR/Invalid sender/HTTP 400/realm import/status 부분만 필터. 정확한 에러가 여전히 sender null이면 `.env`의 `EMAIL_FROM` **활성 줄 수와 유효성**, Docker Compose가 `keycloak-config`에 제공한 값의 유무, `configs/keycloak/genie-realm.yaml` 템플릿 치환 경로를 확인. SMTP가 없는 로컬 전용 설정 `KEYCLOAK_VERIFY_EMAIL=false`의 적용 여부도 확인. 실제 값/secret은 공개 로그에 포함하지 말 것.
- 서버 재실행, 볼륨 재설정, `.env` 삭제 금지. 다음 원인이 확인될 때까진 추측으로 추가 값을 바꾸지 않는다.
- 참조 [공식 env reference](https://genie-ai-7e342b.opensource.unicc.org/docs/reference/env-vars/), [공식 quickstart](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/quickstart-deployer/). 공식 문서는 `EMAIL_FROM`을 Keycloak realm SMTP 발신 주소로 지정함.


## 2026-12-03 · Keycloak realm 모바일 클라이언트 placeholder 400 에러
**근거:** 사용자의 PowerShell `docker logs --tail 500 genie_ai_source-keycloak-config-1` 필터 결과(2026-12-03 00:46–00:47 UTC).

- 이전 `EMAIL_FROM` 누락으로 발생한 `Invalid sender address 'null'` 오류는 최신 로그에는 나타나지 않으며, Keycloak realm 초기화가 *모바일 client 생성 단계*로 진행됨.
- `Attempt 2/10`부터 `Attempt 5/10`까지 동일 오류 반복: `Cannot create client 'genie-mobile-<institution>' in realm 'genie': Create method returned status Bad Request (Code: 400); expected status: Created (201). Error: invalid_input`.
- GENIE.AI 공식 [Environment variables](https://genie-ai-7e342b.opensource.unicc.org/docs/reference/env-vars/) 및 [Installation Guide](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/install-guide/)가 `KC_MOBILE_CLIENT_ID=genie-mobile-<institution>`, `KC_MOBILE_REDIRECT_SCHEME=com.<institution>.genieai`를 실제 조직별 값으로 치환할 예시로 문서화함.
- **유력 원인:** 위 기본 placeholder가 런타임 Keycloak 클라이언트 ID에 그대로 포함됨. `invalid_input`은 Keycloak에서 client 생성 거부. 실제 설정 전달 경로 `keycloak-config` 환경/템플릿 구성은 재생성 후 확인 필요; 완전한 해결로 보고하지 않음.
- **로컬 테스트 변경 제안:** `.env`를 작업 폴더 외부에 백업 후 `KC_MOBILE_CLIENT_ID=genie-mobile-local`, `KC_MOBILE_REDIRECT_SCHEME=com.local.genieai`로 지정. 기존 활성 정의가 있다면 중복 없이 치환. `docker compose config --format json` 중 `services.keycloak-config.environment` 두 변수만 선택적으로 확인(전체 config는 비밀값 노출 가능).
- 이후 **keycloak-config만** `docker compose up -d --no-deps --force-recreate keycloak-config`, `docker logs --tail 60 genie_ai_source-keycloak-config-1`로 검사. 정상 완료 후에만 전체 의존 서비스 `docker compose up -d` 및 웹 접근 검증. 보안상 DB/Kong 볼륨 삭제·전체 재설치·secret 재발급 금지.
- 현재까지 PostgreSQL, Redis, Kong, ArangoDB, Keycloak 본체 = healthy; `keycloak-config` 실패로 Backend 기동 미확인. 공식 IEEE Test 점수와 무관.


## 2026-12-03 · 모바일 클라이언트 설정 변경 후 첫 인증 초기화 로그
- 사용자 최신 `docker logs --tail 70 genie_ai_source-keycloak-config-1`는 `Attempt 1/10: Running Keycloak realm configuration...`, `Starting KeycloakConfigApplication v6.5.0`, `No active profile set`까지만 포함. **아직 Import 결과, 성공·실패, health 결과 없음**.
- 이 로그만으로 이전 `genie-mobile-<institution>` invalid_input 해결 여부를 주장하지 않음. 새 구성 반영 후 인증 초기화가 시작된 것이 확인된 전부.
- 비파괴 후속 검사: `docker ps -a --filter "name=genie_ai_source-keycloak-config-1" --format "table {{.Names}}\t{{.Status}}"`, `docker logs --tail 100 genie_ai_source-keycloak-config-1`. 새 로그의 최초 ERROR 또는 성공 종료를 기준으로 판단하며 `.env`/DB/Compose 수정이나 `docker compose up -d` 중복 호출은 보류.


## 2026-12-03 · Keycloak realm 구성 성공 및 healthy 확인
**근거:** 사용자 PowerShell 출력의 `docker ps -a --filter "name=genie_ai_source-keycloak-config-1"` 및 `docker logs --tail 100 genie_ai_source-keycloak-config-1`.
- `genie_ai_source-keycloak-config-1`: **Up 2 minutes (healthy)**.
- 최근 로그: `Importing file 'file:/config/genie-realm.yaml'`, `Server info available. Using version: 26.8.2`, `keycloak-config-cli ran in 00:04.281`, `User profile unmanagedAttributePolicy=ADMIN_EDIT applied + verified`, `Granted okf wildcard scope ...`, 마지막에 **`Keycloak realm configured successfully. Keeping container alive for healthcheck...`**.
- 따라서 이전의 SMTP `Invalid sender address 'null'` 및 모바일 client `genie-mobile-<institution>` invalid_input으로 중단되던 인증 초기화 단계 **실제 통과**. 이것은 사용자 제공 로그로 검증된 성과이며 전체 웹/AI 작동을 의미하지는 않음. 사용자·계정 UUID는 기록하지 않음.
- 현재까지 PostgreSQL·Redis·ArangoDB·Kong·Keycloak·Keycloak-config에서 건강 확인 이력 있음. 단, 시간 경과에 따른 현재 상태는 다시 확인 필요.
- **다음 단계:** 현재 소스 폴더에서 `docker compose up -d`를 한 번 수행(동일 작업 실행 중 중복 금지), 종료 결과 확인 후 `docker compose ps -a` 또는 `docker ps -a --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"`로 `backend`, `document-repository`, `nginx`, `kong-config`, `db-migrations` 상태 확인. `nginx` 호스트 바인딩 포트에 따라 로컬 HTTPS 접속을 점검하되 **UI 실접속은 미검증**.
- 유지할 조건: `.env` 비공개, 로컬 테스트 SMTP 가상 주소/이메일 인증 비활성은 배포 금지, `docker compose down -v`·볼륨 삭제 금지, 불필요한 대형 모델 프로필 가동 금지. ArangoDB `0.0.0.0:8529` 노출을 추후 localhost로 축소.
- IEEE 공식 Train 9 / Test 600 성능과 무관.


## 2026-12-03 · GENIE.AI 핵심 서비스 기동 및 건강 상태 최종 확인

**실측 근거:** 사용자 Windows PowerShell `docker compose up -d` 성공 결과 및 `docker ps -a --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"`.

- 컨테이너 실제 `healthy`: `backend`, `frontend`, `document-repository`, `keycloak-config`, `keycloak`, `kong`, `postgres`, `redis-cache`, `arango-vector-db`, `nginx`, `victorialogs`, `clamav`. `otel-collector`는 `Up` (health 속성 미표시).
- 초기화·마이그레이션 작업은 `Exited (0)`: `db-migrations`, `kong-migrations`, `postgres-init`, `kong-config`, `arango-vector-db-init`, `backend-init`, `document-repository-init`, `otel-collector-init`, `secrets-ssl-init`, `victorialogs-init`. 정상적으로 작업을 완료하고 종료한 one-shot 컨테이너임.
- 로컬 리버스프록시 `nginx` 호스트 포트 매핑: `0.0.0.0:80->8080/tcp`, `0.0.0.0:443->8443/tcp`. 따라서 사용자의 같은 Windows PC 브라우저에서 `https://localhost` 또는 `http://localhost` 접근 시도 안내. 실제 HTTP 응답·로그인 UI 육안 확인·로그인·AI 추론은 **아직 미검증**, 정상 실행과 기능 완성을 혼동하지 않는다.
- 보안: `arango-vector-db` 호스트 포트 `0.0.0.0:8529` 및 nginx `0.0.0.0:80,443`는 로컬 루프백뿐 아니라 외부 인터페이스에 바인딩되어 있음. 로컬 실험용에서는 방화벽 또는 localhost 바인딩으로 제한 필요. 이전 `.env` 로컬 테스트용 이메일 placeholder는 운영 구성으로 재사용 금지. 자체서명 인증서가 나타날 수 있으며 도메인 일치 여부 확인.
- 설치 경험의 마찰: `.env` 비밀번호/메일 발신/모바일 ID 예시값, Kong Nginx 버퍼 문자열 타입 등으로 사용자 부담이 컸음. 차후 Windows 사전 점검·안전한 초기화 키트에서 이러한 알려진 필수 설정을 **컨테이너 실행 전에 검증**하는 개선 과제로 기록.
- GENIE.AI 웹·DB 구성 성공은 IEEE v7 공식 Train 9 / Test 600의 101+ 근거 재현 성과를 뜻하지 않음. 해당 평가는 별도 진행.


## 2026-12-03 · GENIE.AI 웹 가입 시 SMTP 미구성으로 이메일 검증 차단
- 사용자 제공 GENIE.AI/Keycloak 브라우저 화면: `We are sorry... Failed to send email, please try again later.`. 사용자가 여러 계정으로 가입을 시도했으나 모두 같은 지점에서 차단.
- **진단:** 로그인·가입 이메일 발송 실패 메시지. `noreply@example.com` 로컬 형식용 `EMAIL_FROM`만 설정했고 실 SMTP가 없으므로 Verify Email required action이 있으면 메일 발송이 불가능함. 이전에 `KEYCLOAK_VERIFY_EMAIL=false`를 `.env`에 작성했더라도 **라이브 genie realm이 실제로 Off인지/기존 사용자에게 Required action이 남았는지 검증하지 않음**. SMTP가 근본 해결이라기보다 로컬 평가에는 불필요한 기능.
- 공식 [GENIE.AI Quickstart Deployer](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/quickstart-deployer/)는 SMTP 미설정이면 `KEYCLOAK_VERIFY_EMAIL=false` 또는 관리자로 `emailVerified=true` 설정을 명시. 기본 앱 사용자는 이미 프로비저닝된 `genie-admin` / `GENIE_ADMIN_PASSWORD`; 등록(registration) 불필요. Keycloak master admin은 `admin` / `KEYCLOAK_ADMIN_PASSWORD` 별개.
- 로컬 시험에 가장 짧은 UI 복구: `https://localhost/auth/admin/`에서 master admin 로그인 → `genie` realm 선택 → Realm settings → Login → **Verify email Off** 저장. 기존 가입한 테스트 계정은 Users → Details → **Email verified On** 및 사용자별 **Required user actions에서 Verify Email 제거**. 이후 `https://localhost`에서 **Sign in**으로 `genie-admin` 로그인; 등록은 반복하지 않음.
- 운영 환경에서 이메일 검증 Off는 권장하지 않으며 실제 SMTP·발신자 검증 복구 후 재활성화할 것. 기존 비밀번호/DB 볼륨/Compose 설정 유지; SMTP를 위해 외부 이메일·Gmail 연결 요구하지 않음.
- 웹이 렌더링된 것은 사용자 화면으로 확인됐으나 **로그인 성공, GENIE.AI RAG 파이프라인, IEEE Train/Test 성능은 아직 미검증**.
- [Keycloak Admin Guide](https://genie-ai-7e342b.opensource.unicc.org/docs/configure/keycloak-admin-guide/).

## 2026-12-03 · 사용자 관리자 로그인 실패 보고 — 계정 영역 및 비밀번호 저장 상태 확인
- 로컬 HTTPS 웹 페이지와 이메일 발송 실패 화면 확인 이후 사용자가 **'관리자 계정 로그인이 안 된다'**고 보고. 어느 로그인 화면인지/오류 메시지/입력한 사용자명은 아직 알 수 없음. 로그인 실패 자체 외 원인은 미확정.
- 공식 [GENIE.AI Docker Swarm Setup](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-swarm-setup/), [Compose Setup](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/): `https://localhost/auth/admin/`에서 master realm **admin** / `KEYCLOAK_ADMIN_PASSWORD`, `https://localhost/`의 GENIE 앱 로그인은 genie realm **genie-admin** / `GENIE_ADMIN_PASSWORD`. 두 계정과 비밀번호는 별개.
- 사용자가 `.env`를 여러 번 수정한 이력(필수 암호, EMAIL_FROM, 모바일 클라이언트 ID)이 있으므로, 서버 최초 부트스트랩 이후 비밀번호가 변경된 경우 **파일의 현재 값 ≠ 기존 저장 비밀번호**일 수 있음. 다만 구체적 불일치는 아직 입증되지 않음.
- 최소 비파괴 진단: 브라우저 시크릿 모드에서 정확한 관리자 URL + username `admin` + 로컬 `.env`의 `KEYCLOAK_ADMIN_PASSWORD`로 시도. 앱 관리자 계정과 혼동하지 않기. 사용자에게 비밀번호/토큰 공유 요구하지 않음. 실패한다면 대상 페이지와 오류문구(credential 값 제외)를 확인 후 서버 저장 credential 복구 접근. `down -v`, DB/realm 삭제 금지.
- 웹 로그인 성공 및 IEEE Train/Test 검증은 아직 미확인.


## 2026-12-03 · GENIE.AI 로컬 로그인 성공 사용자 확인
- 사용자 응답 "됐다": 직전 안내에 따라 SMTP 미구성으로 발생한 Keycloak 이메일 인증 차단을 우회하고 GENIE.AI 로그인에 **성공했다고 사용자 확인**. 로그인 방식/계정명/실제 스크린샷은 별도 확인하지 않았으므로 구체적 계정·인증 설정 경로를 확정 기재하지 않음.
- **증거 수준 구분:** GENIE.AI 웹 UI 접속 및 사용자 로그인 = 사용자 확인 완료. 문서 업로드, 검색·RAG, 모델 추론, 근거 표시, IEEE Train/Test 공식 성능 = 미검증.
- 안전 주의: 이메일 검증 Off와 가상 발신주소는 로컬 시험 전용이며 외부 배포 전에 실 SMTP와 검증 설정 필요. Docker 노출 포트(80, 443, ArangoDB 8529)의 로컬 접근 제한 검토 필요.
- 다음에는 추가 설치 지시보다 사용자가 실제 UI를 둘러본 뒤 필요 기능만 선별하여 IEEE 엔진과 비교.


## 2026-12-03 · GENIE.AI 로그인 및 메인 UI 실제 확인
- 사용자 제공 Windows 브라우저 캡처에서 GENIE.AI 메인 화면 로그인/접속이 실제로 확인됨: 상단 `Online`, 좌측 `Knowledge Areas` 목록 공란, 중앙 채팅 입력창 및 빠른 도움 카드, 우측 Related Documents/FAQ 패널.
- 8개 Quick Help 카드 `Apply for ID`, `Pay Taxes`, `Start Business`, `Healthcare`, `Education`, `Transport`, `Housing`, `Find Jobs` 모두 `Temporarily unavailable: the knowledge hierarchy could not be loaded, so this button's scope cannot be verified.` 오류. 좌측 Knowledge Areas도 항목 없음. 날씨 위젯 `Unable to retrieve weather data`. `Related Documents` 없음.
- **확정:** 사용자 인증 및 프런트 메인 화면 렌더링 성공. **미확정:** hierarchy API가 실패했는지, 서비스 카테고리 taxonomy가 단순히 비어 있는지, 문서 색인/RAG 및 모델 호출이 작동하는지. `Online`은 앱 UI의 서버 연결 표시일 뿐 RAG 기능 보증 아님.
- 공식 설치 가이드 Step 9에서는 프레임워크가 문서 수집 전 빈 상태임을 설명. 새 설치의 taxonomy 작성 경로는 `Admin Dashboard → Knowledge Hierarchy` (Category+Service), 문서 추가 경로는 `Admin Dashboard → Document Management`. https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/install-guide/
- 최초 시각 탐색에서는 상단 톱니바퀴/관리자 메뉴에서 Knowledge Hierarchy 탭으로 들어가, 목록이 빈 상태인지 API error인지 구분. 관리 화면이 정상이라면 시험용 Category 예: `Urban Planning`, Service 예: `Urban Greenery`를 생성할 수 있으나 프로젝트 실데이터 업로드 및 모델 시작은 미리 수행하지 않음. 오류가 있으면 백엔드 관련 API와 로그를 좁게 진단.
- core Compose는 웹·DB·인증·관리 앱에 필요한 서비스로, OPEA RAG stack과 gpu-models는 별도 프로필. 현재 GPU/모델 설치 실행·검증 없음. https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/
- 외부 노출 `0.0.0.0:8529` 및 앱 80/443 보안 제한 필요. 로컬 Keycloak 이메일 인증 비활성은 운영용이 아님.
- 이 관찰은 GENIE UI 자체의 기능 탐색이고 IEEE v7 공식 101+ answer candidates 목표에 대한 성과가 아님.


## 2026-12-03 · 계정 설정과 Admin Dashboard 경로 혼동 수정
- 사용자 제공 스크린샷은 GENIE.AI `Settings` 페이지로, Display(언어·테마·글꼴), Notifications, Account Management만 표시됨. 계정 유형은 `Standard Account`. 이 화면에는 `Knowledge Hierarchy`와 `Document Management`가 **없음**. 앞서 톱니바퀴를 눌러 관리자 메뉴로 가라고 안내한 것은 잘못이므로 정정함.
- 공식 [Admin Dashboard](https://genie-ai-7e342b.opensource.unicc.org/docs/frontend/admin-dashboard/)에 별도 페이지 `/admin`와 Knowledge Hierarchy, Document Management, System Health 등 관리자 탭이 기술되어 있음. [Quickstart User](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/quickstart-user/)는 admin role이 없으면 Administration 링크가 숨겨진다고 설명. 인증/권한 상세 부분은 상위 docs의 설명과 일부 구현 세부가 모순될 수 있으므로 URL 접근만으로 역할이 적절한지 단정하지 않음.
- 진단 우선순위: `https://localhost/admin`에 직접 접속하여 관리자 화면/권한 거부 여부 확인. `Standard Account`로는 관리자 권한이 없을 가능성이 크므로, 테스트 시 원래 설치 과정에서 provision된 `genie-admin` 계정(`GENIE_ADMIN_PASSWORD`는 비공개)을 사용. Keycloak 시스템 `admin` 계정과 혼동하지 말 것. 다른 계정에 admin role 부여는 꼭 필요한 경우에만 명시적으로 수행.
- **현재 상태:** Web UI 로그인·Settings 렌더링 확인, Knowledge Hierarchy 관리 UI 접근과 RAG 기능은 여전히 미검증.


## 2026-12-03 · Admin Dashboard system health API 조회 실패

- 사용자 제공 GENIE.AI 브라우저 `https://localhost/admin` 화면에서 Admin Dashboard 8개 탭 접근 및 렌더링 확인. 다만 상단 붉은 배너 `Failed to load system health data`, System Health `System health is unavailable right now.`, Resource Usage `Resource usage is unavailable right now.`, KPI 4개 수치 모두 대시 `—` 표시.
- Admin Dashboard UI가 렌더링된 것과 `/api/admin/system-health` 데이터 fetch 성공 및 관리자 API 인가 성공은 별도. 최근 일반 계정 Settings에는 `Standard Account` 표시가 있었으므로 **실제 관리자 Role/Access Token 검증 안 됨**. GENIE.AI 문서에는 admin router가 인증만 요구하고 tab 자체에 admin role gating이 없다는 설명도 있으므로 화면 노출만으로 권한 확인 금지.
- 공식 Admin Dashboard 문서: health tab의 서비스 현황은 `/api/admin/system-health`, analytics `/api/admin/analytics/overview`, 모니터링은 OTel/VictoriaMetrics 등을 사용. 현재 사용자 실행은 Compose core만, OPEA profile과 observability가 활성화되었는지 확인되지 않음. **오류 원인은 미확정**: (a) API 접근/역할 401/403, (b) 라우팅 404/502, (c) 일부 AI/관측 서비스 미구동으로 5xx/조회 불가 등 가능.
- 저부담 다음 검증: **Knowledge Hierarchy**, **Document Management** 각각 열어 UI/읽기 동작 확인 (데이터 생성·업로드는 보류). 두 탭 모두 오류라면 브라우저 DevTools Network에서 `/api/admin/system-health`의 HTTP status와 response만 확인해 원인 분리. 민감한 쿠키/Auth 헤더 및 전체 HAR 파일을 공유하지 않음. `Run Diagnostics` 등 상태 변화를 유발할 수 있는 작업은 지금 수행하지 않음.
- 하위 지식 분류/근거검색을 검증하기 전 OPEA/GPU profile을 추가 실행하지 않음; 일반 설치 core 건강과 검색 AI 작동은 다름. 이전 IEEE Train/Test 101+ 목표와 독립된 사용자 인터페이스 체험 결과.
- refs: https://genie-ai-7e342b.opensource.unicc.org/docs/frontend/admin-dashboard/ ; https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/


## 2026-12-03 · Knowledge Hierarchy 카테고리 저장 실패
- 사용자 제공 GENIE.AI `/admin` Knowledge Hierarchy 스크린샷: 상단 `Failed to save hierarchy item.` 붉은 오류 배너. `No categories found`, 우측 Add New Category / Create New Category 폼에는 `Name (English)=test`가 입력돼 있고 Translations for Display 선택/내용은 비어 있음. **저장 미완료**.
- 이전 System Health 또한 API 조회 실패. 원인 확정 금지: 저장 POST 응답 HTTP 상태(400/401/403/404/500)가 아직 없음. `test` 영문명 자체는 비어 있지 않음. 번역 필드의 필수 여부는 구현 확인 필요.
- 실제 [AdminDashboard](https://genie-ai-7e342b.opensource.unicc.org/docs/frontend/admin-dashboard/) 경로와 [frontend customization](https://genie-ai-7e342b.opensource.unicc.org/docs/configure/dashboard-customization/)에 따르면 `/admin` 클라이언트 라우트는 인증만으로 표시 가능하므로 **화면 노출은 쓰기 권한의 증명이 아님**. 이전 Settings 스크린샷에는 `Standard Account` 표시가 있었으나, 지금 로그인된 계정이 같은 계정인지 불명. [API 계약](https://genie-ai-7e342b.opensource.unicc.org/docs/reference/api-contracts/)에서 카테고리 POST `/api/service-categories/`는 인증 필요. 관리자 Role 문제는 가설 중 하나임.
- 다음 최소 진단: 현재 Standard Account이면 프로비저닝된 `genie-admin` 계정으로 로그인하여 재시도. 이미 관리자 계정이거나 재실패 시 브라우저 **F12 → Network → Fetch/XHR** 에서 `POST /api/service-categories/`의 HTTP **Status**와 응답 JSON의 `message/error`만 확인. Authorization 헤더, Cookie, JWT, 전체 HAR, `.env`는 절대 공유하지 않음.
- 이후: 400은 입력 페이로드 검증, 401/403은 인증/권한, 404는 Kong route, 500은 backend/ArangoDB 데이터 관련 로그로 좁혀 조치. DB 볼륨 초기화·`docker compose up -d` 반복·RAG 모델 대규모 추가 실행하지 않음.
- 현재까지 메인 앱 로그인/관리자 UI 렌더링은 확인했으나 **Knowledge Hierarchy CRUD, 지식 검색, AI 답변은 실패 또는 미검증**. IEEE Test 600 성과와 독립.


## 2026-12-03 · 모든 관리자/사용자 API가 HTTP 503, AUTH 서비스 연동 확인 필요
- 사용자 제공 브라우저 DevTools XHR/Console: `/api/me`, `/api/chat/folders`, `/api/admin/system-health`, `/api/service-categories/categories/detailed?locale=en`, `POST /api/service-categories` 등이 모두 **HTTP 503 Service Unavailable**. 응답 처리 로그에서 `Authentication service unavailable` 텍스트가 나옴.
- 이는 카테고리 필드값 검증(400)이나 일반 권한 부족(403)이 아니라 **공통 인증 인프라/백엔드 OIDC 검증 실패 가능성을 강하게 지지**. frontend UI, nginx, backend 컨테이너 healthy는 이 통신 경로의 정상 동작을 보장하지 않음.
- 공식 [Auth Error Display 이슈](https://opensource.unicc.org/un/itu/genie-ai/-/issues/567)는 Keycloak 미연결/OIDC lazy discovery 실패를 503 및 `Authentication service unavailable`로 표현한다고 설명. [Architecture](https://genie-ai-7e342b.opensource.unicc.org/docs/architecture/architecture/)는 백엔드가 JWT/JWKS를 검증한다고 명시.
- 공식 [Local development with self-signed certificates](https://genie-ai-7e342b.opensource.unicc.org/docs/configure/local-dev-self-signed/)에는 Docker 로컬 자체 서명 Nginx 인증서에 대해 Node.js Backend와 Document Repository가 `unable to verify the first certificate`를 발생시키는 경우가 기술돼 있음. `NODE_TLS_REJECT_UNAUTHORIZED`의 기본값은 `1`이며 Docker Compose가 Backend 및 Document Repository에 전달. **이번 로그는 아직 직접 수집하지 않았으므로 인증서가 원인이라는 것은 고확률 가설이지 확정이 아님**.
- **비파괴 확인:** `docker logs --since 10m genie_ai_source-backend-1 2>&1 | Select-String -Pattern 'certificate|TLS|JWKS|openid|discovery|Keycloak|fetch failed|ENOTFOUND|ECONN|AUTH_SERVICE_UNAVAILABLE' | Select-Object -Last 40`; `docker exec genie_ai_source-backend-1 printenv NODE_TLS_REJECT_UNAUTHORIZED`. 로그/변수 결과에 TLS cert 오류가 있으면 로컬 실험에서만 `.env` 백업 후 `NODE_TLS_REJECT_UNAUTHORIZED=0` 설정하여 `docker compose up -d --no-deps --force-recreate backend document-repository`로 두 서비스만 재생성. 브라우저 reload 후 `/api/me` HTTP 상태 재확인.
- **보안:** `NODE_TLS_REJECT_UNAUTHORIZED=0`은 Node.js 인증서 검증을 전부 끔. LAN/인터넷/운영에 사용 금지. 프로덕션은 신뢰 CA 체인과 기본값 `1`로 복귀. 현재 DB 8529 및 Nginx 80/443이 0.0.0.0 바인딩인 문제도 우선 보완 대상.
- 인증서 오류가 안 보이면 Keycloak URL·DNS·연결 실패/토큰 issuer mismatch 단서에 따라 좁혀서 진단하며 무작정 bypass 적용 금지. Core API 복구 전 RAG 모델/문서 추가는 보류.
- 실제 서버 수정이나 API 복구를 이번 채팅에서 확인한 것은 **아님**. IEEE 공식 문제 해결 성과와 별개.


## 2026-12-03 · Backend OIDC discovery fetch 실패 원인 분리
- 사용자 실제 Windows PowerShell backend logs에서 `[KeycloakAuth] Fetching OIDC discovery from https://localhost/auth/realms/genie/.well-known/openid-configuration` 확인. 이후 `Authentication service temporarily unavailable (... fetch failed)`가 반복. `docker exec ... printenv NODE_TLS_REJECT_UNAUTHORIZED`는 **`1`**, 따라서 서버-side TLS 검증이 활성화되어 있음.
- 프런트 DevTools의 `/api/me`, `/api/chat/folders`, `/api/admin/system-health`, `/api/service-categories` 모두 503 및 Authentication service unavailable와 일치. **확정은 OIDC discovery fetch 실패**이며 그 하위 원인은 아직 로그만으로 확정 불가.
- 공식 GENIE.AI Compose [Quickstart](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/quickstart-deployer/)는 `localhost` 호스트 라우팅을 Compose `extra_hosts`가 처리한다고 설명. [Local self-signed TLS](https://genie-ai-7e342b.opensource.unicc.org/docs/configure/local-dev-self-signed/)는 Node backend `NODE_TLS_REJECT_UNAUTHORIZED=0`을 **로컬 개발 한정** TLS 우회값으로 문서화. 두 경우가 가능하므로 무조건 TLS 우회나 무조건 URL 변경을 권고하지 않음.
- **진단 우선:** Backend 내부에서 Node.js native fetch를 호출해 구체 원인 `e.cause?.code`를 출력. `docker exec genie_ai_source-backend-1 node -e "fetch('https://localhost/auth/realms/genie/.well-known/openid-configuration').then(r=>console.log('HTTP:',r.status)).catch(e=>console.log('ERROR:',e.cause?.code||e.cause?.message||e.message))"`.
- 결과가 `SELF_SIGNED_CERT_IN_CHAIN`/`UNABLE_TO_VERIFY_LEAF_SIGNATURE` 등 인증서 문제이면 로컬 신뢰 인증서 설치(`NODE_EXTRA_CA_CERTS`) 우선, 필요 시 단일 PC 실험용으로 `.env`의 `NODE_TLS_REJECT_UNAUTHORIZED=0` 후 백엔드/문서 저장소만 재생성하여 검증. `ECONNREFUSED`/`ENOTFOUND`이면 Compose localhost 라우팅을 검사하여 해당 주소 오류부터 교정. `HTTP:200`이라면 앱 프로세스의 런타임 설정/인증 미들웨어 추가 조사.
- `NODE_TLS_REJECT_UNAUTHORIZED=0`은 토큰 전송에 대한 TLS 서버 신원 검증을 없애므로 LAN 및 운영 사용 금지. 원인 검사 전 광범위한 설정 변경, `down -v`, 비밀값 출력 금지.
- 이번 OIDC 에러와 전체 GENIE.AI UI 실험은 IEEE v7 공식 Train 9/Test 600 답변 성적과 독립.


## 2026-12-03 · OIDC discovery HTTPS 인증서 오류 확정 DEPTH_ZERO_SELF_SIGNED_CERT
- 사용자 측 GENIE_AI_SOURCE PowerShell에서 **실제 Backend 컨테이너 내부** 실행:
  `docker exec genie_ai_source-backend-1 node -e "fetch('https://localhost/auth/realms/genie/.well-known/openid-configuration').then(r=>console.log('HTTP:',r.status)).catch(e=>console.log('ERROR:',e.cause?.code||e.cause?.message||e.message))"`
  → **`ERROR: DEPTH_ZERO_SELF_SIGNED_CERT`**.
- 이에 따라 `/api/me`, `/api/admin/system-health`, `/api/service-categories`, `/api/chat/folders` 503의 공통 장애 경로인 **Backend → Keycloak OIDC discovery에서 로컬 자체서명 TLS 신뢰 실패**가 재현 확인됨. DNS/localhost 라우팅만의 문제라는 가설은 배제하거나 후순위로 내릴 수 있음.
- `NODE_TLS_REJECT_UNAUTHORIZED=1`인 상태에서 실험했으며, 앱 코드나 Docker 재설치 문제 아님. 실제 서버 수정·API 복구는 아직 실행 검증되지 않음.
- 공식 GENIE.AI 문서: https://genie-ai-7e342b.opensource.unicc.org/docs/configure/local-dev-self-signed/ : 로컬 단일 PC *temporary bypass* `NODE_TLS_REJECT_UNAUTHORIZED=0`는 Backend와 Document Repository 둘에 적용; 운영/LAN은 `NODE_EXTRA_CA_CERTS` 등 올바른 신뢰 체인 구성 필수. Compose가 `backend`, `document-repository`로 변수를 전달하도록 연결되어 있음.
- 제안하는 **임시 로컬 검사 절차**: `.env`를 상위 도구 폴더로 백업한 뒤 기존 `NODE_TLS_REJECT_UNAUTHORIZED` 한 줄만 `0`으로 수정(중복 금지), `docker compose up -d --no-deps --force-recreate backend document-repository`; `docker exec ... printenv NODE_TLS_REJECT_UNAUTHORIZED` → `0`; Backend 내부 Node fetch → `HTTP: 200`; 브라우저 `/api/me`와 카테고리 요청의 503 해소 확인.
- TLS 인증서 검증 비활성화는 토큰 탈취 위험이 있으므로 사용 종료 후 다시 `1`로 복구, 최종적으로 nginx 실제 인증서를 마운트하고 `NODE_EXTRA_CA_CERTS`로 신뢰. **특히 nginx 80/443과 Arango 8529의 0.0.0.0 포트 바인딩이 존재**하므로 동일 LAN/외부 접속에는 우회를 사용하지 말 것. `.env`와 민감 값은 저장소 및 대화로 전송하지 않음.
- 공식 IEEE Train/Test 성적과 GENIE UI 구성은 별개.


## 2026-12-03 · NODE_TLS 수정 뒤 OIDC fetch 여전히 인증서 오류
- 사용자 Windows PowerShell에서 재실행한 Backend 컨테이너 내부 Node.js OIDC discovery 테스트 결과가 여전히 **`ERROR: DEPTH_ZERO_SELF_SIGNED_CERT`**. 이전 안내에서 `.env NODE_TLS_REJECT_UNAUTHORIZED=0` 및 `backend document-repository` 재생성을 제안했으나 사용자가 둘을 실제로 수행했는지는 이 출력만으로 확인되지 않음.
- 따라서 **복구 미완료**. 단순하게 `.env`에 키가 있다는 사실만으로 컨테이너에 적용됐다고 가정하지 않음. 공식 [self-signed local-dev docs](https://genie-ai-7e342b.opensource.unicc.org/docs/configure/local-dev-self-signed/)는 `docker-compose.yaml`에서 Backend `NODE_TLS_REJECT_UNAUTHORIZED=${NODE_TLS_REJECT_UNAUTHORIZED:-1}`를 가져오며 재생성이 필요하다고 명시.
- 다음은 민감값을 노출하지 않는 두 가지 상태 비교: `docker exec genie_ai_source-backend-1 printenv NODE_TLS_REJECT_UNAUTHORIZED`, `(docker compose config --format json | ConvertFrom-Json).services.backend.environment.NODE_TLS_REJECT_UNAUTHORIZED`. 양쪽 1이면 `.env`에서 비활성화가 안 됐거나 PowerShell 환경변수 우선순위/파일 경로 확인 필요; Compose 0/Runtime 1이면 컨테이너가 재생성되지 않은 것; 둘 다 0인데 자체서명 오류면 실행 중 Node.js 환경과 프록시를 별도 진단.
- 비파괴·보안 원칙 유지: 원인 확정 전 전체 서비스/볼륨 변경 금지. `NODE_TLS_REJECT_UNAUTHORIZED=0`은 로컬 임시 확인만 사용하며 설치 완료 후 CA 신뢰 방식으로 전환. 포트 80/443/8529의 `0.0.0.0` 노출도 사전 격리 필요.


## 2026-12-03 · TLS Compose/Runtime 설정 모두 1 확인
- 사용자 최신 확인 `docker exec genie_ai_source-backend-1 printenv NODE_TLS_REJECT_UNAUTHORIZED` = `1`; `(docker compose config --format json | ConvertFrom-Json).services.backend.environment.NODE_TLS_REJECT_UNAUTHORIZED` = `1`. 따라서 이전에 제안한 localhost 전용 인증서 검증 우회는 **Compose/실행 컨테이너 모두 미반영**.
- 확정된 최초 장애는 Backend → localhost Keycloak OIDC discovery fetch의 `DEPTH_ZERO_SELF_SIGNED_CERT`. `.env` 수정 후에도 Compose가 1이면 PowerShell 환경변수 우선순위, 파일 내용·작업 경로·중복 설정 등 미확정. 비밀번호나 DB 내용 문제로 돌리지 않음.
- **가장 단순한 임시 실험**: 이미 열려 있는 동일 PowerShell 세션에서 `$env:NODE_TLS_REJECT_UNAUTHORIZED='0'`을 명시적으로 설정 → `docker compose up -d --no-deps --force-recreate backend document-repository` → `docker exec genie_ai_source-backend-1 printenv NODE_TLS_REJECT_UNAUTHORIZED`로 0을 확인. 필요한 경우 Node 내부 OIDC fetch의 HTTP 200과 UI /api/me 503 해소로 최종 검증.
- 이는 Docker Compose 환경변수 치환 규칙으로 런타임 값을 전달하는 방식이며 `.env`를 영구 수정하지 않음. 새로운 PowerShell에서 `docker compose` 재생성하면 다시 1이 적용될 수 있음. 원래 `NODE_TLS_REJECT_UNAUTHORIZED=1` 안전 기본값으로 돌아가는 점과, 실험 종료 후 신뢰 CA 설치가 필요하다는 사실을 사용자에게 명시.
- 공식 source [self-signed local-dev doc](https://genie-ai-7e342b.opensource.unicc.org/docs/configure/local-dev-self-signed/) `backend`/ `document-repository`는 `NODE_TLS_REJECT_UNAUTHORIZED=${NODE_TLS_REJECT_UNAUTHORIZED:-1}`로 Compose 설정 주입. **0 사용 시 인증서 검증 전부 비활성화 → 로컬·임시만 가능**, LAN/운영 불가. 현재 0.0.0.0:80/443/8529 바인딩도 별도 위험.
- 아직 이번 우회 재생성 실행 및 HTTP 200 관찰은 없으므로 성공으로 기록 금지.


## 2026-12-03 · 임시 TLS 설정 적용 뒤 사용자 성공 확인
- 사용자가 이전 `1,1`(Compose와 Backend 모두 `NODE_TLS_REJECT_UNAUTHORIZED=1`) 진단 뒤 PowerShell 세션에서 `$env:NODE_TLS_REJECT_UNAUTHORIZED='0'`을 명시하고 Backend/Document Repository를 재생성하는 절차를 안내받은 후 **"이제 된다"**고 확인.
- 임시 로컬 검증 우회가 사용자의 작업에 효과가 있었다는 **사용자 성공 보고**. 다만 최신 `docker exec` 값, OIDC HTTP 200, `/api/me` 상태, 카테고리 생성 성공 로그는 별도로 받지 않았으므로 **독립 재현·정량 검증까지 완료했다고 기록하지 않음**.
- 확정된 이전 원인: Backend 컨테이너 내부 Node.js OIDC 요청에서 `DEPTH_ZERO_SELF_SIGNED_CERT` 재현. Keycloak/Backend 자체 기동 여부만으로 API 정상화 판정하지 않음.
- 다음 작업은 GENIE.AI UI 기능 평가: Knowledge Hierarchy의 Category/Service 저장, Document Management 업로드/색인, AI 질의/출처를 단계별 검증. 추가 설치·모델 다운로드는 평가 목적이 명확해질 때만.
- **높은 우선순위 보안 과제:** `NODE_TLS_REJECT_UNAUTHORIZED=0` 인증서 검증 우회는 로컬 테스트 한정. 운영/네트워크 접근 전 `NODE_EXTRA_CA_CERTS`와 적절한 CA 체인으로 전환하고 `1` 복구, ArangoDB `8529`, Nginx `80/443`의 `0.0.0.0` 포트 외부 노출 제한. 로컬 SMTP 검증 비활성·시험용 메일 주소도 운영에 사용 금지.
- PowerShell 세션 환경변수 오버라이드는 영구 구성이 아니며 향후 Compose 재생성 시 `1`로 돌아갈 수 있음.
- 공식 IEEE Test 600 답변 재현 후보 성능과 직접 관련 없음.


## 2026-12-03 · GENIE 실사용성 저하 및 Ollama 오해 정리
- 사용자는 TLS 임시 우회 후에도 "그래도 안되는거 같은데... 활용법 너무 불편하다. 이게 로컬에 올라마 설치안해서 그런가"라고 평가. 앞선 "이제 된다"는 응답만으로 전체 관리자 CRUD/RAG가 성공했다고 해석해서는 안 됨. **실제 앱 기능 동작은 재검증 필요**, 사용자 체감 사용성 불량 확인.
- 공식 [Docker Compose profiles](https://genie-ai-7e342b.opensource.unicc.org/docs/deploy/docker-compose-setup/)에는 Core(인증, UI, API, DB), `opea`(ChatQnA, retriever, dataprep, embedding/reranker wrappers), `gpu-models`(vLLM, TEI embeddings/reranker)가 분리됨. **현재 사용자 이전 docker ps 목록에는 OPEA 및 gpu-models 없음**, 이 경우 RAG 채팅과 문서 인덱싱의 완전 동작은 기대 불가. 공식 [FAQ](https://genie-ai-7e342b.opensource.unicc.org/docs/get-started/faq/)도 core-only 상황에 대해 LLM이 없어 답변할 수 없음을 설명.
- Ollama 설치 부재는 chat-model 서빙 선택지의 부재일 수는 있으나 **GENIE UI 복잡성, taxonomy CRUD, TLS 인증서 오류의 원인은 아님**. GENIE 표준 경로는 vLLM + TEI + OPEA이고 Ollama 설치만으로 검색/색인 전체가 연결되지 않음.
- [GENIE Models Tab](https://genie-ai-7e342b.opensource.unicc.org/docs/knowledge-base/models/)의 Ollama/OpenAI-compatible endpoint 설정은 OKF 모델 기반 평가/curation 기능에 해당하며 챗 추론 및 Dataprep Pipeline endpoint 매핑은 현재 'planned'로 표시. 따라서 단순 Ollama 연결로 일반 RAG가 즉시 작동한다고 안내 금지.
- 사용성 관점의 결정: IEEE Test 600 / Train 9 범용 계산·근거감사의 직접적인 해결책으로 GENIE 전체 구축을 우선하지 않음. 참고 기능은 지식 분류/문서 수집, 인용 연동, RAG 진단, 역할 분리. 실제 인터페이스를 직접 살펴보기 목적이면 full GPU model 다운로드에 앞서 작업 중단/경량 툴 비교. Windows의 상대적으로 빠른 문서 기반 로컬 UX 대안은 [AnythingLLM Desktop](https://docs.anythingllm.com/installation-desktop/overview) 또는 [Open WebUI](https://docs.openwebui.com/getting-started/) (후자는 Ollama/OpenAI-compatible 연결), 그러나 둘 다 IEEE 숫자 계산·감사 엔진의 대체는 아님.
- 보안: 앞서 설정한 `NODE_TLS_REJECT_UNAUTHORIZED=0`는 임시 로컬 확인용으로만 유지; 외부 공개 전에 CA/1로 복귀, 0.0.0.0:80/443/8529 바인딩 별도 제한. 윈도우 원본 데이터/볼륨 삭제 금지.


## 2026-12-03 · GENIE 설치 실험 중단 및 IEEE 풀이 엔진 우선 복귀

**결정:** 사용자의 본래 GENIE.AI 검토 목적은 구조적 참고(카테고리, 문서 등록, 검색 출처, 권한 및 답변 검증)였고 전체 기능 운영/구축이 아니었다. 실제 Windows Docker/Keycloak/TLS 설정에 과도한 시간과 비용을 투입했으므로 **GENIE 설치·추론 스택 확장을 중단하고 IEEE 풀이기 자체 개발로 복귀**한다.

- 현 상태: Core 웹/UI·Keycloak 접속 경험은 확인. Backend OIDC 요청의 `DEPTH_ZERO_SELF_SIGNED_CERT` 문제를 PowerShell 임시 `NODE_TLS_REJECT_UNAUTHORIZED=0`로 우회한 뒤 사용자가 일부 기능 성공 보고를 했으나, 이후 핵심 사용성이 여전히 불편/미작동이라고 평가. RAG/문서 인덱싱, OPEA, 모델 프로필은 구축하지 않았고 기능 완료라고 주장하지 않음.
- GENIE에 추가 Ollama, GPU/vLLM, OPEA, TEI 설치 **하지 않음**. 동작 원리 분석은 공식 문서/소스 기반으로만 수행. 설치 산출/비밀값/DB/볼륨 삭제 지시 없음.
- IEEE 현재 기준: [v7 검증](IEEE_ENGINE_V7_VALIDATION_2026-12-02.md)은 합성 조인 표현 48/48, 회귀 270/270을 보고하지만 **공식 Train 9 / Test 600 결과 미측정**. 이전 Test 최대 후보 34건은 답·근거의 완결성 미검증. 목표는 Test 101건 이상 동일 버전 원본 근거 재현 **후보**, 점수와 혼동 금지.
- **다음 우선순위 1:** 기존 IEEE v7 실행 패키지 + 독립 원본 자료로 `run.py check-code`, `run.py bench-joins`, `Train 9`를 재현(기존 실행 중인 작업 있으면 중복 실행 금지). 실패 유형을 요청 분해/원천 연결/연산 계획/검증으로 분류.
- **우선순위 2:** Train과 새 합성 데이터로만 Question+Context 요구사항을 대상·기간·단위·집계·비교 조건으로 분해하고 원본 시트/셀·표/필드 의미까지 연결하는 범용 엔진 개선. 임시 예외 패턴만 늘리지 않음.
- **우선순위 3:** 동일 코드 버전의 Test 600은 읽기 전용 추론/근거 감사만 하고, 질문/원본을 튜닝에 이용하지 않음. 101+ 재현 후보를 목표로, 근거 불충분 항목은 보류. 검증 전 공개 배포/제출 금지.
- **환경/보안 메모:** GENIE Node TLS 검증 0은 안전한 운영값이 아님. PC에서 서비스 사용하지 않을 경우 **`docker compose stop`으로 종료** 가능(볼륨·데이터 삭제 없음). GENIE 재개 시 CA 신뢰 설정과 원래 1 복구 및 외부 포트 바인딩 차단 필요. `docker compose down -v` 등 파괴적 정리 금지.


## 2026-12-03 · Windows v7 check-code 49건 WinError32 수정 패키지

**실제 사용자 제공 Windows Python 3.12 로그**
- `IEEE_OneClick_v7_20261202` Windows `START_WINDOWS.cmd` 실행 시 Python 3.12 전용 `.venv` 생성 및 `requirements.txt` 의존 패키지 설치 성공.
- 메뉴 `2 check-code`에서 `270 tests`, `FAILED (errors=49)`. 오류 기록은 주로 `PermissionError: [WinError 32]` 임시 파일 `snapshot.gpkg`, `later.sqlite3`를 `tempfile.TemporaryDirectory.cleanup()`에서 삭제할 때 발생. 이는 **실제 공식 문제풀이 실패 또는 Ollama 문제로 해석하지 않음**.
- `data/SourceManifest.csv`, `Train.csv`, `Test.csv` 및 `models/` 없음, Ollama PATH 없음은 **공식 Train/Test를 실행할 입력·모델 미준비**로 정상 감지. 메뉴 2/9/10 오프라인 합성 검사를 막는 이유 아님.
- 원인 코드 직접 조사: `with sqlite3.connect(...) as db:`가 트랜잭션 commit/rollback만 수행하고 연결을 닫지 않으므로 **Windows 파일 삭제에서 락 유지**. `test_structured_sources.py`는 임시 디렉터리 안에 만든 `later.sqlite3`의 `close`를 테스트 종료 시 `addCleanup`으로 예약해서 `TemporaryDirectory.__exit__`보다 늦게 닫는 순서도 문제.

**수정 산출물** (모델/공식 데이터/정답 포함하지 않음)
- 원본 ZIP은 Library에 보존된 `IEEE_OneClick_v7_20261202.zip`, SHA-256 `8300333a9d1ab6f5354e09718e1e14ab6ce63fc5c6d2bbb384f1e218380b5100`.
- 기존 계산 경로/근거·요구 분석 수정 없이, **14개 Python 파일**의 SQLite 연결을 `closing(sqlite3.connect(...)) as db, db:`로 명시 종료. 트랜잭션의 기존 commit/rollback 동작 유지. 임시 `later.sqlite3`는 해당 `TemporaryDirectory` 범위 안에서 연결 종료.
- 전체 새 패키지: `IEEE_OneClick_v7_1_WindowsFix_20261203.zip`, SHA-256 `d0e4e0d56a19bbfe20d33979701d700e7e9c353a4e98506099bfa195dcbcee13`; **161개 정적 파일**, manifest 검사 160개 verified.
- 기존 Windows `.venv` 재사용을 위한 패치: `IEEE_v7_Windows_FileLock_Patch_20261203.zip`, SHA-256 `4fa68f28d6df30b4a3ee2af02d5ca01b44e9cc82838dda38f38cd6eee23e1dee`. 기존 프로젝트 루트에 덮어쓰기/병합 적용, 원본 data/models/results/.venv 제외.
- 패키지 각각에 `WINDOWS_FIX_README.md`를 포함했고 manifest 해시 재계산. 기존 ZIP은 보존. 이번 대화의 sandbox 다운로드로 제공하며 GitHub에 비공개 배포 소스 또는 공식 자료를 게시하지 않음.

**동일 코드의 새 폴더 독립 Linux 재검증**
- 환경 Python 3.13.5 (Windows/Python 3.12에서의 실행은 *미검증*, 별도 보고 필요).
- 새 전체 ZIP 추출 뒤 `run.py check-code` **270/270 passed, errors 0, skipped modules 0**.
- `run.py bench-synthetic` **40/40**, 안전 보류 **6/6**, 모델 호출 0.
- `run.py bench-joins` **48/48**, 안전 보류 **16/16**, 모델 호출 0.
- manifest `verified / 160 checked`. 원본 Train/Test 데이터 입력·모델 호출/점수 평가 없음.
- 다음: 사용자는 기존 v7 폴더 복사 백업 후 **패치 ZIP만 해당 폴더에 병합**, `START_WINDOWS.cmd` 메뉴 **2 → 9 → 10**, `WinError 32` 재발 여부와 `results/code_checks.json` 확인. 테스트 통과 전 공식 Train 9/Test 600 실행 금지. 테스트 중 실제 공식 데이터·모델 부재는 별도 단계.
- 변경으로 엔진 해시가 달라져, 이전 공식 실행 체크포인트를 수정 코드와 동일 실행 결과로 혼합/재사용 금지.


## 2026-12-03 · 사용자 Windows v7.1 코드 검사 270/270 통과 확인

**사용자가 실제 Windows PC에서 실행한 v7.1 결과**
- 사용 폴더: `IEEE_OneClick_v7_1_WindowsFix_20261203` (새 위치 Downloads, 기존 v7.0과 별도 설치).
- Windows PowerShell/START_WINDOWS.cmd 첫 실행에서 Python 3.12 `.venv` 생성 및 `requirements.txt` 전체 설치 성공.
- `Offline code preflight: passed · 270 tests · 0 skipped module(s)`. 결과 `results/code_checks.json`; `FINAL_STATUS.md`는 `코드 검사: passed`.
- 이전 v7.0 Windows 실패 `FAILED (errors=49)` / `WinError 32` SQLite/GPKG 파일 잠금은 **이 실행에서는 나타나지 않음**. v7.1 파일 핸들 종료 패치의 Windows 효과 사용자 로그로 확인.
- 로그의 임시 디렉터리 `data/Test.csv`, `models/`, Ollama PATH 미발견은 **검증기 내부 결손 자료·분리 정책 검사에서 나오는 진단 문자열**이며, 전체 프로젝트의 실제 `data/SourceManifest.csv`, `Train.csv`, `Test.csv`, `models/` 부재는 그대로. 아직 실제 대회 실행 환경은 준비되지 않음.
- **실제 IEEE Train 9개 / Test 600개 실행 수 및 점수는 0 / 미검증**. 합성 및 회귀 통과를 정답률로 환산하지 않음.
- 권장 즉시 후속: 같은 메뉴에서 **9**(합성 40/40 + 보류 6/6) → **10**(신규 조인 합성 48/48 + 보류 16/16), 로그 확인 후 별도 복사한 공식 Train 자료/모델 사용 계획을 세운다. Ollama 설치·공식 Test 실행은 현재 단계에서 필요 없음.
- IEEE v7.1 코드는 이전 v7.0과 해시가 다르므로 이전 실행 체크포인트와 동일 버전 기록으로 합치지 않음. 공식 Test는 개발/튜닝에 사용하지 않고 승인된 추론·감사만 수행.


## 2026-12-03 · Windows v7.1 합성 검증 40/40 및 48/48 사용자 재현

**사용자 PC에서 직접 실행한 최종 로그**
- Windows `IEEE_OneClick_v7_1_WindowsFix_20261203` 메뉴 `9` → `[실행] bench-synthetic` 결과: `positive_solved=40/40`, `negative_safely_abstained=6/6`, `blocked_planner_attempts=6`, `official_data_access=false`, `actual_external_model_calls=0`, seed `620226`.
- 메뉴 `10` → `[실행] bench-joins` 결과: `positive_solved=48/48`, `negative_safely_abstained=16/16`, `unsafe_negative_answers=0`, `official_data_access=false`, `external_model_calls=0`, seed `7192027`.
- 직전 동일 Windows v7.1 `check-code` `Offline code preflight: passed · 270 tests · 0 skipped module(s)`. 원래 v7.0 Windows에서 49건의 SQLite/GPKG 파일 잠금 `WinError 32`가 수정본에서는 재현되지 않았음.
- **정확한 해석:** v7.1 Windows 오프라인 계산·조인·안전 보류 경로 재현 완료. 88개의 성공은 *합성 문제*이며 공식 IEEE Train 9문항 또는 Test 600문항 통과 수가 아니다. Ollama/외부 모델 미사용.
- 다음 단계는 `data/SourceManifest.csv`, `data/Train.csv` 및 참조 원천 파일, 필요 모델 `models/` 또는 Ollama 등을 개인 PC 별도 복사본에 준비한 후, 메뉴 3 데이터 구조 검사를 거쳐 메뉴 4의 **공식 Train 9문항만** 검증. 공식 Test 메뉴 5는 이전 실행 중복 여부 확인, Train 근거 감사를 마치기 전까지 보류. 원본·기존 Mac 체크포인트 및 비공개 자료 보존.
- `models/` 없음, Ollama PATH 없음은 새 ZIP 배포물이 모델/공식 데이터를 포함하지 않기 때문. 추가 설치를 합성 검증의 전제조건으로 제시하지 않음.


## 2026-12-03 · Windows Ollama 설치 준비 및 v7.1 모델 무결성 요구 확인
- 사용자 Windows v7.1 회귀 `270/270`, 합성 `40/40 + 6/6` 보류, 조인 `48/48 + 16/16` 보류 완료 후 실제 Train 9문항 재현 준비 요청.
- 사용자 질문은 Windows Ollama 설치부터 할지 여부. **원래 공식 Train에 사용할 데이터와 모델은 여전히 미설치**: 로컬 v7.1 배포 ZIP에 `data/` 및 `models/` 없음.
- 설치용 v7.1 ZIP을 확인한 실제 코드: `run.py`의 `SERVER='http://127.0.0.1:11439'`; `local_model`은 서버가 없으면 `OLLAMA_HOST=127.0.0.1:11439`, `OLLAMA_MODELS=<working dir>/models`, `OLLAMA_NO_CLOUD=1`로 `ollama serve` 하위 프로세스를 실행함. 이후 `/api/tags`의 모델 이름 및 **digest 동등성**을 엄격 검사.
- 동봉 `reference/baseline.json`의 예상 모델 메타데이터는 `model='qwen3:1.7b'`, `digest='8f68893c685c3ddff2aa3fffce2aa60a30bb2da65ca488b61fff134a4d1730e7'`, `ollama='0.40.18'` (참조 버전 로그, 실제로는 서버 버전 동등성 강제하지 않음). 동일 이름의 Ollama 모델이 최신 풀로 바뀌면 해시 불일치 가능; **임의 `ollama pull qwen3:1.7b`만으로 Train 실행 보장할 수 없음**.
- 우선 **Windows용 공식 Ollama 설치** https://ollama.com/download/windows ; 새 PowerShell에서 `ollama --version`, `ollama list` 출력 확인. 기본 Windows Ollama 서버는 `127.0.0.1:11434`, v7.1은 별도 11439를 사용하므로 분리 가능. 모델은 정확한 digest/실제 `models/` 사본 검증 후 준비.
- 다음 단계: 공식 데이터의 *별도 복사본* (`data/SourceManifest.csv`, `data/Train.csv`, `data/sources/*`)과 모델의 인증된 로컬 사본, `reference/baseline.json` 해시를 교차검증; 메뉴 **3 → 4**만 실행. 메뉴 5 Test 600은 중복 실행 여부/Train 감사 완료 전 금지. 현재 Windows 모델 성능 아직 미측정.


## 2026-12-03 · Ollama Windows 설치 성공 0.40.19 모델 0개
- 사용자 Windows PowerShell의 **실제 실행 결과**: `irm https://ollama.com/install.ps1 | iex` → Ollama Windows installer `Install complete`; `ollama --version` → `ollama version is 0.40.19`; `ollama list` → 목록 헤더만 존재, **아직 설치된 모델 0개**. 실행 경로 `IEEE_OneClick_v7_1_WindowsFix_20261203` 유지.
- 배포 ZIP의 `run.py`·`reference/baseline.json` 재확인: 기대 모델 `qwen3:1.7b`, 정확한 digest `8f68893c685c3ddff2aa3fffce2aa60a30bb2da65ca488b61fff134a4d1730e7`, 참조 Ollama 버전 `0.40.18`, 로컬 분리 포트 `127.0.0.1:11439`, 실제 `models/` 경로는 실행 ZIP 루트. 검사 코드는 Ollama 버전 출력만 하고 **버전 동등성은 강제하지 않음**; 모델 digest 동등성은 강제.
- 공식 [Ollama qwen3:1.7b](https://ollama.com/library/qwen3:1.7b) 현재 모델 정보: digest 접두사 `8f68893c685c`, 모델 약 1.4 GB. 이는 기준 digest와 **앞 12자리 일치**, 전체 digest 동등성은 다운로드 후 REST `/api/tags`에서 확인해야 함.
- 다음: `ollama pull qwen3:1.7b` → `ollama list` 확인 → PowerShell에서 `reference/baseline.json` 기대 digest와 현재 Ollama `/api/tags` 전체 digest 비교. 일치 시 PC 기본 모델 저장소 `$env:USERPROFILE\.ollama\models`에서 v7.1의 `models/` 별도 복사본 생성(원본 변경 금지). 데이터 `SourceManifest.csv`, `Train.csv`, 관련 161 원천 파일도 별도 복사로 준비. 메뉴 3 원본 검증 이후 메뉴 4 Train만 실행, Test 600 실행 보류.
- 설치된 버전 0.40.19가 기준 0.40.18과 다른 점은 재현성 메타데이터에 남길 것. 검증 전에 다운그레이드하거나 기존 모델 해시/기준 json를 수정하지 말 것.
- 지금까지 Ollama 구동 모델이 없으며 공식 Train/Test 실행 또는 정확도 검증은 아직 없음.


## 2026-12-03 · Qwen3 1.7B 모델 전체 digest 일치 확인 (Windows)

**사용자 Windows Ollama 직접 실행 로그**
- `ollama pull qwen3:1.7b` 성공: 1.4GB 모델 manifest 및 blob 다운로드 완료, `ollama list`에서 `qwen3:1.7b`, 접두사 `8f68893c685c`, 크기 1.4 GB 확인.
- 독립 확인 명령으로 프로젝트 `reference/baseline.json`의 `model.digest`와 `http://127.0.0.1:11434/api/tags`에 있는 qwen3:1.7b **전체 digest 일치 `Model digest match: True` 사용자 보고**. 따라서 모델 변형/태그 불일치 없음.
- Ollama 런타임은 PC 설치 `0.40.19`로 참조 `0.40.18`과 다름. 같은 모델 digest가 곧 같은 런타임 추론 결과를 보장하지 않으며, 이를 재현성 메타데이터에 기록해야 함.
- 실제 배포된 v7.1 `run.py`를 직접 읽어 확인: `SERVER=http://127.0.0.1:11439`, `local_model`은 서비스 없을 때 `OLLAMA_MODELS=<root>/models`로 별도 `ollama serve` 프로세스를 시작하고 `/api/tags`의 `digest` 일치 여부를 강제. 즉 현재 PC 기본 `11434` 모델 다운로드가 **그대로 v7.1 전용 포트 11439에서 보인다고 할 수 없음**.
- 모델 중복 다운로드 없이 연결하려면 일반 설치의 Ollama 기본 저장소 `$env:USERPROFILE\.ollama\models` 실제 존재 확인 뒤, **비어 있는** v7.1 `models` 경로에 Windows Junction으로 연결. 기존 데이터/모델 경로가 있으면 덮어쓰거나 삭제하지 말고 중단. 이 연결은 해당 Ollama 저장소를 읽으므로 모델 갱신 시 digest mismatch로 중단될 수 있으며 독립 보존 스냅샷과는 다름.
- 다음 실제 Train 단계 전: `data/SourceManifest.csv`, `data/Train.csv`, 참조 원천 파일(전체 공식 패키지) **개인 PC 별도 복사본** 마련. 원본 Zindi Test 답안/자료를 개발·튜닝에 사용 금지, 공식 Test 평가 중복 실행/제출 보류.
- 현재 **Train 9문항 실행 및 정답/근거 검증은 아직 시작하지 않았음**. 이전 합성 `270/270`, `40/40`, `48/48`은 그대로.


## 2026-12-03 · PowerShell elseif 분리 입력으로 Ollama junction 생성 보류
- 사용자 Windows PowerShell `IEEE_OneClick_v7_1_WindowsFix_20261203` 폴더에서 `$source="$env:USERPROFILE\.ollama\models"` 대입 성공. `if (-not (Test-Path $source)) { ... }`가 출력 없이 완료돼 원본 Ollama 모델 저장소가 **존재함**을 시사.
- 이후 `elseif (...)`와 `else {...}`를 **별도 PowerShell 입력으로 전송**하여 각각 `CommandNotFoundException`. 따라서 `New-Item -ItemType Junction`은 **실행되지 않음**. `Get-Item .\models`의 `PathNotFound`는 그 결과. Ollama, 모델 digest, Python 및 IEEE 풀이기 문제 아님.
- 간단 재시도(현재 같은 PowerShell에서 `$source` 유지): `New-Item -ItemType Junction -Path ".\models" -Target "$source"` → `Get-Item .\models | Select-Object Name,LinkType,Target`. 기존 경로 생성/덮어쓰기 없음이 확인된 현재 로그에서만 안전한 방식. 다른 창에서 실행하면 `$source` 재설정해야 함.
- 연결된 폴더는 Ollama 모델 파일을 재다운로드하지 않도록 하는 링크이지, 공식 Train 실행 성공을 뜻하지 않음. 이후 데이터 `data/SourceManifest.csv`/Train/원천 자료 사본과 포트 `11439` 실제 모델 로드 확인 필요. Test 실행 보류.


## 2026-12-03 · Windows Ollama model junction 연결 실제 성공
- 사용자 Windows PowerShell 실행 성공: `New-Item -ItemType Junction -Path ".\\models" -Target "$source"` → `d----l models`; 이어서 `Get-Item .\\models | Select-Object Name,LinkType,Target` → `models Junction {C:\\Users\\da\\.ollama\\models}`.
- **확정:** v7.1 프로젝트 `models` 경로가 Ollama 기본 모델 저장소를 바라보는 Junction임. 이 작업은 모델 복제/재다운로드 없이 완료. 이전 `qwen3:1.7b` 전체 digest는 baseline과 True로 확인함.
- 실행 코드 `run.py` 실제 재확인: 공식 `check`는 `data/SourceManifest.csv` 필수, `train`은 추가로 `data/Train.csv`, `reference/baseline.json`, `submission/audit_test_quality.py`가 필수. `train` 시 별도 `11439` 포트에서 `OLLAMA_MODELS=ROOT/models`로 Ollama 서버 자동 실행하고 digest를 확인함. `check`는 모델을 시작하지 않음.
- **다음:** Windows/다운로드 경로에서 `SourceManifest.csv`와 `Train.csv` 및 참조 소스 파일의 *이미 보유한 공식 자료 위치* 먼저 확인. 없다면 Mac 원본 또는 공식 다운로드를 새 v7.1 `data/`로 **복사본**만 옮기되 SourceManifest의 상대 경로 구조를 유지. `reference/baseline.json` 해시 검증을 통과하기 전에는 문제풀이나 공식 Test를 시작하지 않음. 메뉴 `3` 원본 점검 → `4` Train 9개 실행.
- 공식 Test 600은 중복 실행/원본 무결성/Train 검증을 확인하기 전까지 보류. 설정/원본 수치 변경, 모델 재다운로드 불필요.
