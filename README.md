# 개인 자료 검색
Python 3.8 이상 (표준 라이브러리만 사용). ZIP 압축 해제 후 해당 폴더에서 실행.
- `python before.py`, `python after.py`, `python extended.py`: 터미널 실행. 폴더에 sample_data, 검색어에 cell, 정렬에 name 또는 relevance 입력. recent는 extended만 지원.
- `python app.py`: Tkinter GUI 실행 (Windows 일반 Python 설치에 포함). 폴더 선택, 검색어 입력, 정렬 선택, 검색 클릭. history.json에 기록.
- `python test_search.py`: 세 버전의 9개 상황 검사. test_results.txt는 실제 실행 기록.
- common.py: 입력 검사, 읽기, 검색, 저장, 출력. before.py: 조건문. after.py: Strategy. extended.py: 최신순 확장.
- TXT는 UTF-8 사용. 하위 폴더는 검색하지 않음. 기존 history.json은 JSON 배열이어야 함.
- AI 지원: ChatGPT로 설계, 코드 초안, 자동 검사 작성. 학생 본인의 검토 및 수정 기록은 직접 추가할 것. GUI는 화면 환경에서 직접 확인 필요.
