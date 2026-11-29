# 기술평가 개발계획 및 검증현황
**기준일:** 2026-11-28 · **프로젝트:** IEEE GenAI for Good: Cities Edition 2026
**문서 성격:** 실행 현황 및 개발 로드맵. 도시 선정 및 최종 제안서의 확정 문서가 아님.

## 1. 개발 목표
Zindi의 도시녹지·대중교통·건물 에너지 질의에 대해, 특정 문제 ID에 종속되지 않는 재사용 가능한 파이프라인으로 답변과 근거를 생성한다.

```text
Question + Source IDs / Context
     → SourceManifest 기반 원천자료 식별
     → 파일 형식별 Reader / 인덱스
     → 분석 계획 + 도구 라우팅(단일 소형 생성모델)
     → 결정론적 GIS / 표 통계 / 교통 / 건물 전문 계산
     → 수치·단위·좌표계·근거 위치 검증
     → English Answer + Evidence / 오류 원인 및 미입증 표시
     → 600 Test ID별 한 개의 Markdown 답안
```

**목표의 경계:** 질문마다 Python 코드를 수동으로 작성하거나 정답을 하드코딩하지 않는다. LLM은 수치 계산기가 아니라, 원천자료·전문 도구의 선택과 결과 설명을 맡는다. 계산 불가능하면 추측 대신 검증되지 않은 이유를 기록한다.

## 1A. 로컬 폴더 운영 원칙 (2026-11-28 추가)
- `Documents/IEEE/data/`: 공식 데이터·압축 해제 원본(읽기 전용). `SourceManifest.csv`와 `sources/`의 기준 경로.
- `Documents/IEEE/outputs/`: 기존 실험용 노트북, `train_tools.py`, 시작 스크립트 및 과거 검증 로그(보존).
- `Documents/IEEE/work/`: 기존 Python 가상환경, 로컬 Ollama·Qwen 모델, 임시 실행기(보존).
- **`Documents/IEEE/solution/`**: 새 범용 엔진 전용. `source_catalog.py`, `generic_gis.py`, `tests/`, README, 향후 질문 라우터·출제별 답변 생성기·재현 스크립트.
- **`Documents/IEEE/results/`**: 새 엔진의 계산 로그, Train 재평가 및 최종 `Submission.md` 산출물(향후).
- 기존 `outputs/train_tools.py`는 회귀 검증이 끝날 때까지 덮어쓰지 않는다. 별도 `solution/`의 코드를 Jupyter에서 호출할 때는 Python import 경로에 해당 폴더를 추가한다.
- 초기 대회 제출물은 `Submission.md`이다. `solution/` 코드는 상위권 재현성 검증 또는 별도 요청 시 제출할 수 있게 준비한다.

## 2. 검증된 것과 미완료

| 기능 | 확인된 사실 | 제한 및 다음 과제 |
|---|---|---|
| 자료 준비 | SourceManifest 기준 원천자료 188개를 내려받아 별도 보존; 개인 Mac `Documents/IEEE/data`에 집약 | 파일 형식·필드·크기 자동 목록은 실제 Mac에서 재생성 검증 필요 |
| 노트북·로컬 모델 | 기존 실습 노트북 코드 셀 10/10 실행 기록, Qwen3:1.7b Ollama 호출 | 범용 문제 해석/도구 선택은 미구현 |
| 경로 이전 | `Start_Zindi_Notebook.command`에서 `IEEE/data`를 참조하도록 변경하고, 로컬 Jupyter에서 `Train.csv`와 `sources` 존재 확인 | 가상환경 이전성/Ubuntu 재현성은 추가 확인 |
| GIS 계산 | `zone_facts(Sources(DATA_DIR))`로 Liverpool 1912/A1 원본 GeoJSON 면적 3.48ha 확인 | 기존 함수는 특정 구역에 맞춘 데모 |
| 연습 답안 | Train 9문항에 답안·근거 문서 생성 | 동일 범용 엔진으로 9문항 모두 푼 성과는 아님 |
| 범용 도구 초안 | `SourceManifest.csv` 기반 카탈로그 + GeoJSON 속성값 선택/투영 면적 계산의 독립 Python 모듈 제작; 인공 두 구역·실패 조건 등 7개 단위 테스트 통과 | 코드가 Mac `IEEE/outputs`의 원본 `train_tools.py`에 통합된 것은 **아님**. 실제 원천자료 3.48ha 회귀시험 필요 |
| Test 600 | **답안 0개 / 공식 점수 0회** | 실제 600문항 추론·제출·검증 전부 미완료 |
| GENIE | 정적 프런트엔드 로컬 구동 확인 | 인증·RAG·계산 API 연동 미검증, Zindi 기술평가에는 불필요 |

### 2A. 범용 GIS 초안 검증 계획
- 소스 식별은 `SourceManifest.csv`의 `Source_ID` 및 원본 파일명을 사용.
- 함수 입력: `source_id`, GeoJSON 속성명·속성값, 원천 CRS, 계산 CRS, 반올림 자리.
- 임의로 경계 수정·좌표계 추정 금지. 중복 구역·유효하지 않은 경계·미터 단위가 아닌 투영 좌표계는 오류.
- 단계별 확인: 인공 1ha·2ha → Liverpool 1912/A1 3.48ha → 동일 파일의 다른 구역 → 다른 GeoJSON → Train 9개와 기존 함수 호환.
- 다음 구성: 원천자료 검색 및 범용 계산 연동 → Qwen 단일 모델의 도구 선택(구조화 명령) → 응답·근거 검증.

## 2B. 2026-11-28 추가 검증 및 v0.3 라우터 개발
- **실제 Mac에서 실행 확인:** 전체 188개 원천파일 존재·크기 불일치 0, Train 자료 22개·Test 자료 166개. 원천 파일은 20가지 확장자로 분포함.
- **실제 GeoJSON 면적 재검증:** Liverpool 1912/A1 = **3.48 ha**(EPSG:27700, 무수정).
- **추가 구역 계산:** 1427/G1 = 0.03ha, 1428/G2 = 0.01ha, 1429/G3 = 0.06ha. 독립 공인 기준 면적과 대조한 것은 아님.
- **Qwen 질문 파싱:** 자연어에 **이미 명시된** 1428/G2를 Qwen3:1.7b가 추출했고 Python 계산으로 0.01ha 반환. 구역을 AI가 독립 선정한 것으로 주장하지 않음.
- **로컬 새 코드 제공:** `solution/question_router.py` 및 `verify_router.py`를 포함한 v0.3 패키지. Qwen이 SourceManifest 후보의 `source_id`, 연산, GeoJSON 속성/값, 계산 좌표계를 선택한 뒤 Python이 검증하도록 설계. 기존 `outputs/train_tools.py`는 수정하지 않음.
- **v0.3 독립 테스트:** 인공 GeoJSON과 가짜 모델 계획 응답으로 15/15 통과. **실제 Qwen의 자료·도구 선택은 아직 Mac에서 재시험 전.** 영국 GIS 계산 CRS EPSG:27700만 우선 지원; 세계 각지 범용 GIS 및 9문항 전체 라우팅은 미구현.
- 후속 검증: `solution` v0.3 설치 후 Jupyter에서 한국어 질문 단독 전달 → Qwen의 출처 ID·속성·도구 선택과 계산 증거 비교, 실패 케이스 기록. 실제 성공 시에만 차기 상태로 승격.

## 2C. 로컬 Qwen 라우팅 실측 실패 → v0.4 source-first 패치

**실제 Mac v0.3 Qwen 실험 (2026-11-28):**
- 질의 `리버풀 1428/G2 면적`: `Expected exactly one matching feature, found 0`. 기존 직접 계산은 0.01ha였으므로 **Qwen의 자료·속성·값 선택이 실제 feature와 일치하지 않았음**. 원본 Qwen 계획값 로깅이 없어 어느 항목이 틀렸는지는 불확실.
- 질의 `리버풀 1429/G3 면적`: Qwen이 `operation='unsupported'` 선택. 기존 직접 계산은 0.06ha.
- 따라서 **v0.3의 실모델 라우팅은 실패**. 15/15 정적 테스트 통과가 AI의 선택 성공을 증명하지 않는다는 점 확인.

**v0.4 독립 패치 (2026-11-28):**
- `solution/question_router.py`: 질문에 **문자 그대로 포함된** 구역 참조 추출 → Train GeoJSON 파일의 **실제 전체 Feature 속성값 검색** → 검증된 `source_id/속성명/속성값` 후보만 Qwen에 제공 → 후보와 모델 선택 대조 → GIS 계산.
- 올바른 모델 선택은 `model_choice_verified`, 오류가 있어도 검증된 단일 후보만 남는 경우 `verified_single_match_fallback`으로 결정론적 계산. 모델 원본 판단과 복구 경로를 별도로 출력해 Qwen이 스스로 정확히 선택했다고 오해하지 않도록 함.
- 모호하거나 원본 자료에 속성값이 없거나 CRS 정책을 벗어나면 계산 중단. 영국/리버풀 참조형 GeoJSON 면적 실험만 지원.
- **23개 인공 데이터 기반 단위 테스트 통과.** 실제 Mac 원천자료+Qwen으로 v0.4 재시험은 **미완료**. v0.4 코드가 개인 Mac에 자동 배포되었다는 의미는 아님.
- 이 결과는 향후 의사결정에 중요: 작은 모델 단독 선택 정확도에 의존하기보다, 출처 인덱싱·실제 속성값 조회·검증 가능 후보 축소 후 AI는 구조화된 계획 제안 역할로 제한.

## 2D. v0.5 — CSV 통계·날짜 분석 확대 (2026-11-28)

**개발 코드:** 개인 `Documents/IEEE/solution/`에 설치할 독립 ZIP 제공; 공개 저장소에는 개발 기록만 반영. 기존 `outputs/train_tools.py`와 AIRTECT는 변경하지 않음.

- `table_tools.py`: 표준 라이브러리 CSV 파서 기반 숫자 합계·평균·최솟값·최댓값·행 개수·고유값 개수, 날짜 두 필드의 달력상 경과일 계산. 조건은 실제 헤더·원문 값과 비교하며 출처/필터/연산을 Evidence에 남김.
- `table_router.py`: SourceManifest Train CSV 후보 한정, 질문에 명시된 파일명·TPO453 같은 식별자의 원본 일치 여부 검색, 실제 CSV 열 목록과 유한한 예시를 Qwen 계획 입력으로 제공. 동일 질문의 정답을 하드코딩하지 않음.
- `question_router.py`: GIS(구역 면적) / CSV(통계·날짜)의 **도구군 1차 분기는 Python 규칙**, 해당 분야 자료·연산 선택 계획은 Qwen3:1.7b. 존재하지 않는 소스, 열, 행, 지원하지 않는 연산, 비수치·억제값(`[z]`)은 안전 중단. CSV 결과는 모델 계획과 함께 기록.
- `verify_multitool.py`: 실제 Train CSV 열 이름과 TPO453 일치 여부를 점검하고, GIS 1문항 + CSV 행 수 질의 1개 + TPO 날짜 차이 1문항을 원래 로컬 Ollama와 함께 실행하는 진단기.
- **인공 데이터 기준 46/46 자동 테스트 통과**(기존 GIS 회귀 포함). 질의에 명시된 TPO 식별자가 자료에 없거나 모델 필터에서 누락되면 안전 중단하고, 두 CSV 조인·비율/증감 비교는 지원하지 않는다. 단, 실제 맥북 원천자료 + Qwen의 CSV 선택·결과 정확성은 **아직 미검증**이며 다음 작업.
- 지원 형식은 CSV와 일부 영국 GeoJSON. `.xlsx`, `.ods`, `.gpkg`, PDF, IFC, LAZ는 현재 이 계산 경로에서 미지원. **Train 9문항 통합 자동 풀이 완료로 표시하지 않음.**
- 차기 우선순위: 실제 CSV 열과 식별자 대조 → Qwen 도구 계획 결과 검증 → Train 9문항의 범용 엔진 경로를 유형별로 확대. 동시에 오답·모호한 필터·단위 오류를 기록하여 선택 정확도 개선.

## 2E. v0.5 실제 Qwen 시험 및 v0.6 작업 적합성 보강 (2026-11-28)
- **실제 Mac 검증 v0.5:** Manifest 188/188(누락 0), Train 수목 CSV 3종 정상 읽기. GIS 1428/G2=0.01ha 및 수목 CSV `trees-dataset-2026-06-23.csv` 행 수 **450**은 Qwen 계획과 Python 계산이 일치.
- **실패 확인:** TPO453에 대한 *made/confirmed 날짜와 경과일* 질문에서 Qwen이 `table_date_difference`가 아니라 `table_aggregate(count)`를 선택해 **1행**을 산출. 원본 행은 일치했지만 질문 요구에는 답하지 못했음. 기존 결과 `model_choice_validated_schema_and_rows`는 잘못된 성공 표식이므로 이 사례는 **실패**로 기록.
- **v0.6 수정본:** 날짜 경과일과 데이터 행 수처럼 명확한 질문-연산 계약을 별도 확인. Qwen에게 필요한 도구를 명시하고 작업 불일치 시 최대 1회 재계획, 재시도 후에도 불일치하면 오류로 중단. 두 날짜 필드가 명시된 질문의 열 선택/순서를 대조하고, 모델 재시도 사실을 로그에 기록. 진단 스크립트가 기대 도구/실제 도구 일치 여부와 통과 수를 출력하게 함.
- **v0.6 개발환경 테스트:** 인공 데이터·가짜 계획 응답 기준 **53/53** 단위 테스트 통과. 실제 Mac의 TPO453 날짜·경과일 계산은 아직 재확인되지 않았고, 실제 Qwen이 날짜 도구를 고를지는 미검증. 기존 `outputs/train_tools.py`와 운영 데이터는 변경하지 않음.
- 다음 확인: 사용자 Mac의 `solution/verify_multitool.py` 3개 시연 재실행; 작업 적합성 3/3과 날짜 필드·값·경과일 및 Evidence 검토. Qwen이 다시 잘못 선택하면 **1행을 정답으로 간주하지 않고** 오류 로그를 조사.
- 교훈: 값/열/필터가 존재하더라도 **질문에 필요한 연산을 수행한 것은 아니다**. Test 제출 전 사용자 질의의 의도·도구·수치·근거를 별도 층위로 검증해야 한다.

## 2F. v0.6 실제 실패 → v0.7 명시 식별자 필터 강화 (2026-11-28)

- **실제 Mac v0.6 검증:** 자료 188/188, GIS 1428/G2=0.01ha와 CSV 행 수 450은 통과. 날짜 경과일 질문은 Qwen이 `TPO453`의 정확한 `reference=TPO453` 필터를 누락하여 안전 중단; 전체 2/3. 해당 날짜 결과는 **미검증**, Train 9문항 자동 해결로 계산하지 않음.
- **v0.7 수정:** 질문에 직접 등장하는 모든 식별자 패턴(예 `TPO453`)을 원본 CSV의 실제 값과 대조. **정확하게 하나의 열에서만 확인**되고 모델이 해당 필터를 누락한 경우, 엔진이 필터를 추가하고 `source_verified_filter_enforced`로 표기. Qwen 원본 계획, 실제 필터, 자동 보정 목록을 분리해 보고.
- **안전 중단:** 원본 값 없음, 둘 이상의 열에 같은 식별자 존재, 모델이 다른 식별자로 필터를 바꾸거나 잘못된 열을 지정, 날짜 연산/열/형식 불일치 시 무리하게 정답을 생성하지 않음. 특정 TPO453 계산 결과를 하드코딩하지 않았음.
- **개발 환경:** 실제 파일이 아닌 인공 데이터 기반 **57/57** 단위 테스트 통과. 기존 GIS·CSV 테스트도 유지됨. 실제 Qwen과 원천자료의 v0.7 재실행은 **아직**.
- **검증 방법:** `solution/verify_date.py`가 실패한 날짜 질문 하나만 실행, Qwen 계획과 보정 필터를 기록하고 원본 CSV의 `made_date`, `confirmed_date` 값을 독립적으로 재계산·대조. 실데이터 결과 확인 후 상태 업데이트 필요.

## 2G. v0.7 실제 실험 실패 → v0.8 식별자 열 수정 (2026-11-28)
- **v0.7 로컬 실험 결과:** TPO453 날짜 경과일 질문에서 `Model used an unverified column for identifier 'TPO453'` 안전 중단. 원본 CSV의 `reference=TPO453`은 한 행에서 실제 확인했지만, 모델이 선택한 전체 JSON 계획은 실패 당시 출력되지 않아 **틀린 열의 정확한 이름은 미확정**. Jupyter의 `SystemExit:1`은 진단기가 실패를 표시하며 종료한 결과이지 별도 계산 오류가 아님.
- **v0.8 수정:** Qwen 계획에 식별자 값은 맞지만 열 이름이 원본과 다를 경우, 선택한 **동일 CSV**에서 그 식별자 값이 단 하나의 열에 정확히 존재하는지를 확인한 뒤 열만 보정한다. `model_choice`(변경하지 않은 원본), `corrected_filters`(전후·이유), `effective_filters`, `routing_mode=source_verified_filter_column_corrected`에 보정 사실을 공개한다.
- 질문과 다른 값·복수 일치 열·존재하지 않는 식별자·중복된 잘못된 모델 필터는 자동 보정하지 않고 중단한다. 날짜 값/일수를 미리 코드에 넣지 않는다.
- `verify_date.py`는 실패 시에도 Qwen의 **실제 원본 계획을 먼저 출력**하도록 수정. 성공 시 원본 CSV의 작성일·확인일을 별도로 파싱해 Python 계산일수와 대조함.
- **개발 환경에서 인공 GIS/CSV 기준 61/61 단위 테스트 통과. 실제 Mac + 로컬 Qwen + 원본 날짜 계산 v0.8 검증은 미완료**. 따라서 TPO453 문제 해결 성공으로 아직 집계하지 않음.
- 코드 위치: 개인 `Documents/IEEE/solution`용 ZIP. 기존 `train_tools.py`, AIRTECT 운영 코드 및 원천자료는 수정하지 않음.

## 2H. v0.8 실제 Qwen 오류 → v0.9 원천자료 기반 조건 분리 (2026-11-28)
- **실제 Qwen 출력(v0.8):** 날짜 차이 연산은 맞았지만 `filters=[{start_date=TPO453},{end_date=TPO453}]`, `start_column=start_date`, `end_column=end_date`를 잘못 선택. 원본 CSV에서 질문 식별자는 `reference=TPO453`, 질문의 날짜 필드는 `made_date` 및 `confirmed_date`. `Multiple model filters ... conflict with source evidence` 오류로 **안전 중단**, 날짜 정답은 **미계산**.
- **근본 문제:** 단일 생성 모델에게 행 선택 조건과 날짜 필드 선택을 한 번에 맡기면서, 실제 소스 속성/질문의 의미와 모델의 필드 이름을 검증하지 않음. 정확한 레코드/열을 선택하는 작업은 모델 생성문보다 원본 데이터 우선 정책이 필요.
- **v0.9 변경:** (1) 모델이 같은 질문 식별자 값을 여러 잘못된 열에 쓴 경우, CSV에서 그 값이 정확히 한 열에만 존재하고 모델의 조건이 전부 이 유일한 검증 필드와 불일치할 때만 이를 **한 개의 검증 필터로 대체**; (2) 질문에서 서로 다른 날짜 열 두 개를 명시하고 스키마에 유일하게 매칭되면 모델의 날짜 열 선택을 그 두 열로 교정; (3) 두 교정 모두 원본 모델 계획, 제거한 잘못된 필터, 보정된 날짜 열 및 실행 조건을 **서로 분리해 기록**; (4) 복수 원천 후보, 모호한 필드, 상충되는 값, 날짜 형식 오류는 계속 실패 처리.
- 기존 `solution/verify_date.py`에서 Ollama 호출 **전에** 원본 TPO453 일치 행 수와 `made_date`/`confirmed_date` 값을 출력하도록 하고, Qwen 계획 오류는 traceback 대신 검토 필요 메시지로 표시.
- **단위 테스트: 64/64 통과**. 실험에서 관찰한 두 개의 잘못된 식별자 필터 + 두 개의 잘못된 날짜열을 재현한 합성 테스트 포함. 이 성공은 실제 Qwen/실제 수목 CSV의 날짜 계산이 완료됐다는 의미가 아니며 **로컬 재시험이 필요**.
- 유지 원칙: 문제별 정답 상수 하드코딩 금지, 원본 데이터 읽기 전용, AIRTECT와 분리, Test 답안과 원천자료를 공개 GitHub에 업로드하지 않음.
- 다음 의사결정: 동일 TPO 질문을 v0.9 한 번 검증한 뒤, 반복적인 특정 사례 패치보다 **질문-작업 계약 / 원본 데이터 스키마 / 도구 선택 평가를 구분한 9개 Train 유형 진단표**로 범위를 확장.

## 2I. v0.9 실모델 계획 성공·도구 필터 검증 실패 → v1.0 정규화 (2026-11-28)

- **Mac 실측 v0.9:** TPO453 조회 파일에서 `reference=TPO453` 1행, `made_date=2018-04-20`, `confirmed_date=2018-05-25` 확인. 별도 달력 계산상 두 날짜 차이는 **35일**(시작일 제외).
- **Qwen 원본 계획:** `operation=table_date_difference`, `source_id=SRC_5b6ce878f23c`, `filters=[{column:reference, equals:TPO453, match_count:1}]`, 시작/종료 `made_date`/`confirmed_date`, 형식 `%Y-%m-%d`. 이전 v0.8과 달리 **자료·연산·열 선택은 정확**했음.
- **실패 지점:** 계산용 `table_tools._validate_filters`는 각 필터를 `{column, equals}`로만 허용. Qwen이 후보 설명의 `match_count`를 실수로 복사해 `Each filter must contain only 'column' and 'equals'`로 중단. **v0.9 엔진 경과일 계산은 아직 통과하지 못함.**
- **v1.0 수정:** 실행 전 모델 필터에서 `match_count` 설명 메타데이터만 분리하고 `stripped_model_metadata`에 기록. 원본 `model_choice` 보존, 실제 실행 필터에만 엄격한 두 필드 적용. 모델 건수는 계산 결과로 사용하지 않고 SourceManifest 기반 원본 조회의 검증 건수와 별개로 기록. 예상하지 못한 필터 키는 계속 차단. 잘못된 날짜 필드/식별자 복구 로직은 유지.
- **독립 합성 테스트 69/69 통과**, v0.9 실측 문제를 모사한 메타데이터 포함 필터, 모델이 잘못 주장한 건수, 알 수 없는 필드 거부, 잘못된 열 보정 테스트 포함.
- **v1.0 실제 Mac 재실행 미완료.** 성공 기준은 `table_date_difference` 엔진 결과 `made_date=2018-04-20` → `confirmed_date=2018-05-25`, **35일**, 원본 CSV 독립 대조 통과. 해당 결과 전에는 날짜 문제를 성공으로 집계하지 않음.
- 재실행: `IEEE/solution`에 v1.0을 병합하고 Jupyter Kernel Restart 후 `solution/verify_date.py` 재실행. Qwen 원본/메타데이터 제거/실제 필터/원본 재계산을 함께 확인.

## 2J. v1.0 실측 완료, v1.1 XLSX·ODS·GeoPackage 확장 (2026-11-28)

### 실제 맥북에서 확인된 v1.0 결과
- `trees-dataset-2026-06-23.csv`에서 `reference=TPO453`은 정확히 1행. `made_date=2018-04-20`, `confirmed_date=2018-05-25`.
- 실제 Qwen 계획: `table_date_difference`, 정확한 Source_ID·필터·날짜 필드 선택. `routing_mode=model_choice_validated_schema_and_rows`; 필터·날짜 필드 자동 보정 없음.
- 원본 CSV와 Python 엔진의 경과일 **35일**(시작일 제외) 독립 대조 통과. 따라서 **GIS 면적 + CSV 날짜**라는 Train 유형 2개를 실제 로컬 파이프라인으로 검증 완료. 추가 예제 CSV 행 수 450건도 별도 통과.
- 남은 Train 7개 유형까지 자동 해결했다고 주장할 수 없음.

### v1.1 개발 파일 및 테스트
- 새 `solution/workbook_tools.py`: XLSX와 ODS ZIP/XML을 **읽기 전용으로** 열어 시트·셀·레이블 검색 및 정확한 A1 주소를 반환. 차이·증가율·비중·백분율포인트·합계·비율·복수 항목 증가 순위를 **실제 셀 값으로 계산**. 임의 실행 코드/수식 생성 금지.
- **XLSX는 저장된 수치 캐시의 소수 정밀도**, **ODS는 저장된 `text:p` 표시 문자열**을 사용하도록 명시적으로 분리. `[z]`/빈값을 0으로 변환하지 않고 거부. ODS의 스타일만으로 렌더된 표시값은 XML 텍스트와 다를 수 있으므로 LibreOffice의 실제 화면 표시와 별도 대조 필요.
- 새 `solution/gpkg_compare.py`: CSV와 GeoPackage의 기준열을 읽기 전용으로 조회해 값 집합 차이·중복·누락을 판단. 실제 참조값 비교는 독립적인 검증 스크립트에서 실행.
- 새 `solution/verify_workbooks.py`: 실제 Train의 에너지 `.xlsx`, 교통 `.ods`, `[z]` 사례, 수목 `.csv`↔`.gpkg` 원천자료를 이용하는 4개 검사. **검증 스크립트에만 Train 근거 셀 주소가 명시됨**; 도구 내부에는 답/셀 주소 하드코딩 없음.
- 기존 GIS/CSV 단위 테스트 보존 + 합성 XLSX/ODS/GeoPackage 데이터 테스트. **89/89 자동 테스트 통과**(기존 69 + 신규 20).
- **검증 한계:** 89건은 합성 파일·가짜 입력 기반 자동 테스트이며, 실제 맥북의 XLSX·ODS·GPKG 원천파일 4개 검사는 사용자 Jupyter 재실행 전이다. ODS의 앱 화면 표시값과 XML 텍스트의 동일성도 미확인. 이 결과만으로 신규 7문항의 정답 처리를 주장하지 않는다.
- **최우선 다음 단계:** v1.1 파일을 맥 `~/Documents/IEEE/solution`에 병합 → Jupyter 커널 재시작 → `runpy.run_path(str(project / "solution" / "verify_workbooks.py"), run_name="__main__");` 실행하여 4개 결과 확인 → 차이가 나면 원본 셀/시트/값 정책별 원인 파악.
- **그다음 개발:** 헤더·시트·셀 의미를 이용한 **질문 → Workbook 셀 주소/계산식 선택 라우터**와 질문의 연산 적합성 검증, CSV-GPKG 비교 라우터 추가. 실제 Train 9문항 전원 같은 엔진으로 자동 재실행은 후속 목표.

## 2K. 2026-11-29 · v1.2 사례 색인·Train 평가 통합 실행기

**배포 경계:** 로컬 `~/Documents/IEEE/solution/`용 ZIP 산출물. 공개 GitHub에는 **코드가 아닌 개발 현황만** 기록. 사용자의 Mac 원본 `solution` 폴더는 아직 v1.2로 자동 갱신되지 않았음. AIRTECT 서비스 및 `IEEE/data` 원본은 변경하지 않음.

- 기존 v1.1 GIS·CSV·XLSX·ODS·GeoPackage 파서와 계산기 유지. 새로운 계산식을 임의로 추가하거나 Train 문제별 정답을 하드코딩하지 않음.
- `case_index.py`: 분야·`Case_ID`별 소스 후보 색인. 제공된 Test.csv/SourceManifest.csv로 **600문항, 161개 사례**, Train.csv로 **9문항, 3개 사례** 재확인. Test 원천자료 읽기 범위·Train 원천자료 읽기 범위를 명시적으로 분리.
- `question_planner.py`: 질문 문구·제공 파일 확장자에 기반한 보수적인 *규칙 기반 임시 업무 분류*; Test 질문은 생성 모델에 전송하지 않으며 학습·미세조정·pseudo-label로 사용하지 않음.
- `run_train.py`, `evaluation.py`: 지원된 GIS 면적·CSV 날짜 작업만 기존 단일 Qwen3:1.7b + Python 도구에 연결. Train 기준답안은 **모든 추론이 끝난 후에만** 별도 로드하여 명시적인 수치·날짜·근거 요소를 비교. 그 외 문제는 `unsupported_router`로 남김. 아직 전 문항 동일 수준의 자동 정답 생성 없음.
- `run_pipeline.py`: 진단을 한 번에 실행하여 개인 `IEEE/results`에 `case_index.csv`, `coverage_report.csv`, `coverage_summary.json`, `train_evaluation.csv`, `train_trace.jsonl`을 생성. Test 문제 원문이나 원천자료 자체는 보고서에 복제하지 않음.
- **실제 제공된 Test 600문항에 대한 메타데이터 진단 결과(정답률 아님):** `workbook_analysis` 108, `document_evidence` 56, `specialized_or_mixed` 92, `mixed_or_unknown` 344. 질문 표현과 참고자료 확장자만으로 한 보수적 분류이므로 **344건은 실패 건수도, 풀이 불가능 건수도 아님**.
- **실제 제공된 Train 9문항에 대한 실행 계획:** 기존 자연어 라우터로 Qwen 호출 가능한 유형 2개(GIS 면적·CSV 날짜), 셀 바인딩·복수 파일 분석 연결이 필요한 7개. **v1.2 로컬 실제 Qwen 호출 결과는 아직 사용자 Mac에서 재실행 전**; 이전 v1.0에서 확인한 2개 Train 유형의 성공과 구분.
- **새 통합 회귀 테스트 98/98 통과:** v1.1의 89개 테스트 + 신규 9개(분리·색인·사후평가·보고서/경로 정책·합성 데이터 라이브 실행). 실제 원본 188개 중의 XLSX/ODS/GPKG 신규 4개 현장 검증은 사용자 실행 전.
- **사용방법:** v1.2 ZIP의 `solution` 내용만 Mac `IEEE/solution`에 병합, Kernel Restart, Jupyter에서 `from run_pipeline import main; main(["--mode","all","--live-train"])` 호출. Qwen 응답 실패는 개별 행에 오류로 기록하고 나머지 진단은 계속 진행.
- **다음 결정:** 각 161개 사례의 공통 읽기/검색을 고도화하고 `mixed_or_unknown`부터 자료의 핵심 형태·질문 연산을 정확히 파악. 다음으로 문서 추출·근거 검색, XLSX/ODS 자동 셀 선택, CSV↔GeoPackage 자연어 매핑을 우선 검토. 무엇을 개발하든 Train 재현성 측정과 공식 Test 제출의 실제 점수를 분리 기록할 것.

## 3. 일정 및 완료 기준
| 기한 | 우선 목표 | 완료 판정 |
|---|---|---|
| **11/28–11/30** | SourceManifest 기반 188개 파일 목록·형식·경로 검증; 기존 GIS 함수를 대체할 범용 도구 테스트; 추가 승인 데이터의 필요성 판단 | 파일 현황 보고서, 오류 목록, 신청 여부·근거 |
| **12/01–12/02** | Train 9문항을 *동일한* 라우팅/도구 시스템으로 다시 수행; 스코페/리브네 두 시나리오 비교 | 9개 독립 답안·출처, 계산/실패 사례 로그, 도시별 데이터·전문가 확보 조건 |
| **12/03** | 분석 결과·한계·2개 도시 업무 구조 검토 | 도시 선정 또는 선정 조건 명시, 팀 역할·데이터 계획 정리 |
| **12/04–12/09** | Test 600문항 처리 범위 확대, 파서 우선순위에 따라 도구 추가, 최초 유효 제출 시도, IEEE 제안서 본문 작성 | 제출 파일 형식 검증 및 1차 Zindi 접수 결과 기록, 서술형 초안 |
| **12/10–12/13** | 오류 유형별 보정, Evidence·단위 검수, 2차 제출 최적화, IEEE Funding Portal 접수 | Test ID 600개 각각 정확히 1회, Evidence 600개, 제출 리포트 및 신청 확인 |

**최종 마감:** 2026-12-13 23:59 EST = 2026-12-14 13:59 KST(한국 표준시). 단, 마지막 시간 직전 업로드는 피한다.

## 4. 공식 제출물과 별도로 보유할 파일

### Zindi 최초 제출 — 실제 업로드
- `Submission.md`: `SampleSubmission.md` 형식을 그대로 사용. UTF-8. Test 600개 ID 각각 1회, 해당 답변 1개, `### Evidence` 섹션 1개 이상.
- **초기 제출에서** `StarterNotebook.ipynb`나 `train_tools.py`, 원천자료 ZIP을 함께 업로드하는 것은 기본 요구가 아니다.
- 최대 하루 1회, 전체 20회 제출. 마감 전 최종 평가 대상으로 2개 제출본 선택.

구조 예시 (실제 Test ID와 답안 사용 금지):
```md
# Submission

## <TEST_ID_FROM_CSV>
The calculated value is X, subject to the stated source conditions.

### Evidence
- SRC_example | filename.geojson / properties.field=example; EPSG:27700 | area computed from the original polygon
```

### 상위권·별도 코드 요청 시 재현성 검증
- `src/` 또는 `outputs/`의 파서·검색·GIS/계산 도구·도구 선택/답안 생성 코드와 실행 엔트리포인트
- 모델 이름·파라미터·가중치 획득 방법, 필요한 패키지·버전 및 잠금 파일, 오프라인 실행 요건
- 라이선스·SourceManifest 근거, 계산 근거/비생성 전처리 인덱스 생성 절차
- Ubuntu 24.04 LTS + RTX 4090 기준 재현 절차와 모델 호출/토큰 로그
- 운영진 안내에 따른 코드 제출(상위권 재현성 요청은 48시간 기한 안내. 대회 도중 별도 조사 요청은 더 짧을 수 있음)

### IEEE 서술형 제안서 — Funding Portal
- 선택 도시의 문제·사용자·서비스 시나리오
- 기술 구조(GENIE 사용 계획, 오픈소스 LLM, 전문 도구, 사람 승인)
- 영향·정량 검증, 데이터 접근·라이선스·프라이버시, 일정·예산
- 팀 구성·구현 경험·필요 전문 인력·현지 협력
- 포털의 실제 문항/길이에 맞게 작성, 도시 시제품 완성을 기존 성과로 표현하지 않음

## 5. 차별화 방법: 'AI 사용 여부'보다 검증 실패를 줄이는 방식

1. **원천 형식에 맞는 실제 계산:** 좌표계·면적·거리·GTFS 시간표·IFC 공간·에너지 단위별 전문 연산 사용.
2. **계산과 문장 생성의 역할 분리:** Qwen이 숫자를 지어내지 않고 계산 도구의 결과만 설명.
3. **근거 정확성:** Source_ID만 나열하지 않고 실제 속성·좌표계·페이지·행·필터·산식을 locator에 남김.
4. **실패를 숨기지 않음:** 누락·불일치·중복 구역·잘못된 경계·자료의 적용범위를 구분, 부정 답변에도 근거 기록.
5. **검증 비용 최적화:** 파일 메타데이터 인덱싱과 결정론적 계산은 로컬 비생성 도구 처리; 단일 LLM 호출 수/토큰 예산 관리.
6. **미지 데이터 재실행:** 특정 Test ID 정답/탐색 경로를 저장하는 것이 아니라 동일한 읽기·연산 절차를 재적용.

**제안서 심사에서의 추가 차별화:** 실제 행정 담당자의 작업 이전/이후를 비교 가능한 최소 서비스, 인간 검토·승인 및 기록 구조, 파일/규정 출처가 있는 오류 처리. 화려한 UI보다 검증 데이터와 실증 파트너가 중요하다.

## 6. 11월 30일 추가자료 제안 판단
- Zindi 추가 데이터는 **시험용 공개 자료**에 대한 제안이다. `zindi@zindi.world`로 제목 `GenAI for Good Challenge: Dataset proposal`, 데이터 URL·버전·라이선스·용도를 제출. 운영진 승인 전 사용 불가. 승인된 데이터는 모든 참가자에게 공개.
- **현 단계 결론: 리브네의 일반적인 공사비·에너지 계산 기준 자체를 Zindi 추가 데이터로 요청하지 않는다.** 600문항의 특정 데이터 공백과 연결된 공개 출처·버전·라이선스를 지정하지 못하면 기술시험과 무관한 요청이 될 수 있다.
- 11/30 전까지 `AllowedDatasets.csv` 및 Train·자료 목록으로 특정 누락 여부를 확인. 필요와 적합한 공개 자료가 명백할 때만 개별 데이터 신청.
- 리브네 시제품에 필요한 우크라이나 성능기준·지역 공사비·실측 에너지 진단 사례·요금/금융/보조금은 **IEEE 도시 제안서에서 실제 데이터 접근·전문가 검증 요구 조건**으로 명시한다. 신청 가능 자료가 없으면 이를 '미확보/협의 필요'로 명시한다.

## 7. 분리 원칙
- 이번 공모전 개발은 `IEEE` 프로젝트의 독립 파이프라인으로 추진. AIRTECT 운영 환경은 건드리지 않음.
- 성능 검증 이후, 권리·라이선스·도시 데이터의 용도 제한을 검토해 일반 도구를 AIRTECT에 연동할지 별도 결정.
- 본 **공개** GitHub에는 Test 문제 원문, 원천 파일 원본, Test 답안, 비공개 모델/운영 키, 제출용 풀이 코드를 게시하지 않음. 내부 실행 파일은 개인 `Documents/IEEE`에서 관리.
- Zindi 약관은 최종 수상 코드 권리 양도 조건을 포함하므로 미공개 운영 코드와 분리하고 팀원 외부 코드 공유 제한에 유의.

## 공식 자료
- https://zindi.world/competitions/GenAI-for-Good-Challenge
- https://zindi.world/competitions/GenAI-for-Good-Challenge/data
- https://zindi.world/competitions/GenAI-for-Good-Challenge/discussions/35998
- https://ieeeht.org/wp-content/uploads/2026/11/FAQ-_-GenAI-for-Good-Challenge_-Cities-Edition.pdf
