# IEEE One-Click v7 — 변경 코드 백업

**소스 기준:** 2026-12-02 v6 코드 ZIP의 `solution/linked_tables.py`.

- [`solution/join_request.py`](solution/join_request.py): 질문이 **두 파일명·조인 키·두 집계·측정 열·집단을 모두 명시**할 때만 기존 계산기 입력 문법으로 정규화. 숫자·열·자료 관계 추측 금지.
- [`linked_tables.patch`](linked_tables.patch): v6의 `solution/linked_tables.py`에 들어간 **정확한 4줄 코드 추가**. 계산·원천 출처·조인 키 유일성 검사 변경 없음.
- 완전한 실행 환경/테스트/원클릭 시작기는 **사용자에게 전달한 `IEEE_OneClick_v7_20261202.zip`**에 포함. GitHub의 이 폴더만으로는 실행할 수 없음.
- 독립 재현: ZIP 압축 해제 → `python run.py check-code`, `python run.py bench-joins` 또는 시작 메뉴 2/10.
- 추가 코드는 공식 Train/Test 문제·정답·데이터를 읽지 않는다.

## 검증
- 새 합성 48건: v6 모델 비활성 0/48 → v7 48/48. 안전 보류 양쪽 16/16.
- 기존 v6 40/40 및 보류 6/6 유지; 전체 회귀 270/270.
- **공식 9 Train·600 Test의 점수/후보는 이번 버전에서 아직 측정하지 않았다.**
- 릴리즈 SHA-256: `8300333a9d1ab6f5354e09718e1e14ab6ce63fc5c6d2bbb384f1e218380b5100`.
- 자세한 검증과 한계: [검증 보고](../../docs/IEEE_ENGINE_V7_VALIDATION_2026-12-02.md).

검증 가능한 수치보다 큰 목표를 ‘완료’라고 표시하지 않기 위해, 이 소스 백업과 공식 실행 결과를 구분한다.
