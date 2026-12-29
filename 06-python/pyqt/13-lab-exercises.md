# 12/29 실습 코드 및 테스트 — QMessageBox 비밀번호 과제 중심
기준: 수업 중 제출한 코드와 질문, 과제 요구사항. 원본 .ui는 확보되지 않았으므로 필요한 objectName 및 입력 검증 설정을 명시한다. 교육용 인증 예제이며 실제 서비스의 비밀번호 저장/변경 구현이 아니다.

## 1. 과제 요구사항
확인 버튼:
- invalid ID/PW → critical: 해당 항목 입력 요청
- 없는 ID → warning: 존재하지 않는 아이디
- 틀린 PW → warning: 비밀번호가 틀렸습니다
- 일치 → information: 인증되었습니다

변경 버튼:
- invalid ID/PW → critical
- 정상 ID → question: 비밀번호를 변경하시겠습니까? Yes/No
- Yes → 딕셔너리 갱신 후 information: 비밀번호 변경 : [새 비밀번호]
- No → 변경하지 않음
- 기존 실습의 없는 ID 경고도 유지(과제에 별도 명시되지 않은 부분).

## 2. 준비
gui.ui objectName: linID(QLineEdit), linPass(QLineEdit), btnOK, btnChange(QPushButton). 기존 수업의 formLayout과 lblMsg는 화면에 있어도 된다. 아래 수정 코드는 메시지박스로 출력하여 lblMsg를 직접 수정하지 않는다.
Designer에서 ID 입력 마스크를 AXQ + 숫자 4자리 형식, PW를 숫자 6자리 등 실제 수업 조건에 맞게 설정. hasAcceptableInput()은 설정된 마스크/validator의 허용 여부를 조회하므로 설정이 없으면 빈 입력도 통과할 수 있다. 예제는 빈 입력도 명시적으로 검사한다. 실제 마스크/validator 값은 강의 .ui 확인 필요. 기본값 '123456'은 실습용 데이터일 뿐이다.

## 3. 완성 코드 (Main.py)
```python
import sys, subprocess
from PyQt5.QtWidgets import *

GUI_FILE_NAME = "gui"
subprocess.run([
    sys.executable,
    "-m", "PyQt5.uic.pyuic",
    "-x", f"{GUI_FILE_NAME}.ui",
    "-o", f"{GUI_FILE_NAME}.py"
], check=True)
from gui import Ui_MainWindow


class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.idpass = {
            "AXQ1000": "123456",
            "AXQ1001": "123456",
            "AXQ1002": "123456",
            "AXQ1003": "123456",
            "AXQ1004": "123456",
        }
        self.btnOK.clicked.connect(self.Confirm_Password)
        self.btnChange.clicked.connect(self.Change_Password)

    def Confirm_Password(self):
        if not self.Check_Validation():
            return

        ID = self.linID.text()
        PW = self.linPass.text()

        if ID not in self.idpass:
            QMessageBox.warning(self, "경고", "존재하지 않는 아이디 입니다.")
        elif self.idpass[ID] != PW:
            QMessageBox.warning(self, "경고", "비밀번호가 틀렸습니다.")
        else:
            QMessageBox.information(self, "인증", "인증되었습니다")

    def Change_Password(self):
        if not self.Check_Validation():
            return

        ID = self.linID.text()
        PW = self.linPass.text()

        if ID not in self.idpass:
            QMessageBox.warning(self, "경고", "존재하지 않는 아이디 입니다.")
        else:
            r = QMessageBox.question(
                self, "비밀번호 변경",
                "비밀번호를 변경하시겠습니까?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if r == QMessageBox.Yes:
                self.idpass[ID] = PW
                QMessageBox.information(
                    self, "변경 완료", f"비밀번호 변경 : {PW}"
                )

    def Check_Validation(self):
        for wid, item in [(self.linID, "아이디"),
                          (self.linPass, "비밀번호")]:
            if not wid.text().strip() or not wid.hasAcceptableInput():
                QMessageBox.critical(self, "입력 오류", f"{item}를 입력해 주세요")
                wid.setFocus()
                return False
        return True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```
원래 수업의 검증 반복문은 self.findChildren(QLineEdit)와 self.formLayout.labelForField(wid).text()를 사용. 이 버전은 두 입력 항목만 명시하여 다른 LineEdit나 라벨이 없는 위젯 때문에 오류가 생기는 것을 방지했다. 원본 구조를 유지해야 한다면 아래처럼 사용 가능:
```python
def Check_Validation(self):
    for wid in self.findChildren(QLineEdit):
        if not wid.hasAcceptableInput() or not wid.text().strip():
            label = self.formLayout.labelForField(wid)
            item = label.text() if isinstance(label, QLabel) else wid.objectName()
            QMessageBox.critical(self, "입력 오류", f"{item}를 입력해 주세요")
            return False
    return True
```
formLayout 소속의 두 필드만 있다는 전제가 필요하다. labelForField는 해당 필드의 라벨 위젯을 찾는 API이며 None일 수 있다.

## 4. 흐름과 함수 분리
clicked → Check_Validation() → False라면 return(종료) → True라면 text()로 읽기 → ID in dict 검사 → 비밀번호 비교 또는 변경 확인.
Check_Validation의 return False는 함수 반환값일 뿐 프로그램을 종료하지 않는다. 호출 함수의 if not ...: return이 후속 처리를 차단한다. for문 내부에서 정상 항목을 만났다고 return True하면 나머지 항목 검증을 건너뛰게 되므로 True는 for 밖에서 반환.

## 5. 테스트 시나리오 (실제 실행 전 체크리스트)
| 버튼 | ID | PW | 예상 |
|---|---|---|---|
| 확인 | 빈 값 | 123456 | Critical |
| 확인 | AXQ1000 | 빈 값 | Critical |
| 확인 | AXQ9999 | 123456 | Warning, 없는 ID |
| 확인 | AXQ1000 | 654321 | Warning, 틀린 PW |
| 확인 | AXQ1000 | 123456 | Information, 인증 |
| 변경 | AXQ1000 | 654321 | Question |
| 변경→No | AXQ1000 | 654321 | 값 유지 |
| 변경→Yes | AXQ1000 | 654321 | Information, 값 갱신 |
| 이후 확인 | AXQ1000 | 654321 | 인증 성공 |
| 이후 확인 | AXQ1000 | 123456 | 틀린 PW |

테스트는 초기 상태부터 순서대로 시행하며 입력 마스크가 해당 값을 허용한다고 가정. 프로그램 재실행 시 딕셔너리는 초기화된다.

## 6. 실제 겪은 오류
- r = QMessageBox.question(...) 앞에 공백 하나가 더 들어가면 다음 if에서 IndentationError 발생. else 안에서 r과 if는 같은 들여쓰기, if의 본문만 한 단계 더.
- QMessageBox.Yes | QMessageBox.No는 버튼 플래그. or로 대체하지 않는다.
- findChild는 단일 객체/None, findChildren은 리스트. for 문에는 후자가 적절.
- Check_Validation 함수 이름과 호출 이름 일치 확인.
- .ui 변경 후 pyuic 실행 여부 및 objectName 오타 확인.
- check=True는 UI 변환 실패 후 예전 gui.py를 잘못 import하는 상황을 줄인다.

보안 주의: 평문 PW, 기존 비밀번호 인증 없이 변경, 새 비밀번호 화면 표시, 계정 존재 여부 노출은 실서비스에서 안전하지 않다. 과제 요구만 재현. 실제 인증에는 해시 저장, 기존 자격 증명 검증, 안전한 오류 정책 등이 필요.

## 7. 나머지 실습 찾아가기
- [파일 열기 및 이미지 뷰어](07-file-dialog-and-image.md)
- [메시지 박스 정적/속성 기반/커스텀 버튼](08-messagebox.md)
- [다이얼로그 및 getter 방식](09-dialog.md)
- [사용자 시그널 방식](10-custom-signal.md)
- [Insert 이벤트 필터 및 버튼 차단](11-event-filter.md)
- [사용자 정의 버튼](12-subclassing.md)
