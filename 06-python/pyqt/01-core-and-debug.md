# 기본 구조와 트러블슈팅

## 1. 파일 관계

| 파일 | 역할 | 수정 방법 |
|---|---|---|
| gui.ui | XML UI 설계, objectName, 속성, Designer에서 지정한 연결 | Designer |
| gui.py | 화면 생성 코드 | pyuic5로 재생성; 직접 편집 금지 |
| Main.py | 이벤트 연결과 실제 기능 | 직접 작성 |
| res.qrc | 아이콘/이미지 목록 | Designer 또는 XML 편집 |
| res_rc.py | 리소스 데이터와 등록 코드 | pyrcc5로 생성 |

Designer 저장만으로 Main.py가 변경되지 않는다. Main.py 실행 중 setText 등으로 바꾸는 것은 RAM의 객체이며 .ui 파일이 아니다.

```mermaid
flowchart TD
 U[gui.ui] -->|pyuic5| G[gui.py]
 R[res.qrc] -->|pyrcc5| P[res_rc.py]
 G -->|import| M[Main.py]
 P -->|import| G
 M -->|setupUi / show / exec_| W[실행 중 GUI]
```

## 2. 기본 템플릿 (Main Window)

GUI와 기능을 분리한다. 아래는 기존 실습과 유사하되 경로와 변환 실패 처리를 보강했다.

```python
import sys
import subprocess
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow

ROOT = Path(__file__).resolve().parent
subprocess.run([sys.executable, '-m', 'PyQt5.uic.pyuic',
                str(ROOT / 'gui.ui'), '-o', str(ROOT / 'gui.py')],
               check=True)
from gui import Ui_MainWindow

class Form(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        # 초기값, 위젯 속성 설정, 시그널 연결

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```

- QApplication: GUI 애플리케이션 초기화. 위젯보다 먼저, 프로그램당 하나.
- Form: QMainWindow(창 기능)와 Ui_MainWindow(화면 구성 메서드)를 다중 상속.
- self: 현재 Form 인스턴스. 내부의 다른 객체라는 뜻이 아니다.
- super().__init__(): 상속 구조에 따른 기본 창 초기화.
- self.setupUi(self): 첫 self는 메서드를 호출하는 객체, 괄호 안 self는 UI를 구성할 대상 창.
- setupUi에서 self.btnOK 등 위젯 속성이 만들어진다.
- show(): 화면 표시; exec_(): 이벤트 루프; sys.exit(): 종료 코드를 반환.
- retranslateUi(): 표시 문자열과 단축키 등을 설정(번역 지원).
- gui.py에 -x 옵션으로 단독 실행 부분이 생성되더라도 사용자 슬롯은 Form에 있으므로 Main.py 실행.

직접 읽는 대안:
```python
from PyQt5 import uic
form_class, base_class = uic.loadUiType('gui.ui')
class Form(base_class, form_class):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
```
별도 gui.py가 필요 없지만 동적 클래스이므로 자동완성이 제한될 수 있다.

## 3. 객체를 이해하는 방법

```python
# Class: QCheckBox
# Instance: self.chkJava가 참조하는 객체
self.chkJava.text()           # getter: 'Java'
self.chkJava.isChecked()      # getter: bool
self.chkJava.setChecked(True) # setter
self.chkJava.toggled.connect(self.on_toggle)
```

self.year = '1학년' 같은 변수는 내가 저장한 데이터이며, 라디오 버튼의 실제 체크 상태와 자동 동기화되지 않는다. setupUi에서 만들어진 self.grpYear 같은 속성도 같은 Form 객체에 존재한다. 함수 안의 lang = []는 호출마다 새로 생성; self.lang = []는 인스턴스가 유지되는 동안 공유.

## 4. Signal / Slot

```python
self.btnOK.clicked.connect(self.on_click)
# connect(self.on_click())는 즉시 호출하므로 틀림
def on_click(self):
    print('clicked')

def on_toggle(self, checked):
    print(checked)
```

시그널은 Qt가 발생시키며 인자도 전달한다. 슬롯에 필요 없는 뒤쪽 인자는 생략 가능. self는 전달된 시그널 데이터가 아니다. clicked(bool)와 toggled(bool)는 둘 다 bool을 전달하지만 발생 조건이 다르다. Designer에서 연결하거나 Main.py에서 연결하는 방식 중 하나를 택한다. 중복 연결 시 슬롯이 두 번 호출될 수 있다.

## 5. Windows 설치 / 리소스

기존 Python 3.11 환경에서 PyQt5가 정상 동작해도 별도 Designer 실행 파일의 DLL 오류가 날 수 있다. 수업에서 성공한 우회 방법(환경에 따라 다름):
```cmd
python -m venv "%USERPROFILE%\qt5-env"
"%USERPROFILE%\qt5-env\Scripts\python.exe" -m pip install pyqt5-tools
"%USERPROFILE%\qt5-env\Scripts\pyqt5-tools.exe" designer
```
Designer만 분리해서 사용하는 방식. 기존 DLL 오류의 정확한 원인은 확정하지 못했다. 위 명령은 CMD용이며 PowerShell에서는 실행 파일 앞에 &가 필요할 수 있다.

리소스 파일 예시(res.qrc와 images 폴더가 같은 위치):
```xml
<RCC>
  <qresource prefix="/icon">
    <file>images/setting.png</file>
  </qresource>
</RCC>
```
```powershell
pyrcc5 res.qrc -o res_rc.py
```
```python
import res_rc
from PyQt5.QtGui import QPixmap
pixmap = QPixmap(':/icon/images/setting.png')
print(pixmap.isNull())  # False가 성공
self.label.setPixmap(pixmap)
```
qrc 내부 파일 경로는 qrc 위치 기준. 리소스 alias를 사용하면 접근 이름이 달라진다. gui.py가 import ree_rc를 생성했다면 ree.qrc를 ree_rc.py로 변환하거나 Designer의 리소스 연결을 수정해야 한다. pyuic5는 리소스 모듈을 생성하지 않는다.

## 6. 에러 사전

| 오류/증상 | 확인 |
|---|---|
| AttributeError | traceback의 이름과 gui.py / Designer objectName 대조. 함수 정의와 호출 이름도 비교 |
| action_New vs actionnew | 대소문자, 언더바 확인 |
| lblMsg vs lbMsg | 위젯 이름 불일치 |
| Check_Validation vs Check_Password | 함수 정의 이름 불일치 |
| QMainWindow에 print_hello 없음 | gui.py 단독 실행 대신 Main.py 실행 |
| ModuleNotFoundError: ree_rc | qrc 파일 이름과 pyrcc5 출력 파일 이름 확인 |
| findChild로 for문 오류 | findChildren으로 리스트 검색 |
| toggled 미발생 | checkable 활성화 여부, 실제 상태 변경 여부 |
| 마스킹 점이 있어도 인증 실패 | text 길이, inputMask, hasAcceptableInput 확인 |
| UI 수정 미반영 | Designer 저장, pyuic5 성공, 올바른 실습 폴더 확인 |

```python
print(type(self.chkJava))
print(dir(self.chkJava))
help(self.chkJava.isChecked)
print([w.objectName() for w in self.findChildren(QLineEdit)])
```
디버깅 시 실제 비밀번호를 출력하지 않는다. 문서에서 클래스의 Properties, Methods, Signals 및 상속된 메서드를 확인한다.
