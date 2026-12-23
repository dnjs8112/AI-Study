# 11과 — 예외 처리, 모듈 및 패키지

출처: Py_Lab_for_VS_Code.py [11-13], [11-15], [11-18~21] 및 학습 질문. 07-exception-handling.md는 기존 상세 정리이며 보존. 시험 범위 밖 복습용.

## try / except
```python
try:
    a = int('3.14')
except Exception as e:
    print(type(e).__name__,e)
    a = int(3.14)
print(a) # 3
```
ValueError: 값 형식 부적절, TypeError: 자료형/인자 부적절, NameError: 이름 미정의, IndexError: 범위 초과, KeyError: 키 없음.
실제 코드에서는 예상 예외를 구체적으로 처리하는 편이 좋다.
else는 예외 없이 try 성공 시, finally는 정상적인 제어 흐름에서 정리 작업.

## import와 namespace
my_module.py 예:
```python
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
```
다른 파일:
```python
import my_module
print(my_module.add(3,4))
import my_module as mm
print(mm.sub(3,4))
from my_module import add
print(add(3,4))
```
import module은 모듈 이름을 바인딩, from은 해당 이름을 현재 namespace에 바인딩. 기존 add 이름이 덮일 수 있음.
globals()는 현재 전역 namespace.

## 패키지 및 경로 오류
```text
project/
  main.py
  my_package/
    __init__.py
    files/
      __init__.py
      my_module.py
```
project/main.py에서는:
```python
from my_package.files import my_module as mm
print(mm.add(3,4))
```
my_package 내부 스크립트를 직접 실행할 때는 files.my_module 경로를 사용할 수 있다. sys.path와 실행 방식에 따라 달라지므로 무조건 현재 터미널 폴더만 기준이라고 생각하지 않기.
```python
import sys
print(sys.path)
```
패키지의 상위 경로에서 python -m my_package.<모듈명> 실행하는 방식도 가능.
ModuleNotFoundError 시 파일 이름, import 경로, 스크립트 위치, 선택된 Python 환경 점검.
