# 개인 자료 검색
Python 3.8 이상 (표준 라이브러리만 사용). ZIP 압축 해제 후 해당 폴더에서 실행.
- `python before.py`, `python after.py`, `python extended.py`: 터미널 실행. 폴더에 sample_data, 검색어에 cell, 정렬에 name 또는 relevance 입력. recent는 extended만 지원.
- `python app.py`: Tkinter GUI 실행 (Windows 일반 Python 설치에 포함). 폴더 선택, 검색어 입력, 정렬 선택, 검색 클릭. history.json에 기록.
- `python test_search.py`: 세 버전의 9개 상황 검사. test_results.txt는 실제 실행 기록.
- common.py: 입력 검사, 읽기, 검색, 저장, 출력. before.py: 조건문. after.py: Strategy. extended.py: 최신순 확장.
- TXT는 UTF-8 사용. 하위 폴더는 검색하지 않음. 기존 history.json은 JSON 배열이어야 함.
- AI 활용: ChatGPT를 활용하여 프로그램 설계, 코드 초안, 검사 코드 및 보고서 초안을 작성하였다.
- 직접 검토 및 수정: Windows 환경에서 프로그램을 실행하고 정상 검색, 최신순 정렬, 예외 처리 및 JSON 저장을 확인하였다. AI의 수정 제안을 적용하여 GUI 정렬 선택지를 한글화하고 기존 기능이 유지되는지 재검사하였다.
- 검사 결과: 자동 검사 정상 통과(OK), GUI 검색 및 정렬 기능 정상 동작.

## 추가 검사 및 구성
- 외부 패키지 없음(requirements.txt 참조). Linux에서는 Tkinter가 OS 패키지로 별도 설치되어야 할 수 있다.
- 구성: before.py, after.py, extended.py, common.py, app.py, test_search.py, test_results.txt, README.md, requirements.txt, sample_data/biology.txt, sample_data/physics.txt, sample_data/programming.txt.
- 추가 검사: 정상 검색 후 결과 없음의 누적 저장, 오류 후 기존 이력 불변, 최신순 결과의 누적 저장을 독립적인 예상 JSON과 비교한다. 세 버전의 기존 모드 이력 바이트도 비교한다.
- 기존 Windows 검사는 학생이 수행했고, 추가 검사는 ChatGPT 실행 환경에서 수행했다. 학생의 추가 검사 재실행은 별도로 필요하다.

## AI 활용 기록 (요청 요약)
| 요청 | 채택한 제안 | 학생의 확인·수정 |
|---|---|---|
| 선택 목록에서 주제를 정하고 보고서 초안 작성 | 개인 자료 검색, Strategy 구조 | Windows GUI 검색 확인 |
| GUI 가산점 실행 방법 및 코드 수정 | Tkinter, 정렬 선택지 한글화 및 매핑 | app.py 수정안 적용, 일치도순·최신순 재실행 |
| 채점 피드백에 따라 수정 | 누적 저장 검사, 의존성 안내, 보고서 보완 | 추가 검사는 ChatGPT가 실행; 학생 재검토 필요 |

GitHub: https://github.com/ljymoon12050474-stack/Personal-Search


## GUI 실행 증빙 및 통합 검사
- 학생 Windows 실행 기록(보고서 그림 1–9): sample_data에서 cell / 일치도순 → biology.txt 2회, programming.txt 1회. programming.txt 수정 후 cell / 최신순 → programming.txt 1회, biology.txt 2회. zzz → 0건, 공백 검색어 → 오류 팝업. JSON 저장 확인.
- `python test_gui.py` (그래픽 환경 필요; Linux에서는 `xvfb-run -a python test_gui.py`): 임시 복사본에서 실제 Tkinter 검색 버튼을 호출하고 결과 표, 상태 문구, 오류 호출 및 JSON 누적을 검사한다. 기존 파일은 변경하지 않는다.
- ChatGPT 환경(Linux, Python 3.13.5, Tk 8.6)에서 실행한 결과: GUI 통합 검사 전체 PASS. `gui_test_results.txt` 참조. 오류 대화상자는 실제 표시 대신 호출 인자를 검사한다. `python test_search.py` 재실행도 Ran 2 tests / OK. 학생의 새 자동 검사 직접 실행은 미기록 상태이다.
- 추가 파일: test_gui.py, gui_test_results.txt, github_record.txt. 핵심 검색 프로그램과 GUI 구현은 기존과 동일하다.
- 실제 입력 오류 메시지: 빈 검색어 / 존재하지 않는 폴더 / 지원하지 않는 정렬 방식. 입력 검사가 저장보다 먼저 실행되므로 실패 시 이력이 추가되지 않는다.

## 저장소 활용 기록
- 공개 저장소: https://github.com/ljymoon12050474-stack/Personal-Search (main)
- 2026-11-30 ChatGPT 공개 페이지 조회에서 2개 커밋과 기존 소스, README, 검사 자료, sample_data 폴더를 확인하였다. 조회 기록은 github_record.txt 참조. 최종 ZIP의 신규 자료가 저장소에 반영되었는지는 별도로 확인해야 한다.
