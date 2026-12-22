# 07. 예외 처리 — 시험 범위 외 추가 학습

2026-12-22 수업에서 다룬 try / except / else / finally 정리. 12/23 시험 범위는 10과 주요 Container 메서드까지이며, 이 문서는 시험 범위 밖 복습용이다.

[기존 목차](README.md) · [시험 범위 추가 노트](05-generators-control-flow.md) · [추가 실습](06-practice-and-methods.md)

## 1. try와 except

~~~python
try:
    a = 200
except NameError:
    print('NameError 1')

try:
    a = b
except NameError:
    print('NameError 2')
    b = 50
    a = b

print(a,b)
~~~

b가 아직 정의되지 않았다는 전제에서 출력은 NameError 2와 50 50이다. 첫 try는 정상 실행되고, 두 번째 try에서 NameError가 발생하여 except 내부의 대입문이 a를 50으로 변경한다. try/except는 독립적인 지역 스코프를 만들지 않는다.

## 2. 오류 객체 및 오류 종류

~~~python
try:
    a = int('3.14')
except Exception as e:
    print(type(e))
    print(type(e).__name__,e)
    a = int(3.14)
print(a)
~~~

type(e)는 오류 객체의 클래스, type(e).__name__은 클래스 이름, e의 문자열 표현은 오류 메시지다. 마지막 출력은 3이다. Exception은 대부분의 일반적인 실행 중 예외를 포괄하지만 KeyboardInterrupt, SystemExit 등 BaseException의 일부 하위 클래스는 포괄하지 않는다. 가능한 경우 예상하는 구체적인 예외를 처리한다.

| 오류 | 예시 |
|---|---|
| NameError | 정의되지 않은 이름 참조 |
| TypeError | 'kim' + 1 |
| ValueError | int('3.14') |
| IndexError | [1,2][3] |
| KeyError | 존재하지 않는 dict key 조회 |
| ZeroDivisionError | 1 / 0 |
| AttributeError | input.split() |

## 3. else와 finally

~~~python
try:
    a = 10
    a = b
except NameError:
    print('NameError')
    a = 0
else:
    a += 30
finally:
    a += 40
print(a)
~~~

b가 미정의라면 NameError와 40이 각각 출력된다. try가 정상 완료되면 else를 실행한다. finally는 예외 발생 여부와 상관없이 try 문을 떠날 때 실행되는 정리 구문이다. return으로 함수에서 나가는 경우에도 일반적으로 반환 전에 finally가 실행된다. 강제 프로세스 종료 등까지 보장하는 것은 아니다.

| 구조 | else의 의미 |
|---|---|
| if-else | 앞 조건이 거짓일 때 |
| for/while-else | break 없이 정상 종료 시 |
| try-except-else | try가 예외 없이 정상 완료 시 |

## 4. 여러 오류 처리와 pass

~~~python
n = int(input())
t = (1,'kim',2)
try:
    if n == 2:
        a = b
    else:
        a = t[n] + 1
except TypeError as e:
    print(type(e).__name__,e)
    a = 10
except NameError as e:
    print(type(e).__name__,e)
    a = 20
except IndexError as e:
    print(type(e).__name__,e)
    a = 30
finally:
    print(a)
~~~

b가 미정의이며 n이 0~3인 경우:

| n | 실행 | 예외 | 마지막 a |
|---|---|---|---:|
| 0 | t[0]+1 = 1+1 | 없음 | 2 |
| 1 | 'kim'+1 | TypeError | 10 |
| 2 | a=b | NameError | 20 |
| 3 | t[3]+1 | IndexError | 30 |

n=0일 때 t[0]은 1이지만 +1 때문에 최종 2가 된다. 여기서 else는 if의 else이다. int(input())은 try 밖이므로 정수가 아닌 입력의 변환 오류는 이 예외 처리에서 잡히지 않는다.

~~~python
a = 10
try:
    a = b
except Exception:
    pass
print(a)  # b가 미정의라면 10
~~~

pass는 아무 동작도 하지 않는 문장이다. 예외를 무조건 무시하면 실제 버그를 숨길 수 있으므로 실무에서는 주의한다.

공식 참고: [오류와 예외](https://docs.python.org/ko/3/tutorial/errors.html).
