# PyQt5 위젯 상세 사전 — 속성 / 조회 / 변경 / 이벤트 / 인자

대상: Python 3.11 + PyQt5 5.15.x. 수업에서 나온 코드의 의문점을 중심으로 정리했다. 전체 Qt API 목록이 아닌 개발 중 검색할 참고서이다. Qt 5.15 문서 미러와 PyQt5 레퍼런스를 참고했으며 예제 실행은 사용자의 환경에서 확인해야 한다.

## 0. 사용법: 어떤 코드가 필요한지 먼저 결정

| 원하는 일 | 찾을 항목 | 예시 |
|---|---|---|
| 위젯을 만들기 | Class | QLineEdit |
| 특정 위젯 사용 | Instance / objectName | self.linIn |
| 현재 값 읽기 | Getter / 반환 타입 | text() → str |
| 값을 변경 | Setter / 입력 타입 | setText(str) |
| 변화에 반응 | Signal / 전달 타입 | textChanged(str) |
| 변화 후 수행할 작업 | Slot | def on_changed(self, text) |

온톨로지에서 Individual의 datatype property를 조회하듯, Qt 객체에서는 getter로 현재 속성값을 가져온다. 단, 메서드에는 상태 조회뿐 아니라 명령(예: clear)도 있으며, 모든 속성이 setter를 가진 것은 아니다.

```python
self.linIn.textChanged.connect(self.on_changed)  # 연결, 지금 실행하지 않음
def on_changed(self, text):
    print(text)  # Qt가 전달한 값
    self.lblMsg.setText(text)  # 다른 객체의 속성 갱신
```
self는 현재 Form 객체; text는 시그널이 전달하는 값. setupUi가 만든 self.linIn과 직접 만든 self.year는 같은 Form의 속성이지만 전혀 다른 데이터이다.

## 1. 공통 QWidget — 상속받아 사용

| Property / 기능 | Getter → 결과 | Setter / 조작 | 주의 |
|---|---|---|---|
| objectName | objectName() → str | setObjectName(str) | 자동 생성된 Python 변수명은 UI 재변환 전에는 변경되지 않음 |
| enabled | isEnabled() → bool | setEnabled(bool) | False면 사용자 조작 제한 |
| visible | isVisible() → bool | setVisible(bool), show(), hide() | 부모가 숨겨지면 자식도 안 보임 |
| geometry | geometry() → QRect | setGeometry(x,y,w,h) | layout 관리 시 직접 위치 설정과 충돌 가능 |
| size | size() → QSize | resize(w,h) | 창과 레이아웃에 따라 제약 |
| styleSheet | styleSheet() → str | setStyleSheet(str) | CSS 유사 문법 |
| focus | hasFocus() → bool | setFocus() | 입력창으로 키보드 포커스 이동 |
| toolTip | toolTip() → str | setToolTip(str) | 도움말 표시 |

```python
self.lblMsg.setStyleSheet('background-color: red; color: white;')
self.btnOK.setEnabled(False)
self.linIn.setFocus()
```

## 2. QPushButton / QCheckBox / QRadioButton

공통 상속 관계: QWidget → QAbstractButton → 각 버튼 클래스.

### 속성

| Qt Designer 속성 | 조회 → 결과 | 설정 | 사용 예 |
|---|---|---|---|
| text | text() → str | setText(str) | ON/OFF 글씨 |
| checkable | isCheckable() → bool | setCheckable(bool) | 토글 가능 여부 |
| checked | isChecked() → bool | setChecked(bool) | 실제 체크 상태 |
| autoRepeat | autoRepeat() → bool | setAutoRepeat(bool) | 버튼 길게 누르기 |
| autoRepeatDelay | autoRepeatDelay() → int | setAutoRepeatDelay(ms) | 반복 시작 지연 |
| autoRepeatInterval | autoRepeatInterval() → int | setAutoRepeatInterval(ms) | 반복 간격 |
| flat (QPushButton) | isFlat() → bool | setFlat(bool) | 평평한 외형 |
| shortcut | shortcut() → QKeySequence | setShortcut('Ctrl+P') | 단축키 |
| tristate (QCheckBox) | isTristate() → bool | setTristate(bool) | 부분 체크 허용 |
| checkState (QCheckBox) | checkState() → Qt.CheckState | setCheckState(Qt.Checked 등) | 0/1/2 구분 |

### 시그널: slot의 self를 제외한 인자

| 시그널 | 전달값 | 언제 | 코드로 상태 변경 시 |
|---|---|---|---|
| pressed | 없음 | 누름 | click()이면 발생 |
| released | 없음 | 뗌 | click()이면 발생 |
| clicked | bool checked | 클릭 완료 | click()은 발생, setChecked()는 발생 안 함 |
| toggled | bool checked | 체크 상태 실제 변경 | setChecked()도 변경되면 발생 |
| stateChanged (QCheckBox) | int 0/1/2 | 체크 상태 변경 | setCheckState()도 변경되면 발생 |

일반 QPushButton은 clicked의 bool이 False여도 정상이다. 체크 상태를 쓰지 않으면 인자를 생략할 수 있다. 일반 버튼의 toggled가 출력되지 않는 것은 checkable이 False여서 상태가 바뀌지 않기 때문이다.

```python
# __init__에서
self.btnToggle.setCheckable(True)
self.btnToggle.toggled.connect(self.change_state)
def change_state(self, checked):
    self.btnToggle.setText('ON' if checked else 'OFF')
```
출력 추적: 초기 False → 클릭 → True → change_state(True) → ON. 다시 클릭 → False → OFF.

3단계 체크박스는 Qt.Unchecked(0), Qt.PartiallyChecked(1), Qt.Checked(2). isChecked()는 부분 체크도 True일 수 있으므로 3단계 구분에 쓰지 않는다.

## 3. QButtonGroup / QGroupBox — 서로 다른 그룹

QButtonGroup은 논리적 관리 객체, QGroupBox는 화면의 컨테이너이다.

| 클래스 / 메서드 | 반환값 / 역할 |
|---|---|
| QButtonGroup.buttons() | 버튼 객체 리스트 |
| QButtonGroup.checkedButton() | 선택된 버튼 또는 None; 주로 배타 그룹에 사용 |
| QButtonGroup.checkedId() | 선택된 버튼 ID 또는 -1 |
| QButtonGroup.id(button) | 등록된 int ID |
| QButtonGroup.button(id) | 버튼 또는 None |
| QButtonGroup.addButton(button, id) | 버튼 등록 |
| QButtonGroup.setExclusive(bool) | 단일 선택 여부 |
| QGroupBox.findChild(QCheckBox) | 조건에 맞는 객체 하나 또는 None |
| QGroupBox.findChildren(QCheckBox) | 조건에 맞는 자식 객체 리스트(기본 재귀 검색) |

| 그룹 시그널 (PyQt5 기본 오버로드) | 전달 |
|---|---|
| buttonClicked | QAbstractButton 객체 |
| buttonToggled | QAbstractButton 객체, bool |
| buttonClicked[int] | 버튼 ID |
| buttonToggled[int, bool] | 버튼 ID, bool |

```python
self.grpYear.buttonClicked.connect(self.getYear)
def getYear(self, radio):
    self.year = radio.text()
```
그룹의 속성값을 읽는 것이 아니라 클릭된 버튼 인스턴스의 text 속성값을 읽는다. self.year를 변경해도 라디오 체크 상태가 자동 변경되지 않는다. 두 학년/성별 그룹은 분리한다. 그룹의 체크 여부를 코드로 변경할 때도 저장값이 갱신되어야 한다면 buttonToggled에서 checked가 True일 때 처리하거나 확인 시 checkedButton()으로 조회한다.

클릭 순서가 필요한 다중 선택은 self.lang 리스트에 append/remove. 현재 선택만 필요한 경우에는 매번 findChildren 또는 명시적인 객체 리스트로 검사. findChildren 순서는 화면상의 순서를 보장하지 않는다.

## 4. QLabel / 이미지 / 색상

| 기능 | 코드 | 타입 / 효과 |
|---|---|---|
| 글자 조회 | text() | str |
| 글자 설정 | setText(str) | 표시 변경 |
| 내용 삭제 | clear() | 글자 또는 이미지 삭제 |
| 이미지 설정 | setPixmap(QPixmap) | 이미지 표시 |
| 이미지 자동 확대 | setScaledContents(bool) | QLabel 크기에 맞춤(비율 왜곡 가능) |
| 정렬 | setAlignment(Qt.AlignCenter) | Qt.Alignment |
| 색상 | setStyleSheet('background-color: red') | 위젯 외형 변경 |

```python
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
pix = QPixmap('image.png')
if not pix.isNull():
    self.lblImage.setPixmap(pix.scaled(self.lblImage.size(),
                                      Qt.KeepAspectRatio, Qt.SmoothTransformation))
```
실제 파일 경로와 Qt 리소스 경로(:/icon/...) 구분. QLabel은 일반 버튼처럼 clicked 시그널을 제공하지 않는다.

## 5. QLineEdit — 조회/입력 규칙/시그널

| 속성 | 조회 → 결과 | 설정 |
|---|---|---|
| text | text() → str | setText(str), clear() |
| 표시 문자열 | displayText() → str | echoMode에 따라 결정 |
| placeholderText | placeholderText() → str | setPlaceholderText(str) |
| readOnly | isReadOnly() → bool | setReadOnly(bool) |
| maxLength | maxLength() → int | setMaxLength(int) |
| echoMode | echoMode() → QLineEdit.EchoMode | setEchoMode(mode) |
| inputMask | inputMask() → str | setInputMask(str) |
| validator | validator() → QValidator 또는 None | setValidator(validator) |
| acceptableInput | hasAcceptableInput() → bool | 검증 결과(읽기 전용) |

| 시그널 | 슬롯 인자 | 사용자 타이핑 | setText()로 값 변경 |
|---|---|---|---|
| textChanged | str | O | O |
| textEdited | str | O | X |
| returnPressed | 없음 | Enter 시 | X |
| editingFinished | 없음 | Enter/편집 후 포커스 이탈 | 직접적인 발생 원인 아님 |

입력 규칙이 있으면 Enter 및 편집 종료 신호가 제한될 수 있다. 동일한 문자열을 setText하는 경우 textChanged가 발생하지 않는다.

```python
self.btnSet.clicked.connect(self.copy)
self.linIn.textChanged.connect(self.changed)
def copy(self):
    self.linIn.setText(self.linSet.text())
def changed(self, value):
    self.lblMsg.setText(value)
```
버튼 클릭 → copy() → 입력창 text 변경 → textChanged(str) → changed(str). 클릭 시그널 자체가 textChanged로 바뀌는 것은 아니다.

EchoMode: Normal(그대로), Password(마스킹), NoEcho(표시 없음), PasswordEchoOnEdit(편집 중 표시). text()는 실제 값으로 유지되며 암호화가 아니다. 마스크의 빈자리까지 화면에 표시될 수 있으므로 검은 점 개수만으로 입력 완료를 판단하지 않는다.

### Validator

```python
from PyQt5.QtGui import QIntValidator, QDoubleValidator, QRegExpValidator
from PyQt5.QtCore import QRegExp
self.linScore.setValidator(QIntValidator(0, 100, self))
self.linPercent.setValidator(QDoubleValidator(0.0, 100.0, 2, self))
part = r'(?:[0-1]?[0-9]?[0-9]|2[0-4][0-9]|25[0-5])'
pattern = QRegExp(r'^' + r'\.'.join([part]*4) + r'$')
self.linIP.setValidator(QRegExpValidator(pattern, self))
```
정수/실수 범위는 입력 중간 상태를 허용할 수 있으므로 확인 버튼에서 hasAcceptableInput()으로 최종 검사. QDoubleValidator는 locale과 notation의 영향을 받으므로 고정 소수점 형식이 필요하면 StandardNotation 및 locale 설정을 검토한다. IP 예시는 0~255 숫자 네 개, 선행 0도 허용하는 수업 패턴이며 실제 네트워크 연결 가능성 검사와는 다르다.

마스크 예: 999999 = 숫자 6자리 필수, NNNNNN = 문자/숫자 6자리 필수, AAA = 문자 3자리 필수. placeholderText는 실제 입력값이 아니다.

## 6. QComboBox — index / text / itemData

| 메서드 | 반환 / 입력 | 목적 |
|---|---|---|
| count() | int | 항목 개수 |
| currentIndex() | int (-1: 선택 없음) | 선택 위치 |
| currentText() | str | 현재 표시/편집 문자열 |
| itemText(i) | str | 특정 항목의 글씨 |
| currentData() | Python 객체 또는 None | 현재 항목에 저장한 데이터 |
| addItem(text, userData) | str, 임의 데이터 | 항목 추가 |
| addItems(strings) | 문자열 리스트 | 여러 항목 추가 |
| setCurrentIndex(i) | int | 선택 변경 |
| setCurrentText(text) | str | 현재 문자열 설정, 편집 가능 여부에 따라 동작 차이 |
| findText(text) | int (-1: 없음) | 문자열 검색 |
| setEditable(bool) | bool | 직접 입력 허용 |
| removeItem(i), clear() | int / 없음 | 삭제 |

| 시그널 | 기본 전달값 | 발생 조건 |
|---|---|---|
| activated | int | 사용자가 선택 확정, 같은 항목 재선택 포함 |
| highlighted | int | 팝업에서 강조 |
| currentIndexChanged | int | 인덱스 실제 변경, 코드 포함 |
| currentTextChanged | str | 현재 문자열 실제 변경, 코드 포함 |
| editTextChanged | str | 편집 가능한 콤보의 편집 텍스트 변경 |

Qt5의 currentIndexChanged[str] 또는 ['QString']는 문자열 오버로드. 함수 인자 이름 index라 하더라도 전달 타입은 str이다. Qt6에서는 일부 오버로드가 제거되었으므로 버전 구분.
```python
self.cbo.currentIndexChanged[int].connect(self.on_index)
self.cbo.currentTextChanged.connect(self.on_text)
def on_index(self, index):
    print(index, self.cbo.itemText(index))
def on_text(self, text):
    print(text)
```
표시 문자열과 실제 코드/ID를 분리할 때 addItem('Python', 101), currentData() → 101.

## 7. 숫자 / 진행률 / 컨테이너

| 클래스 | 핵심 API | 신호 / 인자 |
|---|---|---|
| QSpinBox | value() → int, setRange(min,max), setValue(int), setSingleStep(int) | valueChanged[int] |
| QDoubleSpinBox | value() → float, setDecimals(int), setRange(), setValue(float) | valueChanged[float] |
| QSlider | value() → int, setRange(), setValue(), setTracking(bool) | valueChanged(int), sliderMoved(int), sliderPressed(), sliderReleased() |
| QProgressBar | value() → int, setRange(), setValue(), setFormat('%p%') | valueChanged(int) |
| QTabWidget | currentIndex(), count(), setCurrentIndex(i), addTab(widget,title) | currentChanged(int) |
| QStackedWidget | currentIndex(), count(), setCurrentIndex(i), addWidget(widget) | currentChanged(int) |
| QToolBox | currentIndex(), setCurrentIndex(i), addItem(widget,label) | currentChanged(int) |
| QScrollArea | setWidget(widget), setWidgetResizable(bool) | 스크롤바 valueChanged(int) 활용 |
| QFrame | setFrameShape(), setFrameShadow() | 외형/구분 |
| QFormLayout | labelForField(widget) → QLabel 등 또는 None | 입력창에 대응하는 라벨 조회 |

페이지는 0부터 시작하며 없는 경우 -1이 될 수 있다. QStackedWidget은 자체 페이지 전환 버튼이 없으므로 별도 버튼/메뉴 연결.

## 8. QMenuBar / QAction / QStatusBar

Designer Action Editor의 objectName은 코드와 정확히 일치해야 한다.
```python
self.action_Open.triggered.connect(self.open_file)
def open_file(self):
    path, selected_filter = QFileDialog.getOpenFileName(self, '파일 열기')
    if path:
        self.statusbar.showMessage(path, 3000)
```
QAction.triggered(bool)는 동작 실행, toggled(bool)는 checkable action의 체크 변경. setShortcut(), setIcon(), setEnabled() 등을 설정 가능. QFileDialog는 (파일 경로, 선택 필터)를 반환하며 취소 시 경로가 비어 있다. showMessage의 시간 단위는 ms.

## 9. 자료 확인 / API를 직접 찾는 방법

- [QAbstractButton 5.15](https://www.qthub.com/static/doc/qt5/qtwidgets/qabstractbutton.html)
- [QButtonGroup 5.15](https://www.qthub.com/static/doc/qt5/qtwidgets/qbuttongroup.html)
- [QLineEdit 5.15](https://www.qthub.com/static/doc/qt5/qtwidgets/qlineedit.html)
- [QComboBox 5.15](https://www.qthub.com/static/doc/qt5/qtwidgets/qcombobox.html)
- [Qt 위젯 클래스 목록 5.15](https://qthub.com/static/doc/qt5/qtwidgets/widget-classes.html)
- [PyQt5 Signals and Slots](https://www.riverbankcomputing.com/static/Docs/PyQt5/signals_slots.html)
- [Qt Meta Object 5.15](https://www.qthub.com/static/doc/qt5/qtcore/qmetaobject.html)

Qt 문서 미러는 5.15 기준이며 설치된 PyQt 세부 버전에 따라 일부 API 차이가 있을 수 있다. 아래 명령은 실제 설치된 객체를 기준으로 확인하는 방법이다.
```python
print(type(self.linIn))
print(self.linIn.metaObject().className())
print(self.linIn.textChanged.signal)
print(self.linIn.text.__doc__)
print([name for name in dir(self.linIn) if 'text' in name.lower()])
```
함수 이름을 몰라서 막히면 기능을 먼저 검색하고 상속된 클래스 문서의 All Members도 확인한다.
