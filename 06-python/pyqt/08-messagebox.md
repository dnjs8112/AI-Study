# QMessageBox — 경고, 확인, 선택 결과
기준: 12/29 PyQt5 수업. 메시지 종류와 결과를 처리하는 방법.

## 1. 목적별 메서드
| 목적 | 코드 | 기본 버튼 |
|---|---|---|
| 치명적 입력 오류 | QMessageBox.critical(self, 제목, 내용) | Ok |
| 경고 | QMessageBox.warning(self, 제목, 내용) | Ok |
| 결과 안내 | QMessageBox.information(self, 제목, 내용) | Ok |
| 사용자 확인 | QMessageBox.question(self, 제목, 내용, 버튼 조합) | Yes / No |

정적 메서드들은 선택한 StandardButton 값을 반환. self는 부모 창. 반환값을 사용하지 않으면 변수에 저장할 필요 없음.
```python
QMessageBox.critical(self, "입력 오류", "아이디를 입력해 주세요")
QMessageBox.warning(self, "경고", "비밀번호가 틀렸습니다.")
QMessageBox.information(self, "인증", "인증되었습니다")
r = QMessageBox.question(
    self, "변경", "비밀번호를 변경하시겠습니까?",
    QMessageBox.Yes | QMessageBox.No, QMessageBox.No
)
if r == QMessageBox.Yes:
    print("변경 실행")
```
| 는 버튼 플래그 결합(논리 or 아님). 마지막 인자는 기본 선택 버튼. No 또는 닫기는 변경하지 않음. question을 호출한 함수는 사용자가 선택할 때까지 반환하지 않지만 Qt의 모달 이벤트 루프는 동작한다.

## 2. 속성 기반 메시지 박스
```python
from PyQt5.QtWidgets import QMessageBox

msg = QMessageBox(self)
msg.setWindowTitle("저장")
msg.setText("변경된 내용을 저장하시겠습니까?")
msg.setInformativeText("저장하지 않으면 변경 사항을 잃습니다.")
msg.setDetailedText("추가 설명")
msg.setIcon(QMessageBox.Question)
msg.setStandardButtons(QMessageBox.Save | QMessageBox.Discard | QMessageBox.Cancel)
msg.setDefaultButton(QMessageBox.Save)
r = msg.exec_()
if r == QMessageBox.Save:
    print("저장")
```
setIcon은 아이콘만 설정. QMessageBox.Critical은 enum 값이지 함수가 아니다. exec_()에는 버튼을 인자로 넣지 않는다. PyQt5 환경에 따라 exec()도 제공되지만 exec_()를 사용하면 호환성이 좋다. setIconPixmap(QPixmap(...))으로 사용자 이미지 지정 가능.

## 3. 사용자 정의 버튼
```python
msg = QMessageBox(self)
msg.setText("직접 선택")
ok = msg.addButton("User OK", QMessageBox.AcceptRole)
cancel = msg.addButton("User Cancel", QMessageBox.RejectRole)
msg.exec_()
if msg.clickedButton() == ok:
    print("확인")
elif msg.clickedButton() == cancel:
    print("취소")
```
addButton은 버튼 객체를 반환한다. 사용자 정의 버튼은 clickedButton()으로 객체를 비교하는 것이 명확하다.

## 4. 기존 비밀번호 인증 과제 업그레이드
기존 self.lblMsg.setText(...)를 목적에 맞는 QMessageBox 정적 메서드로 변경한다. 입력 검증 실패 → critical → return. 없는 ID 또는 틀린 PW → warning. 일치 → information. 변경 → question → Yes일 때만 딕셔너리 갱신 → information. 전체 코드는 [실습 모음](13-lab-exercises.md).

실수 방지: r = question(...)과 if r == QMessageBox.Yes:의 들여쓰기 깊이는 동일해야 한다. if 아래 실제 변경 코드만 한 단계 더 들여쓴다. 과제는 평문 비밀번호를 사용하는 교육용 예제이며 실서비스에는 사용하지 않는다.

참고: [QMessageBox](https://doc.qt.io/qt-5/qmessagebox.html).
