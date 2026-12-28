# 위젯 API 사전 (PyQt5 5.15.x)

목적별 검색용. 전체 API가 아니라 실습과 프로젝트에서 자주 쓰는 항목만 정리.

| 클래스 | 용도 | 조회 | 변경 / 조작 |
|---|---|---|---|
| QWidget | 공통 위젯 | isEnabled(), isVisible(), objectName() | setEnabled(bool), show(), hide(), setStyleSheet(str), setFocus() |
| QLabel | 텍스트/이미지 표시 | text(), pixmap() | setText(str), clear(), setPixmap(QPixmap) |
| QPushButton | 버튼 | text(), isChecked(), isCheckable() | setText(), setCheckable(), setChecked(), setAutoRepeat(), setShortcut() |
| QCheckBox | 복수 선택 | text(), isChecked(), checkState() | setChecked(), setTristate(), setCheckState() |
| QRadioButton | 단일 선택 | text(), isChecked() | setChecked() |
| QButtonGroup | 논리적 버튼 묶음 | buttons(), checkedButton(), checkedId() | addButton(), setExclusive(bool) |
| QGroupBox | 시각적 그룹/부모 | title(), findChildren(QCheckBox) | setTitle(), setCheckable() |
| QLineEdit | 한 줄 입력 | text(), displayText(), hasAcceptableInput() | setText(), clear(), setEchoMode(), setInputMask(), setValidator() |
| QComboBox | 드롭다운 | count(), currentIndex(), currentText(), itemText(i) | addItem(), addItems(), removeItem(), clear(), setCurrentIndex(), setEditable() |
| QSpinBox / QDoubleSpinBox | 숫자 입력 | value() | setValue(), setRange(), setSingleStep() |
| QSlider | 슬라이더 | value() | setValue(), setRange() |
| QProgressBar | 진행률 표시 | value() | setValue(), setRange() |
| QTabWidget / QStackedWidget / QToolBox | 페이지 전환 | currentIndex(), count() | setCurrentIndex(), setCurrentWidget() |
| QScrollArea | 스크롤 영역 | widget() | setWidget(), setWidgetResizable() |
| QFrame | 테두리 / 구획 | frameShape() | setFrameShape() |
| QListWidget | 목록 | currentItem(), count() | addItem(), clear(), takeItem() |
| QTableWidget | 표 | item(r,c), rowCount() | setRowCount(), insertRow(), setItem() |
| QMenuBar / QMenu | 메뉴 | actions() | addMenu() / addAction() |
| QAction | 메뉴 동작 | text(), isChecked() | setCheckable(), setChecked(), setShortcut(), setIcon() |
| QStatusBar | 상태 안내 | currentMessage() | showMessage(str, ms) |
| QTimer | 주기 이벤트 | isActive(), interval() | start(ms), stop(), setInterval() |

## Signal 사전

| 클래스 | 시그널 | 언제 | 슬롯 인자(self 제외) |
|---|---|---|---|
| QPushButton 등 | pressed / released | 누름 / 뗌 | 없음 |
| QAbstractButton | clicked | 클릭 확정(코드 click()도 가능) | bool checked |
| QAbstractButton | toggled | 체크 상태 변경(setChecked도 포함) | bool |
| QCheckBox | stateChanged | 3단계 체크 상태 변경 | int: 0/1/2 |
| QButtonGroup | buttonClicked | 그룹 버튼 클릭 | QAbstractButton 객체(기본 오버로드) |
| QButtonGroup | buttonToggled | 그룹 버튼 상태 변경 | 버튼 객체, bool |
| QLineEdit | textChanged | 텍스트 실제 변경, setText 포함 | str |
| QLineEdit | textEdited | 사용자 편집에 따른 변경 | str |
| QLineEdit | returnPressed | Enter (검증 조건 충족 시) | 없음 |
| QLineEdit | editingFinished | Enter 또는 편집 후 포커스 잃음(검증 조건 영향) | 없음 |
| QComboBox | activated | 사용자 선택, 같은 항목 재선택 포함 | int 기본 |
| QComboBox | highlighted | 팝업 항목 강조 | int 기본 |
| QComboBox | currentIndexChanged | 선택 인덱스 변경(코드 포함) | int 기본 |
| QComboBox | currentTextChanged | 현재 텍스트 변경(코드 포함) | str |
| QSpinBox / QDoubleSpinBox / QSlider | valueChanged | 숫자 변경 | int / float / int 기본 |
| QTabWidget / QStackedWidget | currentChanged | 현재 페이지 변경 | int |
| QAction | triggered | 메뉴, 단축키 등으로 실행 | bool |
| QAction | toggled | 체크 상태 변경 | bool |
| QTimer | timeout | 설정한 시간이 지나면 | 없음 |

Qt5 PyQt에서 콤보박스 시그널 오버로드 예:
```python
self.cboEdit.currentIndexChanged[int].connect(self.on_index)
self.cboEdit.currentIndexChanged[str].connect(self.on_text)
# ['QString']도 Qt5 문자열 오버로드 표기
self.cboEdit.currentTextChanged.connect(self.on_text)
```
중복 텍스트를 가진 항목 간 이동에서는 index만 변경될 수 있다. 사용자 입력과 코드 변경을 구분한다.

## 공통 개념 / 자주 찾는 API

- 체크박스 isChecked()는 부분 체크도 True일 수 있다. 3단계 구분은 checkState()와 Qt.Unchecked / PartiallyChecked / Checked.
- QButtonGroup은 시각적인 컨테이너가 아니다. 다중 체크용 exclusive=False, 라디오 그룹용 True.
- findChild(QCheckBox): 하나 또는 None. findChildren(QCheckBox): 자식(기본 재귀) 리스트. 레이아웃의 표시 순서가 필요하면 명시적인 리스트를 사용.
- QLineEdit.Password / NoEcho는 표시 방식이며 암호화가 아니다. text()는 실제 값, displayText()는 표시값.
- QIntValidator(0,100,self), QDoubleValidator(0.0,100.0,2,self), QRegExpValidator(pattern,self): 입력 규칙. 중간 입력 상태는 허용될 수 있으므로 제출 시 hasAcceptableInput() 확인.
- setInputMask('NNNNNN'): 영문/숫자 6개 필수. 9는 숫자 필수. placeholderText는 실제 값이 아니다.
- QAction의 메뉴바/툴바/단축키는 같은 동작을 공유할 수 있다.
- Layout: QVBoxLayout, QHBoxLayout, QGridLayout, QFormLayout. QFormLayout.labelForField(widget)는 해당 Label 위젯 또는 None.

## 문서 찾아보기

- [PyQt5 Reference Guide](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt 5.15 위젯 목록 (문서 미러)](https://qthub.com/static/doc/qt5/qtwidgets/widget-classes.html)
- [QAbstractButton (Qt5 문서 미러)](https://www.qthub.com/static/doc/qt5/qtwidgets/qabstractbutton.html)
- [QButtonGroup (Qt5 문서 미러)](https://www.qthub.com/static/doc/qt5/qtwidgets/qbuttongroup.html)
- [QComboBox (Qt5 문서 미러)](https://www.qthub.com/static/doc/qt5/qtwidgets/qcombobox.html)
- [Qt 공식 문서](https://doc.qt.io/) — Qt6의 시그널 오버로드/클래스 위치 등은 Qt5와 다를 수 있으므로 버전 확인.

API를 외우지 말고 원하는 기능 → 클래스 → 메서드/시그널 → 인자/반환값 순으로 검색한다.
