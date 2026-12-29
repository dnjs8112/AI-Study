# Event Filter — 이벤트 감시, 처리, 차단
12/29 수업 기준. Insert 키는 필터 실습을 위한 예시이지 수업의 핵심이 아니다.

## 1. Event와 Signal
Event는 Qt가 객체에 전달하는 입력/화면 갱신/타이머 등의 사건. Signal은 객체가 특정 시점에 연결된 슬롯에 보내는 알림. 이벤트 처리 결과로 clicked 같은 시그널이 발생할 수 있다.
예: 마우스 누름/뗌 → 이벤트 필터 → 버튼의 이벤트 처리 → 정상 클릭인 경우 clicked → 슬롯 실행.

| 코드 | 의미 |
|---|---|
| widget.installEventFilter(self) | 위젯에 현재 객체를 필터로 등록 |
| eventFilter(self, obj, event) | 상속 메서드 재정의; Qt가 호출 |
| obj | 감시 대상 객체 |
| event.type() | 이벤트 종류(QEvent.Type) |
| event.key() | 키 이벤트의 키 값 |
| return True | 필터에서 소비하여 대상에 전달하지 않음 |
| return False | 대상의 일반 이벤트 처리로 전달 허용 |
| widget.removeEventFilter(self) | 감시 해제 |

event.key()는 키 이벤트에 대해서만 사용한다. mouse position은 마우스 이벤트에서 조회. 처리하지 않는 이벤트는 super().eventFilter(obj, event)로 넘기는 방식도 사용 가능.

## 2. 수업 코드 수정 버전
Designer: txtEditor(QTextEdit 또는 QPlainTextEdit), pushButton, label.
```python
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from gui import Ui_MainWindow

class Form(QMainWindow, Ui_MainWindow):
    ins_signal = pyqtSignal(bool)

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.txtEditor.installEventFilter(self)
        self.pushButton.installEventFilter(self)
        self.ins_signal.connect(self.changeIns)
        self.pushButton.clicked.connect(self.func)

    def eventFilter(self, obj, event):
        if obj == self.pushButton:
            if event.type() in (QEvent.MouseButtonPress,
                                QEvent.MouseButtonRelease):
                return True

        if obj == self.txtEditor:
            if event.type() == QEvent.KeyPress and event.key() == Qt.Key_Insert:
                self.ins_signal.emit(self.txtEditor.overwriteMode())
                # 또는 self.changeIns(self.txtEditor.overwriteMode())
                return True

        return super().eventFilter(obj, event)

    def changeIns(self, state):
        self.txtEditor.setOverwriteMode(not state)
        print("Key Event")

    def func(self):
        self.label.setText("button click")
```
원본 수업 코드에서는 emit이 주석 처리되고 changeIns(원래 이름 chageIns)를 직접 호출했다. 둘 중 하나만 실행. 수정 버전은 Insert 이벤트 처리 후 True를 반환하여 편집기 자체의 기본 처리까지 중복 실행되는 것을 막는다. 마우스 이벤트만 차단하므로 키보드 또는 코드로 버튼 실행은 가능하다.

overwriteMode()는 bool 조회, setOverwriteMode(bool)은 상태 변경. 삽입: ABCDE에서 C 앞에 X 입력 → ABXCDE. 덮어쓰기 → ABXDE.

## 3. 아무것도 누르지 않아도 이벤트가 보이는 이유
```python
# main에서, w = Form() 이후:
app.installEventFilter(w)
# eventFilter 첫 줄에 임시 추가:
# print(obj.objectName(), event.type())
```
위젯에 필터 설치하면 해당 객체 범위, app에 설치하면 GUI 스레드 객체에 전달되는 이벤트 전반을 감시한다. 중복 로그 방지를 위해 비교 실습 시 위젯 필터 등록 두 줄을 잠시 주석 처리한다.
Paint, UpdateRequest, Resize, FocusIn, Timer 등은 사용자 클릭 없이도 상태에 따라 발생한다. 유휴 상태에서 반드시 계속 발생하는 것은 아니다. 로그를 계속 출력하면 성능에 영향이 있으므로 실습 후 제거한다.

## 4. 기능으로 선택하기
| 목표 | 우선 사용 |
|---|---|
| 일반 버튼 클릭 | clicked |
| QLineEdit Enter 입력 | returnPressed |
| 특정 키를 차단 | eventFilter + KeyPress + True |
| 마우스 클릭 좌표 | MouseButtonPress + event.pos() |
| 위젯 크기 감지 | Resize 또는 resizeEvent 재정의 |
| 일정 시간마다 실행 | QTimer.timeout |

일반 시그널만으로 구현 가능하면 이벤트 필터가 꼭 필요하지 않다. QAbstractScrollArea 계열의 마우스 이벤트는 viewport()에서 발생할 수 있으므로 이미지 편집기/텍스트 편집기 좌표 감시는 실제 이벤트 수신 객체를 확인해야 한다.

참고: [Qt Event System](https://doc.qt.io/qt-5/eventsandfilters.html), [QObject::eventFilter](https://doc.qt.io/qt-5/qobject.html#eventFilter), [QEvent](https://doc.qt.io/qt-5/qevent.html).
