# QDialog — 창 실행과 데이터 교환
기준: 12/29 수업. Main Window와 Dialog를 별도 Designer 파일로 구성.

## 1. 창을 여는 API 비교
| 메서드 | 호출한 코드 | 기본 입력 제한 | 반환값 |
|---|---|---|---|
| dlg.exec_() | 창 닫힐 때까지 다음 줄 대기 | 모달 | int 결과 |
| dlg.open() | 즉시 다음 줄 진행 | window-modal | None |
| dlg.show() | 즉시 다음 줄 진행 | 기본 모델리스 | None |

모달은 다른 창에 대한 사용자 입력을 제한하는 개념이며, 호출 코드가 대기하는 것과 별개다. show()도 setWindowModality(Qt.ApplicationModal) 등으로 모달 설정 가능. exec_()는 중첩 이벤트 루프를 실행하므로 화면이 반드시 멈춘다는 뜻은 아님. 가능하면 비동기 open()과 시그널을 활용. open/show 사용 시 객체 수명 유지(self.dlg 등).

## 2. 종료 코드 및 시그널
| API | 결과 |
|---|---|
| accept() | Accepted(1)로 닫고 accepted(), finished(1) 발생 |
| reject() | Rejected(0)로 닫고 rejected(), finished(0) 발생 |
| done(n) | n을 결과로 설정하고 닫음; finished(n), n이 0/1이면 해당 시그널 |
| setResult(n) | 결과 코드만 설정, 창 닫기/종료 시그널 발생 기능 아님 |
| result() | 현재 결과 int 조회 |

QDialogButtonBox.accepted()는 확인 역할 버튼이 클릭되었을 때, QDialog.accepted()는 다이얼로그가 accept 처리되었을 때 발생. Designer 시그널/슬롯 편집기에서 buttonBox.accepted → Dialog.accept, rejected → Dialog.reject 연결 확인.

## 3. 메인 → 다이얼로그 (생성자)
```python
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from main_wnd import Ui_MainWindow
from dialog import Ui_Dialog

class dlgForm(QDialog, Ui_Dialog):
    def __init__(self, parent=None, flag=Qt.Dialog, name=None):
        super().__init__(parent, flag)
        self.setupUi(self)
        self.editNick.setText(name or "")

    def getNick(self):
        return self.editNick.text()

    def getHobby(self):
        hobbies = []
        for chk in self.findChildren(QCheckBox):
            if chk.isChecked():
                hobbies.append(chk.text())
        return hobbies

    def getGender(self):
        for radio in self.findChildren(QRadioButton):
            if radio.isChecked():
                return radio.text()
        return ""

    def getInfo(self):
        return self.getNick(), self.getHobby(), self.getGender()

class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.actionHobby.triggered.connect(self.show_dialog)

    def show_dialog(self):
        self.dlg = dlgForm(self, name=self.editName.text())
        self.dlg.accepted.connect(lambda: self.print_info(self.dlg.getInfo()))
        self.dlg.open()

    def print_info(self, tinfo):
        self.lblNick.setText("닉네임: " + (tinfo[0] or "없음"))
        self.lblHobby.setText("취미: " + (", ".join(tinfo[1]) or "없음"))
        self.lblGender.setText("성별: " + (tinfo[2] or "없음"))
```
위 코드는 수업의 getter 방식 재구성. main_wnd.ui와 dialog.ui를 각각 pyuic로 변환해야 함. 필요한 objectName은 코드 참고. dialog에서 확인 버튼 연결은 .ui에 있다고 가정; 아니라면 self.buttonBox.accepted.connect(self.accept) 및 rejected 연결 추가. 중복 연결 주의.

## 4. 다이얼로그 → 메인
- exec_(): if dlg.exec_() == QDialog.Accepted: self.print_info(dlg.getInfo()).
- open(): accepted.connect(lambda: ...)으로 창이 확인 종료될 때 getter 호출.
- 사용자 정의 시그널: [10-custom-signal.md](10-custom-signal.md) 참고.
- 부모 직접 수정: self.parent().name = ... 가능하지만 부모 구현에 강하게 의존하므로 getter나 시그널 권장.

## 5. 헷갈린 부분
findChild(QCheckBox)는 하나 또는 None, findChildren(QCheckBox)는 해당 타입 자식 객체 리스트(기본 재귀). 체크 여부와 관계없이 검색. isChecked()는 체크 상태 bool 조회, text()는 표시 문자열. buttonGroup.buttons()는 그룹에 등록된 버튼만 반환(여러 취미 선택은 exclusive=False 필요). 리스트 컴프리헨션 [chk.text() for chk in self.buttonGroup.buttons() if chk.isChecked()]과 반복문 append는 같은 범위를 검색하면 동일한 결과.
getGender에서 if radio.isChecked() 없이 반복하면 마지막 버튼 이름만 남는다.
getInfo() 반환값 예시: ('홍길동', ['낚시', '여행'], '남자'). 메인에서 tinfo[0], [1], [2]로 구분한다.
'닉네임: ' + tinfo[0] if tinfo[0] else '없음'은 빈 문자열일 때 접두사도 사라진다. 괄호로 수정.
lambda는 호출 시점을 미루는 함수: connect(self.print_info(dlg.getInfo()))는 연결할 때 즉시 실행되어 잘못됨.

참고: [QDialog](https://doc.qt.io/qt-5/qdialog.html), [QDialogButtonBox](https://doc.qt.io/qt-5/qdialogbuttonbox.html).
