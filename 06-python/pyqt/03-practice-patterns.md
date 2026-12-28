# 실습 코드 패턴

아래는 새로 작성한 부분 예제다. 각 예제는 별도의 Form에 넣는 것을 전제로 한다. 01의 기본 템플릿에서 setupUi 이후 연결하고, Designer의 실제 objectName과 맞춘다. UI 파일은 제공하지 않으므로 그대로 단독 실행되는 완성 프로그램은 아니다.

## 1. 버튼 / 색상 순환 / 토글

Designer: btnPush, btnToggle(checkable=True, checked=False, text=OFF), lblColor, lblState.
```python
# __init__ 안, setupUi 이후
self.idx = 0
self.lblState.setStyleSheet('background-color: red')
self.btnPush.clicked.connect(self.change_color)
self.btnToggle.toggled.connect(self.change_state)

# Form의 메서드
def change_color(self):
    colors = ['red', 'green', 'blue']
    self.lblColor.setStyleSheet('background-color: ' + colors[self.idx % 3])
    self.idx += 1

def change_state(self, checked):
    self.btnToggle.setText('ON' if checked else 'OFF')
    self.lblState.setStyleSheet('background-color: ' + ('green' if checked else 'red'))
```
clicked는 상태가 필요 없으면 인자 생략. toggled는 bool을 받아 상태에 맞게 표시.

## 2. 체크박스: 고정 순서와 클릭 순서

확인 버튼을 눌러 현재 선택된 값을 조사(객체 리스트의 순서):
```python
def btnOK_Click(self):
    boxes = [self.chkC, self.chkCpp, self.chkJava, self.chkPython]
    langs = [box.text() for box in boxes if box.isChecked()]
    self.lblMsg.setText(f'나는 {", ".join(langs)} 언어를 사용할 수 있다'
                        if langs else '나는 사용할 수 있는 언어가 없다')
```
그룹박스 자식을 검색하는 방법: self.groupBox.findChildren(QCheckBox). 반환 순서는 화면상의 순서와 같다고 보장되지 않는다.

클릭 순서를 기억(초기 체크도 반영):
```python
# __init__에서
self.buttonGroup.setExclusive(False)
self.lang = [b.text() for b in self.buttonGroup.buttons() if b.isChecked()]
self.buttonGroup.buttonToggled.connect(self.Use_Lang)

def Use_Lang(self, chkbox, status):
    name = chkbox.text()
    if status and name not in self.lang:
        self.lang.append(name)
    elif not status and name in self.lang:
        self.lang.remove(name)
    self.lblMsg.setText(f'나는 {", ".join(self.lang)} 언어를 사용할 수 있다'
                        if self.lang else '나는 사용할 수 있는 언어가 없다')
```
텍스트가 중복되지 않는 체크박스라는 전제. append는 None을 반환하며 조건으로 쓰지 않는다.

## 3. 라디오 버튼

grpYear와 grpGender는 별도의 QButtonGroup. Designer 초기 체크와 초기값 일치 필요.
```python
# __init__
self.year = '1학년'
self.gender = '남자'
self.grpYear.buttonClicked.connect(self.getYear)
self.grpGender.buttonClicked.connect(self.getGender)
self.btnOK.clicked.connect(self.btnOK_Click)

def getYear(self, radio):
    self.year = radio.text()

def getGender(self, radio):
    self.gender = radio.text()

def btnOK_Click(self):
    self.lblMsg.setText(f'{self.year} {self.gender} 입니다.')
```
클릭 시 변수만 변경하고 확인 시 출력. 직접 checkedButton()을 조회하는 방법도 가능(선택 없으면 None 처리).

## 4. 입력창 / 이벤트 연쇄

```python
# __init__
self.btnSet.clicked.connect(self.copy_text)
self.linIn.textChanged.connect(self.on_change)
self.linIn.textEdited.connect(self.on_edit)

def copy_text(self):
    self.linIn.setText(self.linSet.text())

def on_change(self, text):
    print('changed', text)

def on_edit(self, text):
    print('edited', text)
```
버튼 clicked → 슬롯 → setText → 값이 바뀌면 textChanged → 연결된 슬롯. textEdited는 코드 setText로는 발생하지 않는다.

## 5. 검증 및 딕셔너리 활용

학습용 계정 예시이며 실제 인증 구현이 아니다. 기존 비밀번호 인증 없이 변경하는 과제 방식은 실제 서비스에서 사용 금지. 평문 저장 및 기본 공통 비밀번호 금지. 데이터는 실행 중에만 유지된다.
```python
# __init__
self.idpass = {f'AXQ{i}': '123456' for i in range(1000, 1005)}
self.btnOK.clicked.connect(self.Confirm_Password)
self.btnChange.clicked.connect(self.Change_Password)

def Check_Validation(self):
    for wid, name in [(self.linID, '아이디'), (self.linPass, '비밀번호')]:
        if not wid.text().strip() or not wid.hasAcceptableInput():
            self.lblMsg.setText(f'{name} 입력을 확인해 주세요')
            wid.setFocus()
            return False
    return True

def Confirm_Password(self):
    if not self.Check_Validation():
        return
    ID, PW = self.linID.text(), self.linPass.text()
    if ID not in self.idpass:
        self.lblMsg.setText('없는 아이디입니다')
    elif self.idpass[ID] != PW:
        self.lblMsg.setText('비밀번호가 틀렸습니다')
    else:
        self.lblMsg.setText('인증되었습니다')

def Change_Password(self):
    if not self.Check_Validation():
        return
    ID, PW = self.linID.text(), self.linPass.text()
    if ID in self.idpass:
        self.idpass[ID] = PW
        self.lblMsg.setText('변경되었습니다')
    else:
        self.lblMsg.setText('없는 아이디입니다')
```
ID 규칙 및 PW 길이는 Designer inputMask 또는 Validator로 설정해야 한다. 딕셔너리의 저장값은 입력창의 초기값이 아니다.

## 6. 콤보박스 / 메뉴

```python
# __init__
self.cboEdit.currentTextChanged.connect(self.on_text)
self.action_New.triggered.connect(self.newFile)
self.action_Close.triggered.connect(QApplication.quit)

def on_text(self, text):
    print(self.cboEdit.currentIndex(), text)

def newFile(self):
    print('newFile')
```
메뉴 objectName을 정확히 확인. QAction은 triggered, 일반 버튼은 clicked.

## 7. 계산기 숙제 준비 (과제 상세 조건 미확인)

두 입력창과 연산 버튼이 있는 계산기라면:
```python
# __init__
self.btnAdd.clicked.connect(self.add)
def add(self):
    try:
        a = float(self.linA.text())
        b = float(self.linB.text())
        self.lblResult.setText(str(a + b))
    except ValueError:
        self.lblResult.setText('숫자를 입력하세요')
```
뺄셈/곱셈/나눗셈으로 확장하고 0 나눗셈 처리. 숫자 버튼형 계산기라면 입력 문자열과 연산 상태를 인스턴스 변수로 관리한다. 실제 숙제 UI와 요구 조건을 먼저 확인하고 이름에 맞게 수정한다. eval로 사용자 입력을 직접 실행하지 않는다.
