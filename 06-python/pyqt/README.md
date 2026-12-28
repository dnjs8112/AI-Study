# PyQt5 실전 복습 지도

기준: Python 3.11 / PyQt5 5.15.x. 2026년 12월 실습과 질문을 바탕으로 새로 작성한 개인 학습 노트. 전체 강의 원본이나 실습 파일을 검증한 것은 아니다.

## 프로젝트 직전에는 이것만

1. [기본 구조와 오류 해결](01-core-and-debug.md): UI 파일, self, 상속, 시그널, 리소스.
2. [위젯별 API 사전](02-widget-api.md): 필요한 메서드와 시그널의 전달값을 검색.
3. [실습 코드 패턴](03-practice-patterns.md): 색상, 체크박스, 라디오, 입력검증, 메뉴, 계산기 준비.
4. [타이머·스레드·프로젝트](04-project-prep.md): 후속 AI 연계용 기초(추가 학습).

## 15분 복습

- 5분: gui.ui → gui.py → Main.py 구조와 setupUi 이해.
- 5분: clicked, toggled, textChanged, currentIndexChanged의 발생 조건과 인자 확인.
- 5분: 버튼 하나와 Label 하나를 연결해 직접 실행. 오류는 traceback 마지막 줄부터 확인.

## 프로젝트에서 필요한 기능을 찾는 순서

기능 결정 → 위젯 선택 → objectName 확인 → 발생 시그널 선택 → 전달 인자 확인 → 속성 조회/변경 → 슬롯 작성 → 테스트.

온톨로지에 비유하면 Class는 QCheckBox, Individual은 실제 체크박스, Property는 text/checked, Literal은 Java/True이다. 단, 객체지향과 OWL의 의미론은 동일하지 않으며 시그널/슬롯은 이벤트 실행 구조이다.

**전부 외우는 자료가 아니라 Ctrl+F로 찾아 쓰는 참고서다.** 프로젝트 직전에는 동작하는 작은 기능부터 완성하고 나머지는 추가한다.
