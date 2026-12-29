# 사용자 정의 시그널 — pyqtSignal / connect / emit
12/29 수업의 다이얼로그 데이터 전달을 기준으로 정리.

## 1. 언제 쓰는가?
기존 clicked, toggled, accepted는 Qt가 발생시키는 시그널이다. 직접 만든 시그널은 원하는 시점에 원하는 데이터를 전달할 때 사용한다. 단순 함수 호출만 필요하면 직접 호출해도 된다.

| API | 역할 | 예시 |
|---|---|---|
| pyqtSignal(타입) | 클래스 속성으로 시그널 선언 | result = pyqtSignal(tuple) |
| connect(슬롯) | 수신할 함수 연결 | dlg.result.connect(self.print_info) |
| emit(데이터) | 시그널 발생 및 인자 전달 | self.result.emit(self.getInfo()) |
| disconnect(슬롯) | 연결 해제 | dlg.result.disconnect(self.print_info) |

주의: connect에는 함수 자체를 전달한다. 괄호를 붙여 즉시 실행하지 않는다. 선언은 QObject를 상속하는 클래스 본문에서 __init__ 밖에 작성한다. emit의 인자 개수 및 타입은 선언과 맞아야 한다. 일반적인 같은 스레드 연결에서는 슬롯이 즉시 실행되며, 스레드 간 연결에서는 Qt가 큐로 전달할 수 있다.

## 2. 이전 getter 방식과 비교
```python
# 메인이 확인 종료 후 직접 가져옴
dlg.accepted.connect(lambda: self.print_info(dlg.getInfo()))

# 다이얼로그가 데이터와 함께 시그널 전송
dlg.user_signal.connect(self.print_info)
```
둘 다 가능. 사용자 시그널은 발신 객체가 수신 객체의 메서드 이름을 알 필요가 없어 결합도를 낮추기 쉽고, 복수 슬롯에도 연결 가능. 단, 프로젝트에 무조건 사용해야 하는 것은 아니다.

## 3. 수업 예제의 핵심 코드
```python
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import *
from dialog import Ui_Dialog

class dlgForm(QDialog, Ui_Dialog):
    user_signal = pyqtSignal(tuple)

    def __init__(self, parent=None, flag=Qt.Dialog, name=None):
        super().__init__(parent, flag)
        self.setupUi(self)
        self.editNick.setText(name or "")
        self.buttonBox.accepted.connect(self.btn_accepted)

    def btn_accepted(self):
        self.user_signal.emit(self.getInfo())

    def getNick(self):
        return self.editNick.text()

    def getHobby(self):
        return [chk.text() for chk in self.buttonGroup.buttons()
                if chk.isChecked()]

    def getGender(self):
        for radio in self.findChildren(QRadioButton):
            if radio.isChecked():
                return radio.text()
        return ""

    def getInfo(self):
        return self.getNick(), self.getHobby(), self.getGender()
```
Main의 Form 메서드:
```python
def show_dialog(self):
    self.dlg = dlgForm(self, name=self.editName.text())
    self.dlg.user_signal.connect(self.print_info)
    self.dlg.open()

def print_info(self, tinfo):
    self.lblNick.setText("닉네임: " + (tinfo[0] or "없음"))
    self.lblHobby.setText("취미: " + (", ".join(tinfo[1]) or "없음"))
    self.lblGender.setText("성별: " + (tinfo[2] or "없음"))
```
Designer 전제: editNick, buttonBox, buttonGroup, 성별 라디오 버튼, Main의 actionHobby/editName/lblNick/lblHobby/lblGender. 취미 그룹 exclusive=False. buttonBox의 accepted→accept, rejected→reject 연결 확인. 검증 후에만 전송하고 싶다면 QDialog.accepted에 btn_accepted를 연결하는 편이 명확하다. 수업 예제의 buttonBox.accepted는 버튼 역할 기준이어서 다이얼로그 최종 승인과 동일한 의미가 아니다.

## 4. 호출 순서
Main에서 연결 → open → 사용자가 확인 → buttonBox.accepted → btn_accepted → getInfo()로 튜플 생성 → emit(튜플) → Main.print_info(tinfo) → 라벨 업데이트. 취소 시 전송하지 않는다.

buttonBox.clicked는 버튼 객체를 전달하므로 수업의 다른 방식도 가능:
```python
def btn_clicked(self, btn):
    if btn == self.buttonBox.button(QDialogButtonBox.Ok):
        self.user_signal.emit(self.getInfo())
```
clicked와 accepted를 동시에 연결하면 중복 전송 가능.

## 5. 스레드 및 프로젝트 확장
```python
sensor_signal = pyqtSignal(float)
result_signal = pyqtSignal(str)
progress_signal = pyqtSignal(int)
finished_data = pyqtSignal(dict)
```
위 선언은 QObject 하위 클래스 본문에서 사용. 센서 값, AI 분류 결과, 진행률 등을 GUI 스레드의 슬롯에 전달하는 데 유용하다. 워커에서 GUI 위젯을 직접 수정하지 않는다. 이미지 작업 스레드에서는 QImage 또는 원시 데이터를 전달하고 GUI 스레드에서 QPixmap으로 변환하는 방식을 권장. 아직 AI 연동을 구현하지 않은 과제라면 직접 호출만으로도 충분.

참고: [PyQt5 Signals and Slots](https://www.riverbankcomputing.com/static/Docs/PyQt5/signals_slots.html), [Qt Signals & Slots](https://doc.qt.io/qt-5/signalsandslots.html).
