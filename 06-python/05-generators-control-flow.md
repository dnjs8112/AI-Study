# 05. 비교·Generator·Comprehension·제어문

2026-12-21~22 추가 학습 노트. 기존 [기초 문법](01-basics-objects.md), [내장 함수](02-builtins-cheatsheet.md), [함수와 Lambda](03-functions-lambda.md)를 전제로, 새로 학습한 동작과 헷갈린 부분만 보완한다. 12/23 시험 범위(10과 주요 Container 메서드까지)에 해당하는 복습용 내용이다. 예제는 각각 독립적으로 실행한다.

[기존 목차](README.md) · [추가 실습과 메서드](06-practice-and-methods.md)

## 1. 비교, Truth Value, all / any

- `==`: 값 비교. `is`: 객체 동일성 비교. 작은 정수 객체 재사용은 CPython 구현 특성이므로 값 비교에는 ==를 사용한다.
- `0 <= x < 10`: 두 조건을 연결한 범위 비교. 앞 조건이 거짓이면 뒤 비교를 수행하지 않는다.
- `x if c else y`: 조건부 표현식. c가 참이면 x, 거짓이면 y를 평가하여 결과를 제공한다.
- `if not n % i:`는 정수에 대해 `if n % i == 0:`과 같다. 나머지 0이 False이고 not으로 뒤집히기 때문이다.

~~~python
a = [1, 2, 3]
b = [1, 2, 3]
c = a
print(a == b, a is b, a is c)  # True False True
print(a[1] is c[1])  # True
~~~

Iterable은 for에서 원소를 하나씩 얻을 수 있는 객체다. str, list, tuple, set, dict, range 및 iterator 등이 해당한다. 정수와 실수 자체는 iterable이 아니다. dict 반복의 기본 대상은 key다.

| 함수 | 검사 방식 | 빈 iterable |
|---|---|---|
| all(it) | 모든 원소가 참인가? 최초 거짓에서 중단 | True |
| any(it) | 하나라도 참인가? 최초 참에서 중단 | False |

~~~python
all([True, None, -1])  # False
any([None, True, 0])   # True
all([1, -1, 'str'])    # True
all([])                # True
any([])                # False
~~~

첫 번째 원소는 특별한 판단 기준이 아니다. 각 원소의 truth value를 판단한다. None, 0, 빈 문자열, 빈 컨테이너는 거짓. 음수나 비어 있지 않은 문자열(예: 'False')도 참이다.

~~~python
score = [80, 90, 50, 70]
all(x >= 60 for x in score)  # False
any(x < 60 for x in score)   # True
~~~

## 2. Generator Expression

기본 형태: `(expression for target in iterable if condition)`. if는 선택 사항이다. 생성 시 결과 전체를 미리 저장하지 않고, 소비 시 원소를 하나씩 계산한다. generator는 iterator이며 다 소비한 뒤 다시 사용하면 값이 없다.

~~~python
t = (1, -3, 7, -2, 8)
g = (x*x for x in t)
print(*g)  # 1 9 49 4 64
print(*g)  # 빈 줄
~~~

| 요구 | map/lambda/filter | Generator |
|---|---|---|
| 정수 변환 | map(int,t) | (int(x) for x in t) |
| 제곱 | map(lambda x: x*x,t) | (x*x for x in t) |
| 절댓값 | map(abs,t) | (abs(x) for x in t) |
| 짝수 제곱 | map(lambda x:x*x,filter(lambda x:x%2==0,t)) | (x*x for x in t if x%2==0) |

이미 함수가 있으면 map이 간결할 수 있고, 연산과 필터를 함께 표현하면 generator가 읽기 편할 수 있다.

### 평가 순서: 반복 대상 → 필터 → 결과 표현식

~~~python
t = (1, -3, 7, -2, 8, 9)
g = (x*x for x in t if x > 0 if x % 3)
print(*g)  # 1 49 64
~~~

연속 if는 중첩 if와 같다. 앞 조건이 거짓이면 뒤 조건은 검사하지 않는다. 위의 두 필터는 `if x > 0 and x % 3`으로도 표현 가능하다.

- 앞부분에는 결과를 제공하는 표현식이 필요하다. 일반 대입문 `x[0] = '*'`는 사용할 수 없다.
- str은 immutable이어서 일반 for에서도 문자 하나를 직접 대입할 수 없다. `'*' + x[1:]`처럼 새 문자열을 만든다.
- print는 출력 후 None을 반환하므로 `(print(x) for x in t)`는 소비 시 x들을 출력하면서 None을 생성한다.
- 함수의 유일한 인자가 generator 표현식일 때 별도의 소괄호를 생략할 수 있다: `sum(x*x for x in t)`.

## 3. 다중 for와 평탄화

~~~python
s1, s2 = 'abc', '1234'
print(*(x+y for x in s1 for y in s2))
# a1 a2 a3 a4 b1 b2 b3 b4 c1 c2 c3 c4
~~~

앞 for가 바깥 반복, 뒤 for가 안쪽 반복이다. 위 코드는 다음과 같은 순서로 값을 생성한다.

~~~python
for x in s1:
    for y in s2:
        print(x+y, end=' ')
~~~

~~~python
m = ((11,2,33,4), (5,6), (90,10,11,12))
r = tuple(y for x in m for y in x)
print(r)  # (11, 2, 33, 4, 5, 6, 90, 10, 11, 12)
print(min(r), max(r), sum(r))  # 2 90 184
~~~

첫 for에서 내부 튜플 하나를 x로 받고, 두 번째 for에서 그 튜플의 정수를 y로 받는다. 이를 한 단계 평탄화(flatten)한다고 한다. 각 내부 튜플의 길이가 달라도 가능하다.

## 4. Comprehension — 결과 자료형 선택

~~~python
t = (1, 3, 7, 2, 6, 8)
g = (x*x for x in t)        # generator
l = [x*x for x in t]        # list
s = {x*x for x in t}        # set
d = {x: x*x for x in t}     # dict
u = tuple(x*x for x in t)   # tuple
~~~

| 생성 대상 | 직접 작성 | Generator를 생성자에 전달 |
|---|---|---|
| list | [x for x in t] | list(x for x in t) |
| set | {x for x in t} | set(x for x in t) |
| dict | {k:v for k,v in t} | dict((k,v) for k,v in t) |
| tuple | 별도 comprehension 문법 없음 | tuple(x for x in t) |

Comprehension은 즉시 컨테이너를 생성한다. 튜플이 immutable이라 생성이 불가능한 것이 아니라, (식 for ...)가 generator 표현식으로 정의되어 있기 때문에 tuple()을 사용한다. set은 중복을 제거하고 순서를 보장하지 않는다.

~~~python
t = (('a',90), ('b',80), ('c',95))
d1 = {x[0]: x[1] for x in t if x[1] > 85}
d2 = {k:v for k,v in t if v > 85}
d3 = dict((k,v) for k,v in t if v > 85)
# 모두 {'a': 90, 'c': 95}
~~~

for 뒤에 여러 변수를 작성하면 각 원소를 unpack한다. `k:v`는 dict comprehension에만 쓰며 generator에서 key/value 쌍은 (k,v) 튜플로 만든다.

### 다차원 리스트 초기화 (Multiple Binding 방지)

~~~python
a = [[]] * 4
a[0].extend((1,2))
print(a)  # [[1,2],[1,2],[1,2],[1,2]]

b = [[] for i in range(4)]
b[0].extend((1,2))
print(b)  # [[1,2],[],[],[]]
~~~

~~~python
bad = [[0]*3]*4
good = [[0]*3 for i in range(4)]
bad[0][0] = 1
good[0][0] = 1
assert bad[0] is bad[1]
assert good[0] is not good[1]
# bad: 모든 행의 첫 칸이 1
# good: 첫 행의 첫 칸만 1
~~~

외부 * 연산은 같은 내부 리스트 참조를 반복한다. comprehension은 각 반복에서 새로운 내부 리스트를 평가한다. 정수 0은 불변이므로 안쪽 [0]*3은 이 사례에서 문제 없다.

## 5. 일반 for — 인덱스, 요소, 언패킹

~~~python
t = ('kim','lee','park')
for i in range(len(t)): print(t[i])  # 위치 사용
for x in t: print(x)                 # 값 사용
for i,x in enumerate(t): print(i,x) # 위치와 값 모두
~~~

enumerate는 (번호, 원소) 튜플을 하나씩 제공한다. `for i,x`로 두 값으로 나누어 받으면 print(i,x)는 0 kim처럼 출력된다. `for x in enumerate(t): print(x)`라면 (0,'kim') 형태가 유지된다.

~~~python
for a,b,*c in [(1,2,3,4), (-1,-2)]:
    print(a,b,c)
# 1 2 [3, 4]
# -1 -2 []

for a,*b,c in [(1,2,3,4), (-1,-2)]:
    print(a,b,c)
# 1 [2, 3] 4
# -1 [] -2
~~~

별표가 붙은 변수는 나머지 원소를 리스트로 받는다. `for j in i`에서 i가 정수이면 TypeError. 반복 횟수는 `range(i)`로 표현한다. for 안에서 j += 1을 해도 iterator의 다음 원소는 바뀌지 않는다.

## 6. 조건·반복·else의 관계

| 구조 | 동작 |
|---|---|
| if → elif → else | 첫 참인 분기만 실행; 모두 거짓이면 else |
| 독립적인 if 여러 개 | 각각 검사 |
| 중첩 if | 바깥 조건이 참일 때 내부 검사 |
| for | iterable에서 다음 원소를 얻어 반복 |
| while | 조건이 참인 동안 반복 |
| break | 가장 가까운 반복문 탈출 |
| continue | 가장 가까운 반복문의 다음 반복으로 이동 |
| pass | 아무 동작도 하지 않음 |
| for/while-else | break 없이 정상 종료되면 실행(0회 반복 포함) |

~~~python
for i in range(3):
    if i == 1:
        break
else:
    print('완주')  # 출력 안 됨
~~~

else의 소속은 들여쓰기로 판단한다. 반복문 안에서 break가 발생하면 그 반복문의 else를 건너뛴다. 오류나 return으로 빠져나갈 때도 정상 완료가 아니다.

### 누적 변수와 Scope

일반 if/for/while은 새로운 지역 스코프를 만들지 않는다. def는 지역 스코프를 만든다. Python 3의 comprehension/generator 반복 변수도 외부 이름으로 유출되지 않는다.

~~~python
total = 0
for x in [1,2,3]:
    total += x
print(total)  # 6
print(x)      # 3

x = 100
l = [x for x in range(3)]
print(x)      # 100
~~~

반복문 전에 초기화, 반복문 안에서 누적, 반복문 뒤에서 출력 또는 return. 함수가 한 번 호출되어 그 안에서 반복하면 지역 누적 변수를 사용해도 된다. 함수 호출 간 상태 유지가 필요한 기존 누적 덧셈 문제와 구분한다.

| 목적 | 초기값 | 반복 안 |
|---|---|---|
| 합 | total=0 | total += x |
| 개수 | count=0 | count += 1 |
| 곱 | total=1 | total *= x |
| 수집 | result=[] | result.append(x) |

## 7. 시험 직전 설계 기준

1. 입력 데이터의 타입과 원소 하나의 구조를 확인한다.
2. 무엇을 반복할지 결정한다 (행, 열, 값, 위치, 조건).
3. 어떤 상황만 처리할지 if로 표현한다.
4. 결과를 저장할 변수를 반복문 밖에 초기화한다.
5. 출력/return의 들여쓰기를 확인한다.
6. 문제에서 요구한 문법 제한과 공백·줄바꿈을 지킨다.

한 줄 표현식이 막히면 일반 for/if를 먼저 작성하고 나중에 comprehension으로 줄인다. C의 알고리즘 사고 방식은 그대로 활용할 수 있다.

공식 참고: [제어 흐름](https://docs.python.org/ko/3/tutorial/controlflow.html) · [자료 구조](https://docs.python.org/ko/3/tutorial/datastructures.html) · [표현식](https://docs.python.org/ko/3/reference/expressions.html) · [내장 함수](https://docs.python.org/ko/3/library/functions.html)
