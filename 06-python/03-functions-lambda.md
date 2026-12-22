# 03. 사용자 정의 함수와 Lambda

[목차](README.md) · [실습과 오답 복습](04-practice.md)

## 1. 함수의 정의, 호출, 반환

~~~python
def func(x):
    return x * 2

f = func        # 함수 객체를 참조
a = func(10)    # 호출 결과 20
b = list(map(func, [1, 2, 3]))  # [2, 4, 6]
~~~

`func`는 함수 자체이고 `func(10)`은 호출 결과다. 다른 함수가 실행할 함수를 받는 경우에는 보통 괄호 없이 전달한다. `map(func(), data)`는 func를 즉시 호출하므로 이 예제에서는 인자 누락 오류다.

| 구분 | print | return |
|---|---|---|
| 역할 | 화면에 출력 | 호출자에게 결과 전달 |
| 함수 종료 | 하지 않음 | 현재 함수 호출 종료 |
| 반환값 | None | 지정한 객체 |

~~~python
def f(x):
    print(x * 2)
a = f(10)  # 20을 출력하지만 a는 None

def g(x):
    return x * 2
b = g(10)  # 출력 없음, b=20

def calc(a, b):
    return a+b, a-b
s, d = calc(10, 3)  # 13, 7
~~~

return에 여러 값을 쉼표로 나열하면 튜플을 반환한다. return이 없거나 값 없이 return하면 None이 반환된다.

## 2. Global / Local Namespace

Namespace는 이름과 객체의 연결 관계를 관리하는 공간이다. 함수의 매개변수와 지역 이름은 호출마다 독립적인 영역에 연결된다.

~~~python
def f2():
    global a
    global b
    a = 10
    b = 20
    c = 30 + d
    print(a, b, c)

a, c, d = 1, 3, 5
print(a)
f2()
print(a, b, c)
~~~

출력:

~~~text
1
10 20 35
10 20 3
~~~

| 시점 | Global (필요한 이름만) | Local |
|---|---|---|
| 호출 전 | f2:함수, a:1, c:3, d:5 | 없음 |
| 함수 내부 print 직전 | f2:함수, a:10, b:20, c:3, d:5 | c:35 |
| 호출 종료 | f2:함수, a:10, b:20, c:3, d:5 | 일반적인 지역 사용 종료 |

~~~mermaid
flowchart LR
 subgraph Global
 A["a"] --> I["10"]
 B["b"] --> J["20"]
 C["c"] --> K["3"]
 D["d"] --> L["5"]
 end
 subgraph Local
 LC["c"] --> M["35"]
 end
 L -. "읽기: 30 + d" .-> M
~~~

global은 해당 함수에서 이름을 전역 영역의 이름으로 취급하게 한다. 함수 내부의 단순 읽기는 별도 global 선언 없이 가능하다. 다만 동일 함수에서 그 이름을 지역 변수로 대입하면 읽기에도 지역 규칙이 적용되며, 대입 전에 읽으면 UnboundLocalError가 날 수 있다.

| 상황 | global 필요 여부 |
|---|---|
| 전역 이름 읽기만 | 보통 불필요 |
| 전역 이름 재대입 | 필요 |
| 전역 리스트의 원소 수정 | 불필요 |
| 전역 리스트 이름을 새 리스트로 재대입 | 필요 |
| 지역 이름 대입 | 불필요 |

~~~python
z = 0
def func(n):
    global z
    z += n
    return z

print(*map(func, [1,2,3,4,10]))  # 1 3 6 10 20
~~~

함수 내부에서 매번 z=0을 실행하면 누적이 되지 않는다. 위 실습은 global을 이용하지만, 일반 프로그램에서는 상태를 반환값이나 객체로 관리하는 설계도 고려한다.

### Namespace 직접 확인

~~~python
import pprint as pp
msg = 'happy'

def func(a, b):
    c = a + b
    pp.pprint(locals())
    return c

pp.pprint(globals())
print(func(10, 20))
~~~

globals()는 모듈 전역 딕셔너리, locals()는 현재 지역 이름을 담은 매핑을 보여준다. 모듈 최상위의 locals()는 globals()와 같다. 함수 안 출력은 {'a': 10, 'b': 20, 'c': 30}이고 이어서 30이 출력된다. pprint는 보기 좋게 출력하는 도구다. 내장 이름 목록 확인은 강의 예제의 dir(__builtins__) 또는 일반적으로 import builtins; dir(builtins)를 사용한다. 실제 전체 전역 출력은 환경마다 다르다.

## 3. Mutable / Immutable과 인자 전달

Python의 인자 전달은 모든 객체에서 동일하다. 객체 참조가 매개변수라는 새 이름에 연결된다(Pass by Assignment / Call by Sharing). 불변은 Call by Value, 가변은 Call by Reference처럼 보일 수 있지만 전달 방식이 두 가지로 바뀌지는 않는다. C의 포인터 전달 역시 주소 값을 복사하는 방식이다.

~~~python
def f(x):
    x = 100
a = 10
f(a)
print(a)  # 10
~~~

~~~mermaid
flowchart LR
 A["전역 a"] --> I["int 10"]
 X["지역 x: 처음에는 10 참조"] --> J["int 100: 재대입 후"]
~~~

~~~python
def f(x):
    x[0] = 100
a = [1, 2]
f(a)
print(a)  # [100, 2]
~~~

~~~mermaid
flowchart LR
 A["전역 a"] --> L["공유 리스트 [100, 2]"]
 X["지역 x"] --> L
~~~

~~~python
def f(x):
    x = [100, 2]
a = [1, 2]
f(a)
print(a)  # [1, 2]
~~~

| 함수 내부 동작 | 호출자에서 원본 변경이 보이는가? |
|---|---|
| x = 100 | X |
| x = [100, 2] | X |
| x[0] = 100 (리스트) | O |
| x.append(100) | O |
| x += [100] (리스트) | O |
| x = x + [100] (리스트) | X |

핵심은 화살표(이름의 참조)를 바꾸는지, 공유된 객체 자체를 수정하는지 구분하는 것이다.

## 4. Parameter / Argument와 기본값

Parameter(매개변수)는 함수 정의에서 받는 이름, Argument(인자)는 호출에서 전달하는 값이다. 아래 pPK 등의 약어는 강의에서 사용한 표기이며 Python 공식 용어의 약어는 아니다.

| 강의 표기 | 뜻 | 예시 |
|---|---|---|
| pPK | 위치 또는 키워드로 전달 | a |
| pPKd | 위치 또는 키워드, 기본값 있음 | b=20 |
| pK | 키워드 전용, 필수 | *, c |
| pKd | 키워드 전용, 기본값 있음 | *, d=40 |
| aP | 위치 인자 | func(10) |
| aK | 키워드 인자 | func(a=10) |
| aKd | 생략되어 기본값 사용 (강의 표기) | func() |

~~~python
def func(a, b=20, *, c, d=40):
    return a+b+c+d

func(10, c=30)         # 100
func(a=10, c=30)       # 100
func(10, 20, c=30)     # 100
# func(10,20,30,40)    # TypeError: * 뒤는 키워드 전용
# func(10)            # TypeError: c 누락
~~~

- 일반 위치/키워드 매개변수에서는 기본값 없는 항목을 기본값 있는 항목 뒤에 둘 수 없다. def f(a=10,b)는 SyntaxError.
- * 이후에는 키워드로만 전달한다. 키워드 전용 매개변수는 기본값 있는 항목 뒤에 기본값 없는 항목이 올 수 있다.
- 위치 인자는 일반적으로 키워드 인자보다 앞에 쓴다. 동일한 매개변수에 값을 두 번 전달하면 TypeError.
- 보충: / 앞은 위치 전용, *args는 추가 위치 인자를 튜플로, **kwargs는 추가 키워드 인자를 dict로 받는다.
- 보충: 리스트 같은 가변 기본값은 함수 정의 시 한 번 만들어져 재사용되므로 필요할 때 None을 기본값으로 두고 호출마다 생성한다.

이미 사용한 print의 sep/end, sorted의 key/reverse는 키워드 전용 옵션이다.

## 5. Lambda = 함수 객체

~~~python
def func(x):
    return x[1]

f = lambda x: x[1]
~~~

lambda는 표현식 하나를 평가하여 결과를 반환하는 이름 없는 함수 표현식이다. 여러 문장이 필요한 로직은 def를 사용한다. lambda를 쓸 때 반드시 map을 사용하는 것은 아니다.

| 함수 | 함수 전달 위치 | 반환 결과 |
|---|---|---|
| map | map(func, data) | 변환 결과 Iterator |
| filter (보충) | filter(func, data) | 조건에 맞는 원본 원소 Iterator |
| min | min(data, key=func) | 비교 키가 가장 작은 원본 원소 |
| max | max(data, key=func) | 비교 키가 가장 큰 원본 원소 |
| sorted | sorted(data, key=func) | 원본 원소를 정렬한 새 리스트 |
| sum | sum(map(func, data)) | 변환값의 합 |

key는 lambda 전용 문법이 아니다. min/max/sorted에 정의된 키워드 전용 매개변수로, 일반 def 함수나 abs 같은 내장 함수도 전달할 수 있다. sum과 len에는 key 옵션이 없다.

~~~python
a = [-10, 2, -3]
list(map(abs, a)) # [10, 2, 3]
min(a)            # -10
min(a, key=abs)   # 2
max(a, key=abs)   # -10 (10이 아니라 원래 원소)
~~~

## 6. 동일한 lambda, 다른 반환값

~~~python
t = (('kim',90), ('lee',70), ('park',80))
list(map(lambda x: x[1], t)) # [90,70,80]
min(t, key=lambda x: x[1])   # ('lee',70)
max(t, key=lambda x: x[1])   # ('kim',90)
sorted(t, key=lambda x: x[1]) # [('lee',70),('park',80),('kim',90)]
sum(map(lambda x: x[1], t))  # 240
~~~

~~~mermaid
flowchart TD
 A["원소: (이름, 점수)"] --> B["lambda x: x[1]"]
 B --> C["map: 점수 자체를 제공"]
 B --> D["min/max: 점수 비교 → 원본 하나 반환"]
 B --> E["sorted: 점수 비교 → 원본 정렬"]
~~~

기본 비교에서는 튜플을 왼쪽 원소부터 사전식으로 비교한다. key 함수가 튜플을 반환하면 그 튜플의 왼쪽 값부터 우선 비교한다.

## 7. 다중 정렬 기준

~~~python
t = (('x720',2012,6), ('x730',2012,8),
     ('y6200',2013,1), ('a210',2012,8))

tuple(sorted(t, key=lambda x: (x[1], -x[2])))
# (('x730',2012,8),('a210',2012,8),('x720',2012,6),('y6200',2013,1))
~~~

| 요구 | 비교 키 |
|---|---|
| 연도 오름차순, 월 오름차순 | (x[1], x[2]) |
| 연도 오름차순, 월 내림차순 | (x[1], -x[2]) |
| 연도 내림차순, 월 오름차순 | (-x[1], x[2]) |
| 둘 다 내림차순 | (-x[1], -x[2]) |

숫자에 음수 부호를 붙여 해당 기준의 정렬 방향만 뒤집는다. 실제 원본 값은 변경되지 않는다. reverse=True는 전체 비교 키의 정렬 방향을 뒤집는다. 문자열에는 음수 부호를 붙일 수 없으며, 혼합 방향이 필요하면 안정 정렬을 이용한 여러 번의 정렬이 가능하다.

Python의 sorted와 list.sort는 안정 정렬이다. 키가 같은 원소는 입력 순서를 유지하므로 입력 순서가 마지막 조건이면 불필요한 모델명 등을 비교 키에 추가하지 않는다.

## 8. 함수 선택 순서

1. 현재 원소 하나의 구조를 파악한다(숫자, 문자열, 튜플 등).
2. 전체 변환인가, 조건 필터링인가, 원소 하나 선택인가, 정렬인가?
3. map/filter/min/max/sorted 중 선택한다.
4. lambda가 반환할 값과 비교 우선순위를 결정한다.
5. 최종 반환 타입과 출력 조건을 확인한다.

[공식 문서: 함수 정의](https://docs.python.org/ko/3/tutorial/controlflow.html) · [실행 모델](https://docs.python.org/ko/3/reference/executionmodel.html) · [정렬 HOWTO](https://docs.python.org/ko/3/howto/sorting.html)
