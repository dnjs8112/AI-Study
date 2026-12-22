# 01. 기초 문법과 객체

[목차](README.md) · [내장 함수와 실전 문법](02-builtins-cheatsheet.md)

## 1. 실행 방식, 자료형과 출력

CPython은 소스 코드를 바이트코드로 컴파일해 실행한다. C와 달리 변수 이름에 고정된 자료형을 선언하지 않고, 들여쓰기로 코드 블록을 구성한다. `#`는 주석이다. 내장 함수를 이용하면 Python 수준의 반복문을 직접 작성하지 않아도 된다.

~~~python
total = sum(range(10000001))
print("Welcome", "Python", sep=" ::: ", end=" ")
print("World!")  # Welcome ::: Python World!
~~~

| 타입 | 예시 | 가변성 |
|---|---|---|
| int | 10, -20, 0b1111, 0o17, 0xf | 불변 |
| float | 3.14, 1e-3 | 불변 |
| bool | True, False | 불변 |
| str | 'hello', "hello" | 불변 |
| tuple | (1, 2) | 불변 |
| list | [1, 2] | 가변 |
| set | {1, 2} | 가변 |
| dict | {'a': 1} | 가변 |
| NoneType | None | 불변 |

Python의 한 글자도 str이다. 작은따옴표·큰따옴표는 동일한 종류의 문자열을 만들고, 삼중 따옴표는 여러 줄 문자열에 쓸 수 있다. raw string은 백슬래시를 그대로 표현할 때 유용하지만 마지막이 홀수 개의 백슬래시로 끝날 수 없다.

~~~python
print('"') 
print("'")
print(r"Hi\nPython")  # 백슬래시와 n을 그대로 출력
~~~

## 2. 입력, 형변환, 참·거짓

| 코드 | 결과 |
|---|---|
| `input()` | str |
| `'10 20'.split()` | ['10','20'] |
| `'a, b'.split(',')` | ['a',' b'] |
| `int(' 10 ')` | 10 |
| `int('3.14')` | ValueError |
| `int(float('3.14'))` | 3 |
| `int(-3.5)` | -3 |
| `str(10)` | '10' |
| `bool('0')` | True |
| `bool(0)`, `bool([])` | False |

`split()`은 연속 공백을 구분자로 처리하고, `split(',')`은 쉼표만 기준으로 분리한다. `strip()`은 문자열의 앞뒤 공백을 제거한다.

True와 False는 정수 1과 0처럼 사용할 수 있다. `True == 1`이 참이어도 `True == 2`는 거짓이다. bool(2)는 참이다.

## 3. 연산자와 출력 형식

| 연산 | 예시 | 의미 |
|---|---|---|
| / | 7 / 2 = 3.5 | 나눗셈 |
| // | 7 // 2 = 3 | 내림 나눗셈 |
| % | 7 % 2 = 1 | 나머지 |
| ** | 2 ** 3 = 8 | 제곱 |
| = | a = 10 | 대입 |
| == | a == 10 | 값 비교 |
| is | a is b | 객체 동일성 |
| in | 10 in a | 포함 여부 |

음수는 `int(-3.5) == -3`, `-7 // 2 == -4`. int는 0 방향 절사, //는 아래 방향 내림이다. 양의 정수의 마지막 자리: `n % 10`, 천 원 미만 절사: `n // 1000 * 1000`. 반복 그룹 배정에는 나머지 연산을 사용한다.

~~~python
n = 1234
n // 1000       # 1
n // 100 % 10   # 2
n // 10 % 10    # 3
n % 10          # 4
~~~

| 형식 | 예시 |
|---|---|
| `'{0} {1}'.format('a','b')` | a b |
| `'{:05d}'.format(123)` | 00123 |
| `'{:.2f}'.format(3.14159)` | 3.14 |
| `'{:*>5}'.format('Hi')` | ***Hi |
| `'{:,}'.format(1234)` | 1,234 |
| `'{:.2%}'.format(0.245)` | 24.50% |
| `f'{n:05d}'` | f-string |
| `'{{}}'.format()` | 중괄호 자체 |

정렬: `<` 왼쪽, `>` 오른쪽, `^` 가운데. 숫자는 최소 출력 폭이며 문자열을 잘라내지 않는다. format 인덱스는 0부터 시작하며 전달된 인자 범위를 넘으면 오류가 발생한다.

## 4. Class, Object, Instance, Name

클래스는 객체의 타입과 동작을 정의한다. 인스턴스는 특정 클래스에 속하는 객체. 변수는 객체 자체가 아니라 객체에 연결되는 이름이다.

~~~python
a = 10
type(a)   # int 클래스
type(int) # type 클래스
a = 3.14  # 10이 변한 것이 아니라 a가 다른 객체를 참조
~~~

객체의 세 가지 속성: identity, type, value. CPython의 id()는 객체 주소에 해당하나 언어 차원의 보장은 객체 생존 중 고유하고 일정한 정수라는 것이다.

~~~python
a = [1, 2]
b = [1, 2]
c = a
a == b  # True
a is b  # False
a is c  # True
~~~

Namespace는 이름을 객체에 연결하는 공간. Name resolution은 보통 LEGB(Local → Enclosing → Global → Built-in) 순서로 이름을 찾는다.

~~~python
id = 10
# id(20)  # TypeError: 내장 함수가 가려짐
del id
print(id(20))
~~~

내장 함수 이름을 변수명으로 사용할 수 있지만 피한다. if, def, class 등의 예약어는 이름으로 사용할 수 없다. 함수와 Namespace의 상세 내용은 [03](03-functions-lambda.md) 참조.

연산자 오버로딩: 같은 +라도 int는 덧셈, str은 문자열 연결, list는 리스트 연결을 수행한다. 예를 들어 `(3).__add__(4)`는 7이다.

## 5. 컨테이너와 접근 방식

| 종류 | 위치 인덱싱/슬라이싱 | 가변 | 중복 | + / * |
|---|---|---|---|---|
| str | O | X | O | O |
| tuple | O | X | O | O |
| list | O | O | O | O |
| set | X | O | X | X |
| dict | X (key 접근) | O | value만 허용 | X |

str, tuple, list는 Sequence, dict는 Mapping, set은 집합이다. dict는 Python 3.7부터 삽입 순서를 보장하지만 위치 접근은 아니다. set의 순서는 보장되지 않는다.

~~~python
s = ''
t = ()
l = []
s = set()
d = {}
a = (10)    # int
b = (10,)   # tuple
~~~

다중 컨테이너는 대괄호마다 한 단계 들어간다.

~~~python
t = ([1, 3.14, 'name'], 'Yoon', {'a': 1, 'b': 3.14})
t[0][2][3]  # 'e'
t[2]['b']   # 3.14
t[0][0] = 100  # 튜플의 내부 리스트 변경은 가능
# t[0] = 100   # 튜플 슬롯 교체는 불가능
~~~

튜플과 문자열은 불변이어도 새로운 객체를 만들어 대입할 수 있다.

~~~python
(1, 2) + (3, 4)   # (1, 2, 3, 4)
[1, 2] * 2        # [1, 2, 1, 2]
'ab' + 'cd'       # 'abcd'
{1, 2} | {2, 3}   # 합집합
{'a': 1} | {'b': 2} # dict 병합 (Python 3.9+)
~~~

dict 병합에서 중복 key는 오른쪽 값이 우선한다. 집합 연산: 합집합 |, 교집합 &, 차집합 -, 대칭차집합 ^.

## 6. Hashable과 Unique

set의 원소와 dict의 key는 해시 가능해야 한다. int, float, bool, str 및 모든 내부 원소가 hashable인 tuple은 가능하다. list, set, dict는 불가능하다. dict의 value에는 리스트나 딕셔너리도 넣을 수 있다.

~~~python
d = {(1, 2): 100, 'list': [1, 2]}
# {(1, [2]): 100}  # TypeError
~~~

같은 key를 반복 지정하면 마지막 값이 남는다. 숫자 1과 True처럼 같다고 비교되는 key는 별개로 저장되지 않는다. 정확한 기준은 불변성 그 자체가 아니라 hashability다.

## 7. Slot, Multiple Binding, Item Sharing

컨테이너 슬롯에 있는 것은 객체에 대한 참조다. 다음 그림은 개념 모델이며 실제 메모리 레이아웃과 동일하다는 뜻은 아니다.

~~~mermaid
flowchart LR
 A["이름 a"] --> L["list 객체"]
 B["이름 b = a"] --> L
 L --> S0["slot 0"]
 L --> S1["slot 1"]
 S0 --> I["int 1"]
 S1 --> J["int 2"]
~~~

`a[0] = 10`은 1이라는 정수 객체를 수정하지 않고 slot 0의 참조를 바꾼다. 별도로 만든 리스트는 별개 객체지만 원소 객체를 공유할 수 있다. CPython은 작은 정수와 일부 불변 상수를 재사용할 수 있으나 주소 동일성을 일반 규칙으로 가정하면 안 된다.

~~~python
a = [1, 2]
b = a
a += [3]  # 리스트 원본을 확장, b에도 보임
a = a + [4]  # 새로운 리스트를 a에 연결, b에는 4가 없음
~~~

## 8. 얕은 복사와 깊은 복사

~~~python
import copy
a = [[1, 2], [3, 4]]
b = a
c = a.copy()
d = copy.copy(a)
e = copy.deepcopy(a)
a[0][0] = 10
~~~

| 이름 | 외부 컨테이너 | 내부 리스트 | 결과 |
|---|---|---|---|
| a | 원본 | 원본 | [[10,2],[3,4]] |
| b | 공유 | 공유 | [[10,2],[3,4]] |
| c, d | 별도 | 공유 | [[10,2],[3,4]] |
| e | 별도 | 별도 복사 | [[1,2],[3,4]] |

깊은 복사는 변경 가능한 내부 객체까지 복사하는 것이 핵심이다. 불변 정수까지 반드시 새로운 객체로 만들지는 않는다.

~~~python
a = [[0, 0]] * 3
a[0][0] = 10
# [[10, 0], [10, 0], [10, 0]]
~~~

리스트 반복은 내부 객체의 참조를 반복하므로 중첩 리스트 초기화에 주의한다.

## 9. 컨테이너 메서드

| 타입 | 메서드 | 특징 |
|---|---|---|
| str | split, strip, join, find, index, count, upper, lower, replace | 새 문자열 또는 조회 결과; 원본 불변 |
| list | append, extend, insert, remove, pop, clear, sort, reverse, copy, index, count | 변경 메서드 대부분 None, pop은 삭제한 값 반환 |
| tuple | index, count | 위치·횟수 조회 |
| set | add, remove, discard, update | discard는 없는 값도 허용 |
| dict | keys, values, items, get, pop, update | key 기반; view는 변경 사항 반영 |

join/replace 등 일부 문자열 메서드는 보충 내용이며 초기 실습에서 아직 배우지 않았다는 조건이 있었으므로 제한된 문제에서는 사용하지 않는다.

~~~python
a = [1, 2]
a.append([3, 4])  # [1, 2, [3, 4]]
b = [1, 2]
b.extend([3, 4])  # [1, 2, 3, 4]
~~~

[공식 문서: 데이터 모델](https://docs.python.org/ko/3/reference/datamodel.html) · [내장 자료형](https://docs.python.org/ko/3/library/stdtypes.html) · [copy](https://docs.python.org/ko/3/library/copy.html)
