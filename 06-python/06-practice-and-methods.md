# 06. 추가 실습과 주요 Container 메서드

2026-12-21~22 학습에서 새로 다룬 문제와 오답 원인을 정리한다. [기존 실습](04-practice.md)의 문제는 반복하지 않는다. 각각 독립적으로 실행할 수 있는 예제이며 원본 교재 전체를 복제하지 않는다.

[기존 목차](README.md) · [Generator와 제어문](05-generators-control-flow.md)

## 1. 함수 — 외부에서 반복하는 경우

### 쓰레기 청소: 문자열에 괄호를 붙여 전역 리스트에 추가

~~~python
def clean(x):
    bin.append('(' + x + ')')

bin = []
for y in input().split():
    clean(y)
    print(bin)
~~~

입력: cup dish can

~~~text
['(cup)']
['(cup)', '(dish)']
['(cup)', '(dish)', '(can)']
~~~

함수는 호출당 문자열 하나를 받는다. 이미 외부 for가 input과 반복을 담당한다. tuple('cup')은 ('c','u','p')를 생성하므로 괄호 문자열과 다르다. append는 객체 하나를 맨 뒤에 추가하며 반복 자체를 수행하지 않는다. 전역 리스트의 내부 변경이므로 global이 불필요하다. bin은 과제 지정 이름이며 일반 코드에서는 내장 bin()을 가리지 않는 변수명을 권장한다.

### 원하는 장식으로 꾸미기 — 기본 매개변수

~~~python
def func(n, z='*'):
    return z+n+z

s, x = input().split()
print(func(s,x))
print(func(s))
~~~

kim %%% → %%%kim%%% / *kim* (각각 한 줄). 함수 이름을 동일하게 두 번 정의하면 뒤의 정의가 앞을 덮어쓴다. 인자 생략 시 기본값을 지정한다. 이미 외부 print가 있으므로 함수는 return을 사용한다.

## 2. Generator 활용 — 제곱 및 문자열 가공

~~~python
t = (1,3,7,2,6,8)
l = list(map(lambda x:x*x,t))
l1 = list(x*x for x in t)
l2 = [x*x for x in t]
print(l,l1,l2,sep='\n')
~~~

세 결과 모두 [1,9,49,4,36,64]. generator를 요구하는 문제는 두 번째 방식 사용.

### a로 시작하는 단어만 선택하고 첫 글자를 *로 교체

~~~python
t = input().split()
y = ('*' + x[1:] for x in t if x[0] == 'a')
print(*y)
~~~

apple and love a will aaa a! xxx → *pple *nd * *aa *!

- input.split()은 함수 객체에 split을 호출하므로 오류. input().split()으로 호출 결과를 분리한다.
- x[1::]와 x[1:]은 동일하다.
- x[0]='*'는 문자열 불변성과 generator의 표현식 문법 때문에 불가능하다.
- 대안: x.replace('a','*',1). 첫 글자 필터는 그대로 유지한다.
- 마지막 print의 닫는 괄호를 확인한다.

## 3. 조건문 — 주차 요금

10분 미만 무료, 10~30분 500원, 초과 시간은 시작된 10분 단위마다 300원, 최종 상한 50000원. 음이 아닌 정수 분을 가정한다.

~~~python
time = int(input())
if time < 10:
    fee = 0
elif time <= 30:
    fee = 500
else:
    extra = time - 30
    fee = 500 + ((extra+9)//10)*300
fee = min(fee,50000)
print(fee)
~~~

| 입력 | 출력 |
|---:|---:|
| 9 | 0 |
| 20 | 500 |
| 30 | 500 |
| 31 | 800 |
| 42 | 1100 |
| 2740 | 50000 |

올림 공식: 음이 아닌 정수 x와 양의 정수 d에 대해 (x+d-1)//d. 또는 count=extra//10 후 extra%10!=0이면 count+=1. 상한은 min, 하한은 max를 사용한다.

## 4. for 활용 — 합계와 이름 위치 찾기

### sum 함수 직접 구현 (sum, len 사용 금지)

~~~python
def my_sum(y):
    total = 0
    for x in y:
        total += x
    return total

x = map(int,input().split())
print(my_sum(x))
~~~

8 10 25 4 30 -7 → 70. y는 전체 iterable, x는 정수 하나다. x+=y는 정수와 map을 더하려 하므로 오류. total은 반복 전에 초기화, return은 반복 후 실행. 함수 호출이 한 번이므로 global이 필요 없다.

### 이름의 모든 위치를 한 줄씩 출력

~~~python
t = ('kim','lee','park','kim','song','lee')
s = input()
for i,x in enumerate(t):
    if x == s:
        print(i)
~~~

kim → 0과 3을 각각 한 줄. 이름이 없으면 아무것도 출력하지 않는다. for x in enumerate(t)로 받으면 x는 튜플이므로 x[1]==s 비교 후 print(x[0])을 사용한다. 정수 인덱스를 *로 언패킹하면 오류.

강의의 다른 방법: count로 반복 횟수를 결정하고 index의 시작 위치를 갱신한다.

~~~python
t = ('kim','lee','park','kim','song','lee')
s = input()
p = 0
for i in range(t.count(s)):
    f = t.index(s,p)
    print(f)
    p = f+1
~~~

p가 그대로면 같은 첫 위치를 계속 찾는다. 둘 다 정답이며 enumerate가 상태 변수 없이 한 번 순회하므로 복습 시 우선한다.

## 5. 이중 for — 별 찍기 1~5

제약: print 한 번에 별 하나만 출력. 바깥 for는 줄 수, 안쪽 for는 한 줄의 문자 개수. end=''는 줄바꿈을 막고, 안쪽 반복이 모두 끝나고 print()를 호출한다.

| 모양 | 앞 공백 수 | 별 수 (i=0~4) |
|---|---|---|
| 1. 왼쪽 증가 | 0 | i+1 |
| 2. 왼쪽 감소 | 0 | 5-i |
| 3. 오른쪽 증가 | 4-i | i+1 |
| 4. 오른쪽 감소 | i | 5-i |
| 5. 피라미드 | 4-i | 2*i+1 |

~~~python
# 1번
for i in range(5):
    for j in range(i+1):
        print('*',end='')
    print()

# 2번
for i in range(5):
    for j in range(5-i):
        print('*',end='')
    print()

# 3번
for i in range(5):
    for j in range(4-i):
        print(' ',end='')
    for j in range(i+1):
        print('*',end='')
    print()

# 4번
for i in range(5):
    for j in range(i):
        print(' ',end='')
    for j in range(5-i):
        print('*',end='')
    print()

# 5번
for i in range(5):
    for j in range(4-i):
        print(' ',end='')
    for j in range(2*i+1):
        print('*',end='')
    print()
~~~

피라미드 결과:

~~~text
    *
   ***
  *****
 *******
*********
~~~

3번에서 5-i를 사용하면 모든 줄에 공백 한 칸이 더 들어가 자동 채점 오답이 될 수 있다. 뒤쪽 공백은 필요 없다. '*'[::-1]은 별 하나를 뒤집어도 변화가 없다. 두 안쪽 for가 같은 들여쓰기면 순차 실행이지 삼중 반복이 아니다.

## 6. 2차원 튜플 — 행과 열 변경

~~~python
t = ((1,2,3,4),(5,6,7,8),(9,10,11,12))

for i in range(len(t[0])):
    for j in range(len(t)):
        print(t[j][i],end=' ')
~~~

출력: 1 5 9 2 6 10 3 7 11 4 8 12 (뒤에 공백 하나). 행 길이가 같은 비어 있지 않은 튜플 전제.

len(t)=3행, len(t[0])=4열. 열을 고정하고 행을 움직여야 한다. 바깥 반복 4번, 안쪽 반복 3번. t[j][i]에서 j가 행, i가 열이다. i가 3일 때 t[i]를 조회하면 없는 행에 접근한다.

가로 출력은 길이가 다른 행도 가능하다.

~~~python
t = ((1,2,3),(4,5),(6,7,8,9))
for row in t:
    for x in row:
        print(x,end=' ')
~~~

## 7. for-else — 소수 판별

~~~python
def prime(n):
    if n < 2:
        print('no prime',n)
        return
    for i in range(2,n):
        if n % i == 0:
            print('no prime',n)
            break
    else:
        print('prime',n)

prime(2)
prime(7)
prime(15)
~~~

출력: prime 2 / prime 7 / no prime 15 (각각 한 줄). not n%i와 n%i==0은 정수에서 같은 조건이다. range(2,2)는 비어 있어 바로 else를 실행한다. 0,1,음수는 소수가 아니므로 앞에서 처리했다.

## 8. while — 대문자 X가 입력될 때까지 반복

~~~python
x = input()
while x != 'X':
    print('ERROR')
    x = input()
print('EXIT')
~~~

또는 입력 코드를 한 번만 작성:

~~~python
while True:
    x = input()
    if x == 'X':
        break
    print('ERROR')
print('EXIT')
~~~

입력 3 / x / X → ERROR / ERROR / EXIT (각각 한 줄). C의 !(x=='X')는 Python의 not (x=='X') 또는 x!='X'. while에는 계속 반복할 조건을 넣는다. 대소문자 구분이 필요하다.

## 9. 주요 메서드 실습 — 정렬된 리스트에 전학생 삽입

초기 a=[1,4,7,10]. 정렬 상태 유지, sorted/sort 금지, 0 입력 시 종료.

### 직접 생각한 양쪽 비교 방식

~~~python
a = [1,4,7,10]
while True:
    m = int(input())
    if m == 0: break
    for i in range(len(a)-1):
        if a[i] <= m <= a[i+1]:
            i += 1
            a.insert(i,m)
            break
    else:
        a.append(m)
    print(a)
~~~

이 방식은 양의 정수만 입력한다는 전제에서 올바르다(최솟값 1). 0 종료 조건 자체가 음수를 금지하지는 않는다. 최솟값보다 작은 값도 허용한다면 for 전에 별도로 a.insert(0,m) 처리해야 한다. range(len(a)-1)은 i+1 접근 범위를 보호한다. 삽입 뒤 추가 append는 불필요하다.

### enumerate를 이용한 간결한 방식 (직접 제안한 개선안)

~~~python
a = [1,4,7,10]
while True:
    m = int(input())
    if m == 0: break
    for i,x in enumerate(a):
        if x > m:
            a.insert(i,m)
            break
    else:
        a.append(m)
    print(a)
~~~

| 연속 입력 | 결과 |
|---:|---|
| 3 | [1,3,4,7,10] |
| 1 | [1,1,3,4,7,10] |
| 9 | [1,1,3,4,7,9,10] |
| 12 | [1,1,3,4,7,9,10,12] |
| 0 | 종료 |

insert(i,m)은 기존 i번 요소 앞에 m을 넣는다. i를 증가시키지 않는다. 찾으면 즉시 break해야 순회 중 리스트 변경으로 같은 원소를 반복해서 만나지 않는다. 못 찾으면 for-else로 마지막에 추가한다. x>=m도 정수 정렬 결과는 같다.

## 10. Container 메서드 — 혼동하기 쉬운 사용법 보충

기존 전체 메서드 표는 [01](01-basics-objects.md), 조회·반환값은 [02](02-builtins-cheatsheet.md) 참조. 아래는 이번 실습에 연결되는 세부 규칙과 시험 범위의 보충 참고이며, 모든 메서드를 강의에서 실제 다뤘다는 의미는 아니다.

| 코드 | 의미 / 반환값 |
|---|---|
| a.append(x) | 객체 하나를 뒤에 추가 / None |
| a.extend(it) | iterable의 원소들을 순서대로 추가 / None |
| a.insert(i,x) | i번 요소 앞에 삽입 / None |
| a.remove(x) | 처음 만난 값 x 삭제 / None, 없으면 ValueError |
| a.pop(i) | i번 요소 삭제 및 반환, 생략 시 마지막 |
| del a[i] | 위치로 삭제하는 문장 |
| a.index(x,start,stop) | start부터 stop 미만 범위의 첫 일치 인덱스 / 없으면 ValueError |
| a.count(x) | 값 x의 등장 횟수 |
| a.reverse() | 리스트 자체 역순 / None |
| a.sort(key=...,reverse=...) | 리스트 자체 정렬 / None |
| s.add(x) | set에 원소 하나 추가 |
| s.update(it) | set에 iterable 원소 추가 |
| s.discard(x) | set에서 값 삭제, 없어도 오류 없음 |
| s.remove(x) | set에서 값 삭제, 없으면 KeyError |
| s.pop() | 임의의 set 원소를 제거·반환, 빈 set이면 KeyError |
| d.get(k,default) | key 조회, 없으면 default (기본 None) |
| d.setdefault(k,v) | 기존 값 반환, 키가 없으면 v를 삽입하고 반환 |
| d.update(other) | key/value 추가·갱신 / None |
| d.pop(k,default) | key 삭제 및 값 반환, 없으면 default 또는 KeyError |

~~~python
a = [1,2]
a.append((3,4))  # [1,2,(3,4)]
b = [1,2]
b.extend((3,4))  # [1,2,3,4]
~~~

set 연산: a|b 합집합, a&b 교집합, a-b 차집합, a^b 대칭차집합. 부분집합 비교 a<=b, 진부분집합 a<b. set은 위치 인덱싱을 지원하지 않는다.

## 11. 내일 시험 전 오답 점검

| 문제의 신호 | 선택할 방법 |
|---|---|
| 하나씩 처리하고 합계·개수 유지 | 반복문 밖 초기화, 안에서 += |
| 모든 일치 위치 | enumerate + if |
| 값 하나를 위치에 삽입 | insert(i,x) |
| 찾으면 종료, 끝까지 못 찾으면 추가 | for + break + else |
| 정해진 값이 들어올 때까지 입력 | while True + if + break |
| 단어 첫 글자 교체 | 새 문자열 결합, 슬라이싱 |
| 다차원 리스트 독립 초기화 | [[0]*열수 for i in range(행수)] |
| 출력 모양이 맞는데 오답 | 공백 수, sep/end, 줄바꿈 확인 |
| 함수 호출 결과를 외부에서 출력 | return |
| 인자 생략 시 기본값 | def f(x,y=값) |

공식 참고: [자료 구조](https://docs.python.org/ko/3/tutorial/datastructures.html) · [제어 흐름](https://docs.python.org/ko/3/tutorial/controlflow.html).
