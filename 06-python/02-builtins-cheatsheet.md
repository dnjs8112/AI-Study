# 02. 내장 함수와 실전 문법

[목차](README.md) · [함수와 Lambda](03-functions-lambda.md)

## 1. 입력 패턴 — 반드시 구분

| 입력 요구 | 코드 | 결과 |
|---|---|---|
| 문자열 하나 | `input()` | str |
| 정수 하나 | `int(input())` | int |
| 실수 하나 | `float(input())` | float |
| 여러 문자열 | `input().split()` | list[str] |
| 정수 2개 | `a, b = map(int, input().split())` | 각각 int |
| 여러 정수 저장 | `list(map(int, input().split()))` | list |
| 여러 실수 저장 | `list(map(float, input().split()))` | list |
| 여러 정수 튜플 | `tuple(map(int, input().split()))` | tuple |
| 중복 없는 정수 | `set(map(int, input().split()))` | set |

정수가 여러 개라고 반드시 map을 써야 하는 것은 아니지만 각 원소를 일괄 변환하기에 편리하다. `int(input().split())`는 리스트 자체를 int에 전달하므로 TypeError. `map(int, input())`는 문자열을 문자 단위로 처리하므로 정수 하나를 읽는 방법이 아니다. 언패킹은 원소 수가 맞아야 한다.

## 2. 반환 타입이 다음 연산을 결정한다

| 함수 또는 메서드 | 반환 타입/결과 |
|---|---|
| input | str |
| split | list |
| int / float / str | int / float / str |
| len / index / count | int |
| map / zip / enumerate / filter | Iterator |
| range | range (불변 Sequence, Iterator 자체는 아님) |
| sorted | list |
| reversed | 역순 Iterator (지원되는 객체) |
| min / max | 원래 원소 하나 |
| sum | 덧셈 결과 |
| in / not in | bool |
| d.keys / d.values / d.items | dict_keys / dict_values / dict_items |
| print / list.sort / list.append | None |
| list.pop / dict.pop | 삭제한 원소/값 |
| type | 타입 객체 |
| id | 객체 identity를 표현하는 정수 |

### Iterator는 소진된다

~~~python
a = map(int, ['10', '20', '30'])
# a[0], a.index(20), a - 1  # 사용 불가
print(sum(a))  # 60
print(sum(a))  # 0
print(*a)      # 줄바꿈만
~~~

map의 결과가 필요할 때 함수가 실행된다. 재사용하거나 위치에 접근하려면 먼저 list 또는 tuple로 구체화한다.

~~~python
a = list(map(int, input().split()))
print(min(a), max(a), sum(a))
~~~

한 번만 사용할 때는 `sum(map(int, input().split()))`처럼 바로 처리 가능. 모든 Iterable이 재사용 가능한 것은 아니다(Iterator도 Iterable이다). list나 range 같은 컨테이너는 새로운 반복자를 얻어 다시 반복할 수 있다.

~~~python
it = iter([10, 20])
next(it)  # 10
next(it)  # 20
# next(it)  # StopIteration
~~~

## 3. 위치, 존재 여부, 횟수, key

~~~python
a = [10, 20, 30, 20, 40]
~~~

| 목적 | 코드 | 결과 |
|---|---|---|
| 위치를 알고 값 접근 | `a[1]` | 20 |
| 값을 알고 최초 위치 검색 | `a.index(20)` | 1 |
| 특정 위치부터 검색 | `a.index(20, 2)` | 3 |
| 존재 여부 | `20 in a` | True |
| 등장 횟수 | `a.count(20)` | 2 |
| 원소 개수 | `len(a)` | 5 |

index는 찾지 못하면 ValueError; -1을 반환하지 않는다. count는 0, in은 False. 문자열의 find는 찾지 못하면 -1을 반환한다(보충).

### dict의 대괄호는 위치가 아닌 key 조회

~~~python
d = {'kim': 100, 'lee': 80, 'park': 90}
d['lee']  # 80
# d[0]    # KeyError: 0이라는 key가 없음
~~~

| 목적 | 코드 |
|---|---|
| 이름만 | `d.keys()` |
| 값만 | `d.values()` |
| (key, value) 쌍 | `d.items()` |
| 값의 합 | `sum(d.values())` |
| 가장 큰 값 | `max(d.values())` |
| key 존재 여부 | `'kim' in d` |
| value 존재 여부 | `100 in d.values()` |
| 없는 key도 안전하게 조회 | `d.get('no', 0)` |
| 가장 큰 value의 key | `max(d, key=d.get)` |

dict 자체를 반복하면 key를 제공한다. keys/values/items는 view 객체이며 일반적으로 원본 변경을 반영한다.

## 4. 슬라이싱과 range

~~~python
a = [10,20,30,40,50,60,70,80]
a[2:-2]  # [30,40,50,60]
a[:3]    # [10,20,30]
a[2:]    # 앞 2개 제외
a[:-2]   # 뒤 2개 제외
a[-3:]   # 마지막 3개
a[::-1]  # 역순
a[::2]   # [10,30,50,70]
~~~

시퀀스의 위치는 0부터, 음수 인덱스 -1은 마지막 원소. `a[start:stop:step]`에서 stop 제외, step=0은 오류. 리스트는 슬라이스 대입으로 내용을 바꿀 수도 있다.

~~~python
a = [1, 2, 3, 4]
a[1:3] = [20, 30, 40]  # [1,20,30,40,4]
~~~

| 숫자 범위 | 코드 |
|---|---|
| 0~n-1 | `range(n)` |
| 1~n | `range(1,n+1)` |
| a와 b 사이 (두 끝 제외, a<b) | `range(a+1,b)` |
| 0부터 n개의 3의 배수 | `range(0,n*3,3)` |
| n~1 역순 | `range(n,0,-1)` |
| 두 수 사이의 합 | `sum(range(a+1,b))` |

range는 기존 데이터를 조회하지 않고 일정 범위의 정수를 표현하는 시퀀스다. 모든 값을 리스트로 미리 저장하지 않는다.

## 5. map / zip / enumerate

| 함수 | 하는 일 | 사용법 |
|---|---|---|
| map | 원소마다 함수 적용 | `map(func, data)` |
| zip | 대응 원소 짝짓기 | `zip(a,b)` |
| enumerate | 번호 붙이기 | `enumerate(a,1)` |
| filter (보충) | 참인 조건의 원소만 제공 | `filter(func,data)` |

~~~python
list(map(int, ['1','2']))  # [1,2]
list(map(pow, [10,4], [2,3]))  # [100,64]
list(zip(['a','b'], [10,20]))  # [('a',10),('b',20)]
list(enumerate(['a','b'],1))  # [(1,'a'),(2,'b')]
~~~

map과 zip은 여러 iterable의 길이가 다르면 기본적으로 짧은 쪽에서 끝난다. enumerate의 두 번째 인자는 시작 번호이며 원본의 시작 인덱스를 뜻하지 않는다.

~~~python
d = dict(zip(names, prices))  # 이름 → 가격
d = dict(enumerate(names, 1)) # 번호 → 이름
d = dict(zip(range(1, len(names)+1), names))
~~~

위 세 줄은 각각 names와 prices가 정의되어 있다는 전제의 활용 예시다.

## 6. Packing / Unpacking / print

~~~python
a = 10, 20, 30
x, y, z = a
first, *rest = a  # first=10, rest=[20,30]
x, y = y, x       # swap
~~~

| 코드 (a=[10,20,30]) | 출력 |
|---|---|
| `print(a)` | [10, 20, 30] |
| `print(*a)` | 10 20 30 |
| `print(*a, sep='-')` | 10-20-30 |
| `print(*a, sep='')` | 102030 |
| `print(*a, sep='\n')` | 원소마다 한 줄 |

별표는 자료형을 문자열로 변환하는 것이 아니다. 함수 호출에서 원소를 개별 위치 인자로 펼친다. sep는 인자 사이, end는 마지막에 들어간다. print(a, sep='-')는 인자가 하나이므로 리스트 내부에 sep가 적용되지 않는다.

문자열을 생성해야 한다면 `'-'.join(['a','b'])`를 쓸 수 있다(보충). 리스트 안에 정수가 있다면 `'-'.join(map(str,a))`. 단순 출력만 필요한 자리 뒤집기 과제는 join 없이 print 언패킹으로 해결 가능하다.

## 7. 주요 내장 함수의 세부 규칙

| 함수 | 기억할 점 |
|---|---|
| len | 바깥 컨테이너의 직접적인 원소 개수 |
| min/max | 튜플·문자열은 왼쪽부터 사전식 비교; 동률이면 먼저 등장한 원소 |
| sum | 초기값 기본 0; 초기값을 바꿀 수 있음 |
| round | 정확한 중간값은 짝수 방향; float 오차 주의 |
| abs | 절댓값 |
| pow(a,b) | a의 b제곱 |
| pow(a,b,c) | 정수 모듈러 거듭제곱 |
| divmod(a,b) | (몫, 나머지) |
| eval | 문자열 표현식 평가 (신뢰할 수 없는 입력에는 금지) |
| sorted | 새 list 반환, reverse/key 옵션 |
| set | 순서 보장이 필요 없는 중복 제거 |
| all / any (보충) | 모두 참 / 하나라도 참 |

~~~python
t = ((1,2,3), (1,3), (0,))
len(t)       # 3
max(t)       # (1,3)
sum(t, ())   # (1,2,3,1,3,0)
# sum(t)     # TypeError: 0 + tuple
sum([1,2,3], 10) # 16
sum([[1,2],[3,4]], []) # [1,2,3,4]
round(3.5)   # 4
round(4.5)   # 4
round(-3.5)  # -4
round(-4.5)  # -4
round(1236,-2) # 1200
~~~

sum(t, ())는 빈 튜플을 시작값으로 튜플을 연결한다. 큰 중첩 시퀀스의 연결에서는 itertools.chain 등이 더 효율적일 수 있다. 문자열 연결에는 sum을 쓰지 않는다. eval은 리스트 객체를 전달하면 TypeError이며, 실제 입력 파싱에는 입력 구조에 맞는 안전한 방법을 선택한다.

## 8. 함수와 메서드, 정렬과 원본 변경

~~~python
a = [3,1,2]
b = sorted(a)  # a는 [3,1,2], b는 [1,2,3]
a.sort()       # a 자체가 [1,2,3]
c = a.sort()   # c는 None
~~~

함수: len(a), sum(a), sorted(a). 메서드: a.index(2), a.count(2), a.sort(), a.append(10). 모든 메서드가 None을 반환하는 것은 아니므로 반환값을 확인한다.

## 9. 오류 예방 요약

| 흔한 오답 | 문제 | 수정 방향 |
|---|---|---|
| `int(input().split())` | int에 리스트 전달 | `map(int, ...)` |
| `str(map(...))` | 반복자의 문자 표현 | `list(map(...))` |
| `map(...)[0]` | 위치 접근 불가 | 먼저 list |
| `d[0]` | key 0 조회 | `d[key]` 또는 `d.values()` |
| `a[m]`로 m의 존재 확인 | 위치 접근 | `m in a` |
| `index(x) == -1` | 미존재 시 예외 | `x in a` |
| `print(a, sep='-')` | 인자 1개 | `print(*a, sep='-')` |
| `b = a.sort()` | b는 None | `b = sorted(a)` |
| `reverse=Ture` | True 오타 | `reverse=True` |
| `map(int(), a)` | 함수 호출 결과 전달 | `map(int,a)` |

[공식 내장 함수](https://docs.python.org/ko/3/library/functions.html) · [내장 자료형](https://docs.python.org/ko/3/library/stdtypes.html)
