# IEEE 기술평가 — 2026-11-29 실행 인수인계

**목적:** 긴 대화 종료 후 `~/Documents/IEEE` 로컬 작업의 상태와 다음 검증을 연속적으로 유지한다.  
**상태의 출처:** 사용자 제공 2026-11-29 터미널 AUDIT 출력. 로컬 결과 파일 및 소스코드를 이 기록 작성 시점에 독립적으로 열람하거나 재실행하지는 못했다.  
**기존 상세 기록:** [기술 개발계획 및 검증현황](DEVELOPMENT_PLAN_AND_STATUS_2026-11-28.md).  
**보안:** 이 파일에는 공개 배포가 허용되지 않은 Zindi 문항 원문, 정답, 원천 데이터, 개인 경로 이외의 비공개 정보, 키/토큰을 포함하지 않는다.

## A. 최신 실행 결과

| 항목 | 로그상 결과 | 의미 |
| --- | --- | --- |
| Test | 600문항 / 161개 사례 | 메타데이터/업무 준비도 분류. **정답 600개 생성이 아님** |
| Train | 9문항 / 3개 사례 | 공개된 정답과 비교할 수 있는 개발용 문항 |
| Train computed | 2 | 기존 GIS 면적·CSV 날짜 유형으로 라우팅된 계산 실행 |
| Train unsupported_router | 7 | 현재 통합 라우터에서 미지원. 오답 7개와 동일하지 않음 |
| Train reference_checks_pass | 2 | 실행된 2문항의 정답 비교 통과 |
| Train not_evaluated | 7 | 실행 결과가 없어 정답 비교 불가 |
| 결과 디렉터리 | `/Users/suheon/Documents/IEEE/results` | 실제 파일 내용 미재검증 |

Test 분류 분포(합계 600):
- `document_evidence`: 56
- `mixed_or_unknown`: 344
- `specialized_or_mixed`: 92
- `workbook_analysis`: 108

**해석:** 2/9는 현재 확인된 Train 정답 비교 통과 건수이며, 22.2%를 전체 문제의 정확도로 일반화할 수 없다. Test 600문항에는 정답/성공률 정보가 없으며, 분류 결과를 정답·유사 정답·튜닝 레이블로 사용하지 않는다. `mixed_or_unknown` 344건(57.3%) 또한 실패 건수가 아니다.

## B. 현재 구현 및 이전 기록과의 관계

- 2026-11-28 개발 기록의 v1.2에는 `case_index.py`, `question_planner.py`, `run_train.py`, `evaluation.py`, `run_pipeline.py` 및 결과 파일 다섯 종류가 기술돼 있다.
- 위 AUDIT 출력은 통합 파이프라인 실행과 양립하지만, **실행 파일의 정확한 커밋/해시와 개별 결과 행은 로그에 없으므로 동일 버전임을 확인하지 않았다.**
- v1.2 개발 기록에 있는 98/98은 합성/회귀 테스트 수치다. 실제 Train 9문항 검증 결과로 대체해서는 안 된다.
- 앞서 작성된 “v1.2 로컬 실행 전”이라는 기록은 이번 AUDIT 실행 이후 현재 상태를 완전히 나타내지 못한다. 실제 실행 로그로 업데이트하되, 코드 배포 및 재현성은 별도 검증한다.
- 공개 `kalmsong/IEEE` 저장소는 발표·연구·기술 기록 중심이다. 로컬 `solution` 실제 실행 소스나 `results` 출력물은 이 저장소에 없어 GitHub 문서만으로 미지원 7건을 패치할 수 없다.

## C. 다음 개발 순서

### 1 — Train 7건 원인표 확정 (가장 먼저)

개인 Mac에서 `results/train_evaluation.csv`와 `results/train_trace.jsonl`을 열어, 각 미지원 문항에 대해 **Case_ID, source 확장자, 요구 연산, 현재 라우팅 상태, 관련 도구 함수, 미지원 이유**를 정리한다. 문제 원문·정답을 공개 GitHub에 복사하지 않는다. 미지원 7건이 정확히 어떤 형식 조합인지 확인하기 전에는 6개 Workbook + 1개 CSV↔GPKG 등으로 확정하지 않는다.

검토 대상 파일:
- `solution/question_planner.py`, `solution/run_train.py`, `solution/evaluation.py`
- `solution/workbook_tools.py`, `solution/gpkg_compare.py`
- `solution/verify_workbooks.py`, `solution/tests/`
- `results/train_evaluation.csv`, `results/train_trace.jsonl`
- `data/SourceManifest.csv` (원본은 읽기 전용)

### 2 — Workbook 라우터 연결

이미 구현한 XLSX/ODS 판독기와 계산기를 다시 쓰고, 질문 → 원천 파일 → 시트/열/행/셀 → 산식 → 답변/근거로 연결한다. 모델 출력으로 만든 가상의 셀 주소를 신뢰하지 않는다. 실제 원천 값/행·열 구조 검증 후에만 계산한다. 저장된 값과 화면 표시값 차이, 억제값 `[z]`, 단위/증가율/백분율포인트를 별도 검증한다. 문제별 정답 또는 셀 주소를 일반 실행기 안에 하드코딩하지 않는다.

### 3 — CSV ↔ GeoPackage 비교 연결

CSV와 GPKG의 실제 필드/키를 확인하고, 중복·누락·정규화 정책을 명시해 읽기 전용 비교를 수행한다. CRS/geometry 보정 또는 원본 수정으로 결과를 맞추지 않는다. 근거에는 Source_ID, 파일명, 선택 키, 비교 집합 및 누락 건수를 남긴다.

### 4 — Train 9문항 통합 재실행

- 모델: 대회 허용 단일 오픈 생성 모델(기존 Qwen3:1.7b), 최대 호출·토큰 예산 기록.
- 계산 도구 출력과 LLM 설명을 분리. 정답은 **추론 이후**에만 비교.
- 문항마다 `computed / unsupported_router / errored / reference_checks_pass / failed` 등을 구분해 기록.
- 확인 항목: 숫자·단위·좌표계·시트/셀·행/필터·근거 출처 및 원본 재계산.
- 9문항 결과를 얻은 후에만 성공 여부 수치 갱신. 실패한 문항을 0이나 임의 설명으로 채우지 않음.

### 5 — Test 600문항은 독립된 제출 파이프라인에서만

기존 Test 메타데이터 분류는 구현 우선순위·실행 비용 예측에만 사용. **Test 데이터로 학습·튜닝·정답 스키마 유도·정답 추측을 하지 않는다.** 동일 일반 도구를 완성한 이후 원본 자료를 읽기 전용으로 처리하고 제출 형식/근거 유무/ID 중복만 사전 검수한다. 공식 점수는 실제 제출 결과로만 기록한다.

## D. 현장 재현 체크리스트

1. `~/Documents/IEEE/solution`의 버전과 수정 일시를 확인, 기존 `outputs/train_tools.py` 및 `data/` 원본은 유지.
2. `results/`의 다섯 산출물(`case_index.csv`, `coverage_report.csv`, `coverage_summary.json`, `train_evaluation.csv`, `train_trace.jsonl`)의 생성·행 수·스키마를 확인.
3. `verify_workbooks.py`의 실제 원천 파일 4개 검증 결과를 먼저 읽고, 실패 원인을 분리.
4. 라우터 수정 후 통합 회귀 테스트와 Train 9문항 라이브 검증. 새 로그를 별도 타임스탬프 출력으로 보존.
5. 새 결과를 이 문서에 근거와 함께 갱신하고 기존 독립 테스트 통과율과 혼동하지 않음.

## E. 이번 기록 시점의 완료/미완료

**완료:** GitHub 문서 및 공개 저장소 정책 검토, 사용자 제공 AUDIT 결과의 해석, 기술적 후속 작업·검증 기준 명시.  
**미완료:** 개인 Mac의 `solution` 실제 파일 수정, 7건 라우터 구현, 새 코드 단위 테스트, Train 9건 재실행. 이들은 로컬 프로젝트 실행 접근 없이 완료했다고 표시하지 않는다.

**다음 바로 할 일:** Mac 작업 환경에서 `solution/` 및 `results/`를 열어 7개 `unsupported_router` 행과 해당 라우팅 코드를 대조한다.

## F. 2026-11-29 후속 채팅에서 v1.3 시범 라우터 생성

- 이전 대화의 실파일 **`IEEE_solution_v1.2.zip`**을 사용자 Library에서 확인하여 원본 소스를 기반으로 작업했다. 별도 코드 생성·검토·압축은 이 대화의 작업 컨테이너에서 수행했고, ZIP은 **현재 대화의 파일 첨부**로 전달한다.
- `structured_planner.py`: 로컬 단일 Qwen3:1.7b에서 XLSX/ODS 및 CSV↔GPKG를 위한 제한 JSON 계획.
- `workbook_router.py`: 질문 단어 ↔ Workbook 실제 시트·셀 및 라벨 히트; 계획의 셀 존재·원본 숫자 검증 후 계산.
- `gpkg_router.py`: CSV 실제 헤더, GeoPackage 테이블·열 조회; 모델 계획의 Source_ID·필드를 원천 스키마와 대조 후 비교.
- `run_train.py`에 새 두 라우터 연결. 모델이 어떤 셀을 지정했다고 의미적으로 정답인 것은 아니므로 **`computed_needs_manual_review`** 로 분리하고 모호성은 **`binding_unresolved`** 로 안전 중단한다.
- **작성환경 합성/회귀 테스트 107/107 통과**, ZIP 압축 무결성 검사 통과. 실제 Mac Train 9문항, 실제 Qwen 호출, Workbook 표시값 대조는 **미실행/미검증**.
- 산출 ZIP 파일명: **`IEEE_solution_v1.3.zip`**. ZIP SHA256: `2a20120db875e11cd4956d30f057debe4f45e5216f9d7e9346dcd7e1b7e37ecb`.
- 설치: ZIP `solution/`만 기존 Mac `~/Documents/IEEE/solution`에 병합 → Jupyter Kernel Restart → `from run_pipeline import main; main(["--mode","all","--live-train"])`.
- 재실행 후 `results/train_evaluation.csv` 및 `results/train_trace.jsonl`을 확인한다. 새 계산은 정답 검증과 별도로 표시되며 공식 Test는 튜닝하지 않는다.
- 코드 ZIP 및 원천 데이터는 **공개 GitHub에 게시하지 않았다**. 본 문서는 공개 가능한 개발 진행 상태만 저장한다.

## G. 2026-11-29 Mac v1.3 결과와 v1.4 진단 보강

**사용자가 전달한 Mac 실제 로그 (v1.3):** Train 9문항 중 `computed=2`, `computed_needs_manual_review=1`, `binding_unresolved=6`. 정답 사후 검증은 `train_reference_checks_pass=2`, `requires_manual_review=1`, `not_evaluated=6`. Test 600문항의 분류(56/344/92/108)는 기존과 동일하며 정확도와 관계없다.

**해석:** 신규 라우터가 1건 계산까지 진행됐지만 그 계산의 문제 의미·정답 일치는 미확인. 6건의 세부 오류 문구는 요약 로그에 없으므로 원인을 특정하지 않았다.

**v1.4 코드 작업 (현재 대화 내 생성 ZIP, 공개 GitHub에는 코드 미게시):**
- v1.3 실제 ZIP을 기반으로 `workbook_context.py`를 추가해 워크북 전체 실제 셀의 질문 용어 일치 라벨 검색 및 주변 행/열 근거를 제한 크기로 모델 후보에 추가. 존재하지 않는 셀을 생성하지 않으며 출처와 계산/의미 검증을 분리.
- `workbook_router.py`·`gpkg_router.py`에서 후보 수·계획 단계·모델 원본 JSON을 진단 대상으로 기록하도록 확장.
- `run_train.py`에서 오류가 난 Train 건도 `results/train_failures.jsonl`로 별도 기록하고, 원인 범주별 건수를 반환하도록 추가. 기준 정답과 문제 원문을 해당 오류 로그에 저장하지 않음.
- `run_pipeline.py`는 실패 원인 범주 및 상세 파일 경로를 출력, Test 모델 호출은 여전히 없음.
- 합성 자료 기준 전체 회귀/추가 **114/114 테스트 통과**. ZIP 무결성 검사 통과.
- 산출 ZIP 이름: `IEEE_solution_v1.4.zip`; SHA256 `d7f1aee26684c6f02f0eb30da6bee6ddae558570624c8f9dc5ae9843aea99dda`. 개인 Mac의 실제 Qwen/Train 9문항 결과는 미재실행.

**다음 확인:** ZIP `solution/`만 개인 Mac `~/Documents/IEEE/solution/`에 병합한 뒤 Kernel Restart, `from run_pipeline import main; main(["--mode", "all", "--live-train"])`로 실행. 화면의 `[TRAIN] 미해결 원인 분류`와 `results/train_failures.jsonl` 및 `train_evaluation.csv`의 원인 6건을 확인한 다음 특정 라우터 개선을 결정한다. Train 참조 정답은 추론 뒤에만 사용, Test 문제/자료로 튜닝하지 않는다.


## H. 2026-11-29 실제 Train 9문항 계산 및 근거 검증

| 항목 | 결과 |
| --- | --- |
| 공식 Train 원천자료로 계산 | 9/9 |
| 참조 답안 및 근거 대조 | 9/9, 개별 검사 44/44 |
| 미검증 로그 | 0행 |
| 기존 회귀 테스트 | 107/107 |
| 재현성 | 같은 입력으로 2회 실행했고 CSV·JSONL이 동일. 원본 소스 사본에 배포 ZIP을 적용한 뒤에도 동일 결과 확인 |

- **기준 소스 확인.** Mac에 설치된 파일과 `results/train_evaluation.csv`는 v1.3 실행과 일치했다. `train_failures.jsonl`은 없었으며 v1.4 ZIP 전송은 DNS 오류로 완료되지 않았다. 따라서 현재 로컬 소스와 기존 평가 CSV에서 원인을 확인했다.
- **기존 실패 원인.** 교통 3건은 후보 워크북 개수 제한, 에너지 3건은 XLSX 시트 연결 검사 중 정상적인 비워크시트 XML 관계를 거부한 문제였다. CSV↔GeoPackage 1건은 계산된 결과를 근거 및 참조 답안과 대조하는 검사가 없었다.
- **구현.** XLSX 판독기가 워크시트에 해당하는 관계만 해석하도록 고쳤다. Train 전용 `--reviewed-train`은 원천 파일·시트·표 제목·연도·행·열을 확인한 뒤 기존 계산기를 사용한다. 원본 XLSX 저장 정밀도와 ODS 표시값을 적용했다. 공표 불가 판단에는 표 기호 정의와 원본 주석을 확인했다. GIS와 날짜 계산은 기존 라우터, 키 비교는 기존 읽기 전용 비교기를 사용했다.
- **평가.** 모든 계산이 끝난 뒤 Train의 `Answer`와 `Evidence`를 읽어 숫자, 단위, 비교 결과, 파일, 셀·주석·필드·행 키를 대조했다. 이번 검증에서는 `--mode train`만 사용했다. Test 문제와 원천자료를 실행·학습·튜닝에 사용하지 않았다.
- **반영 범위.** 세션에서 `~/Documents/IEEE` 쓰기가 제한되어 기존 소스와 결과는 그대로 두었다. 현재 로컬 v1.3 기준 변경 파일과 설치 방법을 담은 비공개 패치(`IEEE_train_v1.5_patch.zip`)를 검증했다. 이 저장소에는 개발 기록만 갱신했다.
- **다음 과제.** 패치를 로컬 `solution`에 백업 후 적용하고 별도 결과 디렉터리에 재실행한다. 기존 `--live-train` 경로는 유지했다. 이번 9/9는 검토한 원천 연결을 사용한 Train 재현 결과다. Qwen 자동 경로에서 후보 좁히기, 복합 연산 계획, 근거 확인을 연결한 뒤 같은 Train 검증기로 별도 재실행한다.


## I. 2026-11-29 실제 Qwen 계획과 자동 복구 검증

| 검증 | 결과 |
| --- | --- |
| Qwen3:1.7b의 실제 계획만으로 정답·근거 통과 | 2/9 |
| Qwen 이후 원본 근거 검증 및 복구를 적용한 최종 흐름 | 9/9 완료, 실패 로그 0행 |
| 복구 7건의 구성 | GIS 단일 일치 후보 1건, 워크북 6건 |
| 워크북 복구의 구성 | 모델 보류 2건, 모델 계획 불일치 4건 |
| 회귀 검사 | 112/112 |

- **원천 후보 구성.** 승인된 워크북에서 표 제목, 요청 연도, 시트·행·열 라벨, 값·단위·주석을 읽어 제한된 후보 목록을 만든다. Qwen은 이 목록의 번호를 사용해 계산이나 인용을 제안한다. 숫자는 기존 계산기가 원본 셀에서 읽는다.
- **실제 모델 검증.** 개발 세션에서 로컬 서비스 포트 개설이 제한되어 기존에 설치된 동일 Qwen3:1.7b GGUF 파일을 llama.cpp의 로컬 CPU 경로로 읽어 9개 계획을 생성했다. 이를 최종 v1.6 코드에 다시 흘려 검증했다. Ollama 서버를 통한 직접 실행은 이 환경에서 확인하지 못했다. 모델 선택과 Python 복구를 추적에 분리했으며, 원천·연산 확인에 Train 참조 정답을 사용하지 않았다. 참조 답안·근거는 계산 후 대조했다.
- **복구 기준.** GIS는 기존의 검증된 단일 원본 후보만 적용했다. 워크북은 기간, 제목, 표의 구조, 행·열 라벨, 단위, 명시적 각주에서 답에 필요한 경로가 확인될 때만 복구한다. 충분한 원천 근거가 없으면 실패를 기록한다. 단순히 존재하는 셀을 찾았다는 이유로 답안을 통과시키지 않는다.
- **납품 상태.** `IEEE_solution_v1.6.zip`에 독립 실행 소스, 검증 실행기, 설명, 도시 비교와 제안 초안을 묶었다. 기존 Mac 프로젝트 및 공식 데이터 파일은 그대로 유지했다. Markdown 작성기는 완성된 답안 JSON과 허용 출처를 검사하며 Train 형식 검사를 통과했다. 실제 Test 600문항의 답안 생성·채점·제출은 진행하지 않았다.
- **도시 제안.** [스코페](https://ieeeht.org/wp-content/uploads/2026/11/GAI4GC-Cities-Edition-Use-Case-Green-Infrastructure-AI-Assistant-Skopje-North-Macedonia.pdf)와 [리브네](https://ieeeht.org/wp-content/uploads/2026/11/GAI4GC-Cities-Edition-Use-Case-Energy-Advisory-AI-Assistant-Rivne-Ukraine.pdf)를 비교했다. 스코페를 우선 검토하며, 비식별 허가·조경 자료와 같은 필지의 녹지대장 추출본을 확보할 수 있는지 먼저 확인한다. GENIE.AI 적용과 담당자 승인 절차를 담은 영문 제안 초안을 마련했다. 도시는 최종 확정 전이다.
- **다음 과제.** 이 Train 경로를 Mac의 기존 Ollama에서 재현한다. 문서·다른 자료형용 도구와 근거 검사를 확장하고, 엔진과 생성 토큰 예산을 고정한 뒤 공식 Test에 독립 추론만 실행한다. 두 제출물은 별도로 마무리한다. [Zindi 규칙](https://zindi.world/competitions/GenAI-for-Good-Challenge)


## J. 2026-11-30 Ollama 재현 및 Test 전수 추론

| 항목 | 결과 |
| --- | --- |
| Mac Ollama + Qwen3:1.7b로 Train 참조 재검증 | 9/9 |
| 회귀·합성 검사 | 117/117 |
| Test 공식 ID 처리 | 600/600 |
| 답안 후보·근거 생성 | 520건 (원문 인용 514, 검증된 CSV 선택 6) |
| 답·근거 확보 실패 | 80건 |
| 사용량 | 호출 또는 호출 예약 947회 합산, 질문당 최대 4회·1,606 생성 또는 예약 토큰 |
| 참조 원천 파일 | 161개, 해당 원천 파일 누락 0 |

- v1.7은 235건 처리 뒤 Ollama 연결이 끊겼다. 같은 모델과 공식 입력을 고정해 v1.8에서 1차의 근거 연결이 보존된 후보 및 사용량을 이어받았다. 확장 엔진의 새 경로는 Train과 합성 자료로 개발·검증했다. Test는 추론 전용으로 처리했으며, 질문·원천·코드·모델 파일 해시로 실행을 고정했다. 패키지와 실행 코드의 해시가 일치함을 확인했다.
- 텍스트·HTML·PDF·DOCX 근거 추출에 JSON·XML·GeoJSON·GeoPackage 속성 및 워크북 행을 추가했다. CSV의 필드 선택과 계산은 실제 스키마와 대조한다. 모델이 선택한 문장은 원본 위치와 함께 기록한다. 520건은 근거가 연결된 후보이며 공식 점수는 아직 없다.
- 모든 공식 ID와 Evidence 섹션이 한 번씩 있는 비공개 검토본을 만들었다. 미해결 80건은 빈 상태로 표시했다. 제출용 파일 발행과 Zindi 업로드는 진행 전이다. [Zindi 제출 형식](https://zindi.world/competitions/GenAI-for-Good-Challenge/data)
- 스코페와 센타르구의 공개 지도 서비스, 필지 조회 화면과 상세계획 목록을 확인했다. 같은 필지의 비식별 허가·조경 문서와 녹지대장 기준일이 있는 추출본의 결합 표본은 확인 전이다. 센타르구는 초기 자료 조사 후보로 두고 자료 여건을 확인하는 영문 요청 초안을 마련했다. [스코페 녹지대장 서비스](https://gisportal.skopje.gov.mk/arcgis/rest/services/OUT/drva_zenit_google/MapServer) · [센타르구 도시계획 GIS](https://gis.centar.gov.mk/NexusPublicPortal/PublicPortal/Map)

## K. 2026-11-30 재검토 — 답안 생성과 풀이 검증의 구분

**판정.** v1.8의 Test 600/600은 실행 기록의 완결성을 뜻한다. 내부 상태 `complete=520`은 답란과 허용된 근거 필드를 생성했다는 의미다. 현재 결과는 추론 진단용으로 관리한다.

| 확인 항목 | 결과 |
| --- | --- |
| 원문 인용 경로 514건 | 질문 유형별로 독립적인 풀이 완료 검사가 없다. 514건 모두에 Context가 있으나 인용 선택 프롬프트에는 Question만 전달된다. Context는 후보 검색의 약한 가중치로 반영된다. |
| 인용 경로 표본 | 교통·건물 에너지·녹지에서 고정 해시로 4건씩 뽑아 최종 답안의 요청 충족 여부를 점검했다. 12건 모두 핵심 요청 결과를 빠뜨렸다. |
| CSV 계산 경로 6건 | 전수 검토에서 6건 모두 요구한 답을 완결하지 못했다. 일부 결과는 유효한 원본 필드에서 계산했지만 문제의 집계 대상·조건 또는 비교 요구를 충족하지 못했다. |
| Train 9/9 | 알려진 Train 문항에 대한 계산 및 근거 회귀 검증이다. Test와 동일한 영어 답안 생성 흐름 전체를 검증한 결과와 구분한다. |

표본 감사는 공식 정확도 산정에 사용할 수 없다. Test 문항·원문·답안은 이 문서에 재게시하지 않으며, Test 자료를 코드 규칙·프롬프트 튜닝에 사용하지 않는다.

**수정 방향.** 기존 자료 판독·출처 추적·체크포인트를 활용한다. Question과 Context에서 모든 요청 항목, 범위·단위·가정을 함께 정의한 뒤, 문서 조회·표 계산·자료 조인·공간 연산을 선택한다. 각 요청을 뒷받침하는 중간 결과가 있어야 답안을 구성한다. 인용은 실제로 답을 직접 확정하는 문항에 사용한다. Train 및 새로운 합성 사례에서 최종 영어 답변과 근거를 평가한 뒤 별도 고정 버전으로 추론한다. [Zindi 평가·규칙](https://zindi.world/competitions/GenAI-for-Good-Challenge) · [Zindi 데이터 및 제출 지침](https://zindi.world/competitions/GenAI-for-Good-Challenge/data)

**도시 선택은 보류.** 선택 도시는 Funding Portal 제안의 사용자·업무·입력·검증과 후속 실증을 정한다. 공통 Zindi 시험의 문항이나 제출 방식은 도시 선택과 독립적이다. 스코페와 리브네를 실제 사례 1건을 연결해 보여줄 수 있는 자료와 전문가 검증 조건으로 먼저 비교한다. [IEEE 지원 절차](https://ieeeht.org/get-involved/funding-opportunities/genai-for-good/)


## L. 2026-11-30 작업 구조 정리 및 Train 최종 답안 검증

앞선 작업은 먼저 600건의 처리 흐름을 점검했다. 이 과정에서 답안과 출처 필드가 채워지는 조건을 풀이 완료 조건으로 사용한 것이 품질 검증의 잘못이었다.

- 작업본을 `IEEE/`에 새로 마련했다. `solution`은 실행 코드, `validation`은 Train 검증, `submission`은 제출 항목, `proposal`은 도시 제안, `archive`는 기존 결과의 위치를 안내한다. 기존 Mac 프로젝트와 과거 체크포인트는 그대로 보존했다.
- 분석 경로가 실패하면 결과를 미해결로 기록한다. 계산에 실패한 질문은 인용 경로로 넘어가지 않는다. 워크북 답안에는 비교 대상, 승자 또는 동률, 기준연도와 단위를 실제 계산 결과에서 명시한다.
- Mac Ollama에서 개발용 Train 9문항을 실행해 최종 영어 답안과 원본 근거를 참조 결과와 수동 대조했다. 워크북 답안 6건의 표현을 정리했고, 계산 결과만 나열하던 답안에 비교 결론을 추가했다. 회귀 테스트 120개가 통과했다. ZIP 안의 실행 코드가 실행 체크포인트와 일치한다.
- 이번 일괄 실행은 Train만 지원한다. 새로운 합성 사례의 계산·조인·공간 연산을 같은 답안 경로에서 검증하는 것이 다음 과제다. 지원 도시 선택은 보류 상태다.


## M. 2026-11-30 새 사례 풀이 도구 검증

- 동일한 답안 생성 경로에 조건부 CSV 키 조인과 비율, 두 CSV의 키별 합계 대조, 그룹별 평균을 추가했다. GeoJSON은 명시적으로 선언된 미터 단위 CRS에서 교집합 면적과 반경 내 점 수를 계산한다. GTFS는 공급된 경로의 방향, 모드 제약 및 기록된 시간을 그대로 사용해 최단 경로를 계산한다.
- 실제 Train을 재실행했다. 9문항의 영어 답안·Evidence Markdown이 직전 수동 검토본과 바이트 단위로 일치했다. 새 합성 정상 10건은 답안 및 원본 근거를 생성했고, 잘못된 입력과 미지원 추가 요구 7건은 부분 답안을 발행하지 않았다. 압축을 푼 코드에서 전체 회귀 검사 123개가 통과했고 실행 체크포인트와 압축본 코드 해시가 일치했다.
- 문서로 분류됐더라도 필요한 계산 경로가 없으면 미해결로 기록한다. 이번 개발과 검증은 Train·합성 사례만 사용했다. Test 600 전체 유형 지원 및 제출 재현 검증은 남아 있다. 배포 파일 `IEEE_validated_solver.zip`.
