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

## 12/29 추가 수업 및 실습 (12/30 정리)

| 구현하고 싶은 기능 | 참고 자료 |
|---|---|
| 위젯 속성/메서드/시그널 상세 확인 | [05 위젯 상세 사전](05-widget-deep-reference.md), [06 시그널 실행 예제](06-signal-lab.py) |
| 파일/폴더 선택, 이미지 미리보기, 링크 표시 | [07 파일 다이얼로그와 이미지](07-file-dialog-and-image.md) |
| 오류·경고·안내·Yes/No 확인 창 | [08 QMessageBox](08-messagebox.md) |
| 별도 창 열기, 모달, 입력 결과 가져오기 | [09 QDialog](09-dialog.md) |
| 직접 만든 시그널로 데이터 보내기 | [10 pyqtSignal / emit](10-custom-signal.md) |
| 키/마우스 이벤트 감시 및 차단 | [11 EventFilter](11-event-filter.md) |
| 기존 위젯 동작 변경, 상속·오버라이딩 | [12 Subclassing](12-subclassing.md) |
| 비밀번호 확인·변경 과제 전체 코드 및 테스트 | [13 실습 코드](13-lab-exercises.md) |

### 프로젝트에서 자주 헷갈리는 판단 기준

- 버튼을 눌렀을 때 동작: clicked.connect(함수). 함수 호출 괄호를 붙이지 않는다.
- 여러 체크박스 찾기: findChildren(QCheckBox)는 객체 리스트, isChecked()는 개별 객체 상태 조회.
- 사용자가 선택한 경로 받기: QFileDialog → 실제 파일 읽기/쓰기는 별도.
- 확인 후 실행: QMessageBox.question의 반환값을 QMessageBox.Yes와 비교.
- 별도 창 데이터 받기: exec_() + getter 또는 open() + accepted/사용자 정의 시그널.
- 직접 데이터 전달: pyqtSignal(타입) 선언 → connect → emit.
- 특정 이벤트 차단: eventFilter에서 대상/이벤트 종류 검사 후 True 반환.
- 단순 클릭 처리에는 이벤트 필터나 서브클래싱까지 사용하지 않아도 된다.

추가 자료는 수업 중 공유한 코드와 질의응답을 재구성한 학습 자료이며 원본 .ui 및 실제 GUI 실행 검증은 포함하지 않는다. 과제용 평문 비밀번호는 실서비스에 사용하지 않는다.
