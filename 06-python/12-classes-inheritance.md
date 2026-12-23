# 12과 — Class, Instance, Overloading, Inheritance

출처: Py_Lab_for_VS_Code.py [12-1~17], Mart_Calc/New_Calc 수업 예제 및 학습 질문. 시험 범위 밖 복습용. 코드는 설명을 위한 재구성.

## 클래스와 인스턴스 [12-1~3]
함수와 전역 변수만 쓰면 계산기별 상태를 분리하기 어렵다.
```python
class Mart_Calc:
    s = 0
    def add(self,x):
        self.s += x
        return self.s

usr1 = Mart_Calc()
usr2 = Mart_Calc()
Mart_Calc.add(usr1,50)
usr1.add(10)
print(usr1.s,usr2.s) # 60 0
```
self는 호출한 인스턴스. usr1.add(10)은 일반 인스턴스 메서드에서 Mart_Calc.add(usr1,10)과 같은 의미.
클래스는 설계, 인스턴스는 생성된 객체, 변수는 객체를 참조.

## Namespace [12-4~6]
```python
class CLS:
    a = 10
    def f1(self,x):
        y = x+1
        self.b = y
        CLS.a += y
        print(CLS.a,self.b,y)
```
CLS.a는 클래스 변수(공유), self.b는 인스턴스 변수, y는 지역 변수.
일반 속성은 인스턴스에서 먼저 찾고 클래스/MRO로 이동 (descriptor 등 예외 존재).
self.a += x는 클래스 기본값을 읽을 수 있으나 인스턴스 속성으로 재대입한다. 공유 mutable 객체를 직접 변경하는 경우에는 공유 상태가 바뀔 수 있음.
정의하지 않은 self.s에 바로 += 하면 AttributeError가 날 수 있음.

## 생성과 초기화 [12-7~10]
```python
class Mart_Calc:
    """Mart Self Calculator"""
    cnt = 0
    def __init__(self,x=0):
        self.s = x
        Mart_Calc.cnt += 1
    def add(self,x):
        self.s += x
        return self.s
```
__new__는 객체 생성, __init__은 초기화. __doc__은 문서 문자열.
cnt는 위 코드에서 생성 누적 수. del usr1은 이름 바인딩 제거이지 즉시 객체 소멸을 보장하지 않는다.
__del__ 호출 시점은 참조/구현에 따라 다르므로 정확한 반납 수량이나 자원 해제는 명시적인 close/반납 메서드로 관리하는 편이 안전.

## Special Method / Overloading [12-11~12]
```python
a,b = 3,5
print(a+b,int.__add__(a,b),a.__add__(b)) # 8 8 8
class CLS:
    def __init__(self,x):
        self.s = x
    def __add__(self,x):
        return self.s+x
    def __gt__(self,x):
        return self.s>x
    def __abs__(self):
        return abs(self.s)
a = CLS(-3)
print(a+5,a>0,abs(a))
```
+ → __add__, > → __gt__, abs → __abs__. abs 구현은 부호와 무관하게 abs(self.s) 사용.

## 상속 / overriding / super [12-13~15]
```python
class Mart_Calc:
    def __init__(self,x=0):
        self.s = x
    def add(self,x):
        self.s += x
        return self.s
class New_Calc(Mart_Calc):
    def __init__(self,x=0):
        super().__init__(x)
    def sub(self,x):
        self.s -= x
        return self.s
    def add(self,x):
        return super().add(x)
u = New_Calc(100)
print(u.add(20),u.sub(10)) # 120 110
```
상속은 부모 기능 재사용, overriding은 자식에서 같은 메서드를 재정의.
super()는 MRO에서 다음 클래스를 따라 호출하며 단순히 항상 직계 부모만 의미하는 것은 아님.

## 다중 상속 [12-16]
```python
class Father:
    def f1(self): print('Father f1')
class Mother:
    def f1(self): print('Mother f1')
class Son(Father,Mother):
    pass
Son().f1()
print(Son.mro())
```
이 경우 Son → Father → Mother → object. 실제 복잡한 계층은 MRO 확인.

## classmethod / staticmethod [12-17]
```python
class My_CLS:
    s = 0
    def method(self):
        return self.s
    @classmethod
    def c_method(cls):
        return cls.s
    @staticmethod
    def s_method(a,b):
        return a+b
```
instance method: self 자동 전달. classmethod: cls 자동 전달. staticmethod: 자동 전달되는 self/cls 없음.

## 후속 PyQt 연결 (12과 상속 응용, 별도 수업 내용)
Qt Designer에서 gui.ui 생성 → pyuic5 gui.ui -o gui.py → Main.py에서 연결.
```python
import sys
from PyQt5.QtWidgets import QApplication,QMainWindow
from gui import Ui_MainWindow
class Form(QMainWindow,Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
```
다른 방식: from PyQt5 import uic; form_class,base_class = uic.loadUiType('gui.ui'); class Form(base_class,form_class): ...
setupUi(self)는 현재 창에 UI 구성 요소를 설치. show()는 창을 표시. QApplication 이벤트 루프는 exec_().
수업 환경은 Python 3.11 실행 환경과 Designer용 qt5-env를 분리한 사례. 설치 버전과 환경은 실제 PC에서 확인. 생성한 gui.py는 재변환하면 덮어써질 수 있으므로 직접 로직은 Main.py에 작성.
