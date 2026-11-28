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
- **인공 데이터 기준 42/42 자동 테스트 통과**(기존 GIS 회귀 포함). 단, 실제 맥북 원천자료 + Qwen의 CSV 선택·결과 정확성은 **아직 미검증**이며 다음 작업.
- 지원 형식은 CSV와 일부 영국 GeoJSON. `.xlsx`, `.ods`, `.gpkg`, PDF, IFC, LAZ는 현재 이 계산 경로에서 미지원. **Train 9문항 통합 자동 풀이 완료로 표시하지 않음.**
- 차기 우선순위: 실제 CSV 열과 식별자 대조 → Qwen 도구 계획 결과 검증 → Train 9문항의 범용 엔진 경로를 유형별로 확대. 동시에 오답·모호한 필터·단위 오류를 기록하여 선택 정확도 개선.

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
