# IEEE 풀이 엔진 v7 · 검증/인수인계 기록 (2026-12-02)

## 결론과 재현 범위
- 이번에 **실제로 해결한 문제:** 이미 지원되는 두 CSV 연결·집계도 질문 표현을 `sum and mean`, `Using A and B, join on key`, `..., joining A with B on key`로 바꾸면 v6이 모델 계획으로 넘어가 미해결되는 문제. 해당 유형의 합성 48개를 v7이 모델 없이 원본 수치와 근거 양쪽까지 계산했다.
- 독립 합성 평가: 모델 비활성 v6 **0/48** → v7 **48/48**. 안전 보류는 v6/v7 모두 **16/16**. 6개 문형×8개 독립 생성 스키마·파일명·수치의 **제한된 범위**. 전체 질문 표현 일반화, 실모델의 정답률 비교, 공식 대회 결과 아님.
- 이전 v6 자동 계산: **40/40 유지**, 지원 불명확한 요청 **6/6 보류 유지**.
- 통합 회귀/합성: **270/270**, 필수 29개 테스트 파일, Python 소스 **136개** 문법 통과. 배치 경로의 두 원본 출처 증빙 및 합성 Test 제출파일 자동 생성 금지를 별도 검사.
- 외부 모델 호출 0회. IEEE 공식 Train/Test 원본·정답 이용 **0건**, 최신 공식 Train 3/9 개선 여부·Test 101건 후보 목표 **미측정**.

## 개발 방식
- 기존 `linked_tables.calculate`의 키 무결성·중복 집계/누락·단위·증거 검사를 그대로 사용하고, `join_request.normalize`로만 질문을 정규화.
- 완전히 확인된 원본명·연결 키·두 집계·측정 열·그룹이 없으면 이 경로에서는 판단 보류 또는 기존 모델 경로 유지.
- 안전 검사 중 발견한 문제: `by district excluding ...`를 하나의 그룹명으로 받아들일 수 있음 → 그룹 식별자 문법 제한, 독립적인 출처 스키마 검증 유지.
- 새 계산기가 제공되지 않는 자료·의미를 추측하여 가짜 수치를 생성하지 않음.

## 배포 및 재현
- 전체 ZIP `IEEE_OneClick_v7_20261202.zip`: 고정 파일 **160개**(정적 해시 목록 159개). SHA-256 `8300333a9d1ab6f5354e09718e1e14ab6ce63fc5c6d2bbb384f1e218380b5100`.
- v6→v7 패치 ZIP `IEEE_v6_to_v7_Patch_20261202.zip`: 변경 정적 파일 **15개**. SHA-256 `4b6d46c6901054a7d3a1e72aecf74466d206e9db8522d91d12aa4aae0b7aec3f`.
- 전체 ZIP과 v6+패치 적용본을 **각각 새 폴더에 추출**하여 270/270 검사, 모델 없는 48/48·16/16, 이전 40/40·6/6, 패키지 SHA 매니페스트 상태 `verified` 확인. 정적 파일 160개는 양쪽 바이트가 같음.
- 초기 배포 실험에서 실행 중 생성되는 `results/code_checks.json`까지 패키지 해시를 고정해 재실행 시 해시 불일치가 발생함. **배포물에서 가변 results/를 제외하고** 소스/문서/검증 프로그램만 해시하여 재검사 통과.
- Windows: 새 폴더에 ZIP 압축 해제 → `START_WINDOWS.cmd`. Mac: `START_MAC.command` 또는 `bash START_MAC.command`. 메뉴 2=코드 검사, 9=기존 합성, **10=두 파일 조인 64개 합성 검사**. CLI: `python run.py bench-joins`.
- 기존 Mac `~/Documents/IEEE`, 제출본, 기존 실행 중 체크포인트는 **변경하지 않음**.

## 남은 실제 병목
1. 실제 원본 데이터를 이용한 **범용 Train 9문항의 재실행·독립 근거 감사**. 이전 3/9는 과거 버전이며 v7이 해결했다고 말하지 않음.
2. 문서+표+GIS 복합 자료 선택과 관계 계획, 자유로운 XLSX/ODS 시트·셀/기간·단위 의미 결합은 여전히 부분 지원.
3. 공식 Test 600문항은 추론·감사에만 사용하고, 대회 Test 결과를 규칙/프롬프트 튜닝에 이용하지 않음. 목표 101건은 근거 재현 후보 수이며 **정답률과 다름**.
4. Python 3.12, Ollama 0.40.18, 실제 Qwen 모델과 OS 원클릭 실행은 해당 환경에서 추가 검증 필요. 여기서는 Python 3.13.5 오프라인 코드 테스트.

**근거와 기록:** 대화에서 전달한 최종 ZIP 내부 `CHANGELOG_v7.md`, `validation/v7/v6_baseline_benchmark.json`, `validation/v7/v7_benchmark.json`, `validation/v7/independent_join_benchmark.py`, `docs/ISSUE_REGISTER.md`, `docs/IMPROVEMENT_LIST.md` 그리고 GitHub [진행 이력](IEEE_ENGINE_PROGRESS_2026-12-02.md), [변경 소스 백업](../engine/v7/README.md).
