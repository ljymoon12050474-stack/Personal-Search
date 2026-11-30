# 개인 자료 검색 프로그램
Python 3.8 이상. 외부 Python 패키지 없음(requirements.txt). Windows에서는 Tkinter가 포함된 Python 설치를 사용한다. Linux에서는 OS의 Tkinter 패키지가 필요할 수 있다.

## 실행 및 구성
- ZIP 압축 해제 후 해당 폴더에서 `python before.py`, `python after.py`, `python extended.py`를 각각 실행한다. 폴더 `sample_data`, 검색어 `cell`, 정렬 `name` 또는 `relevance` 입력. `recent`는 extended만 지원한다.
- `python app.py`: 폴더 선택, 검색어 입력, 파일명순·일치도순·최신순 선택 후 검색. history.json에 누적 저장한다.
- `python test_search.py`: 정상·경계·오류 입력 9개를 세 버전에서 비교하고 누적 저장을 검사한다. `python test_gui.py`: GUI 통합 검사(그래픽 환경 필요, Linux에서는 `xvfb-run -a python test_gui.py`).
- common.py: 입력 검사·TXT 읽기·검색·저장·출력. before.py: 조건문 정렬. after.py: Strategy와 SearchService. extended.py: RecentSort 추가. app.py: GUI.
- sample_data/: biology.txt, physics.txt, programming.txt. UTF-8 TXT만 검색하며 하위 폴더는 제외한다. 기존 history.json은 JSON 배열이어야 한다.
- 검사 자료: test_search.py, test_gui.py, test_results.txt, gui_test_results.txt, student_test_results.txt, evidence/의 Windows 캡처 2장. github_record.txt는 이전 공개 저장소 조회 기록, submission_check.txt는 PDF·ZIP 구성 점검 기록이다.

## 개선 전후 검사 결과
- test_search.py 12–25행: 기존 8개 상황 × 세 버전 = 24건 모두 PASS(test_results.txt 5–28행). 확장 후 기존 검사를 그대로 다시 실행한 결과도 동일하다.
- 최신순 3건(test_results.txt 29–31행): before·after는 지원하지 않는 정렬 방식 오류, extended는 programming.txt 1회 → biology.txt 2회. 정상 결과의 name/count/mtime 및 JSON을 독립 예상값과 비교한다.
- 기존 모드의 JSON 바이트 비교(25·55행), 누적 저장과 오류 후 불변, 확장 최신순 누적(35–54행) 모두 통과(기록 32–41행). 실제 오류 메시지: 빈 검색어, 존재하지 않는 폴더, 지원하지 않는 정렬 방식. 오류 시 저장하지 않는다.
- AI 환경 실행: Linux/Python 3.13.5/Tk 8.6, 검색 검사 Ran 2 tests / OK 및 GUI integration: OK. GUI 오류 팝업은 호출 인자로 확인했다.
- 본인 Windows 재실행(2026-11-30): `python test_search.py` → Ran 2 tests in 0.495s / OK; `python test_gui.py` → GUI integration: OK. 세 정렬, 0건, 공백 오류, 정상 4회 JSON 누적 및 오류 후 불변 PASS. 실제 캡처와 화면 요약은 evidence/ 및 student_test_results.txt에 보존하였다(전체 로그 원문은 아님).

## AI 활용 및 본인 검토 기록 (OpenAI ChatGPT)
| 주요 요청 | 채택한 제안·AI 지원 | 본인 수정·검토 및 결과 |
|---|---|---|
| 주제·설계 및 코드·보고서 초안 | 개인 자료 검색, Strategy와 공통 검색·저장 구조, 초안 작성 | Windows에서 실제 검색 결과 및 history.json 확인 |
| GUI 구현·한글화 | Tkinter 및 app.py 12·27·37–48행의 선택지·sort_map 수정안 | 수정안 적용, programming.txt에 공백 추가 후 최신순 변경 확인, 일치도순·0건·오류 확인 |
| 피드백 반영 및 재검사 | 독립 예상 JSON, 실제 예외 비교, GUI 통합 검사 작성·선행 실행, 문서 보완 | Windows CMD에서 최종 검사 2종 직접 실행해 OK 확인, 캡처 제공 |
마지막 변경은 보고서·README 및 제출 구성 기록 정리이며 모든 .py 파일과 기존 실행 기록은 본인 재실행 버전 그대로 유지하였다.
출처: 프로그래밍 언어와 기초 과제 2 안내문, OpenAI ChatGPT, 본인 실행 캡처. 별도의 외부 코드·문서 인용은 확인된 자료에 없다.

## GitHub
https://github.com/ljymoon12050474-stack/Personal-Search (main, 공개 저장소)
이전 공개 페이지 조회에서 커밋 2개를 확인하였다(github_record.txt). 최신 ZIP과 저장소의 일치 여부는 업로드 후 별도 확인한다.
