# Subclassing / Inheritance / Overriding
12/29 수업에서 마지막에 배운 사용자 정의 위젯의 기초. 아래 버튼 예시는 원리 설명용 재구성으로, 강사 원본 코드와 동일하다는 의미는 아니다.

## 1. 개념 구분
| 개념 | 의미 |
|---|---|
| 상속 | 부모 클래스 기능을 물려받음 |
| 서브클래싱 | 기존 클래스의 하위 클래스를 정의 |
| 오버라이딩 | 상속받은 메서드를 자식에서 같은 이름으로 재정의 |
| super() | 메서드 탐색 순서에서 다음 클래스의 구현에 접근 |

부모 클래스의 원본이 변경되는 것이 아니다. 자식 객체에서 해당 메서드를 호출할 때 재정의된 구현이 선택된다.
```python
class Parent:
    def hello(self):
        print("안녕하세요")

class Child(Parent):
    def hello(self):
        print("반갑습니다")

Parent().hello()  # 안녕하세요
Child().hello()   # 반갑습니다
```
자식이 hello를 작성하지 않으면 부모 메서드를 사용. 기존 기능도 유지하고 확장하려면 super().hello()를 호출.

## 2. PyQt에서 이미 사용한 상속
```python
class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
```
QMainWindow의 윈도우 기능과 Ui_MainWindow의 setupUi를 활용. __init__도 재정의된 메서드. super().__init__()으로 Qt 객체 초기화를 진행. setupUi(self)는 Designer에서 생성한 화면을 배치한다.

## 3. 기존 버튼의 동작 확장
```python
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout

class MyButton(QPushButton):
    def mousePressEvent(self, event):
        print("마우스를 눌렀습니다")
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event):
        print("마우스를 뗐습니다")
        super().mouseReleaseEvent(event)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = QWidget()
    layout = QVBoxLayout(w)
    btn = MyButton("클릭")
    layout.addWidget(btn)
    btn.clicked.connect(lambda: print("clicked"))
    w.show()
    sys.exit(app.exec_())
```
예상: 정상적인 마우스 클릭 시 누름/뗌 로그와 clicked 출력. super 호출을 빼면 기본 버튼 이벤트 처리(눌림 상태/클릭 시그널 등)가 달라질 수 있다. 기존 동작을 유지할 의도라면 부모 메서드를 호출한다.

## 4. Designer에서 사용자 위젯 연결 (추가 학습)
기존 QPushButton을 선택 → Promote to... → Promoted class name을 MyButton, Header file을 사용자 Python 모듈 이름(예: mybutton)으로 지정 → Add → Promote → pyuic 변환. 생성 코드에서 MyButton import 확인. mybutton.py에 클래스 정의를 작성. 생성된 gui.py를 직접 편집하면 재변환 시 덮어써진다.
Designer 화면에서의 디자인 타임 표시와 Python 실행 중 사용자 위젯 동작은 구별해야 한다.

## 5. 이벤트 필터와 오버라이딩 중 선택
특정 위젯 타입의 재사용 가능한 동작을 변경하려면 서브클래싱+이벤트 메서드 오버라이딩. 이미 존재하는 여러 위젯 이벤트를 한 객체에서 감시하려면 eventFilter. 단순 클릭 후 처리만 필요하면 clicked.connect.
eventFilter 자체도 QObject에서 상속받은 메서드의 오버라이딩이다.

참고: [Python 클래스와 상속](https://docs.python.org/3/tutorial/classes.html#inheritance), [QWidget 이벤트](https://doc.qt.io/qt-5/qwidget.html), [Qt Designer 사용자 위젯](https://doc.qt.io/qt-5/designer-using-custom-widgets.html).
