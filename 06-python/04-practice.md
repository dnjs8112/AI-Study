# 04. 실습 유형과 오답 복습

[목차](README.md) · [실전 문법 요약](02-builtins-cheatsheet.md)

강의와 학습 대화에서 다룬 문제 유형을 복습하기 위해 다시 구성한 예제다. 원문 강의 자료를 복제하지 않으며, 예제 코드는 서로 독립적으로 실행한다. 별도 입력 검증은 문제에서 유효한 입력을 보장하는 경우에 생략했다.

## 1. 기초 입력과 연산

### 정수 두 개와 합

~~~python
a, b = map(int, input().split())
print(a+b)
~~~

입력 10 20 → 30. int(input().split())는 리스트 전체를 int로 바꾸려 하므로 오류.

### 세금 계산 후 천 원 단위 절사

~~~python
p, t = '123456', '12.5'
total = int(int(p) * (1 + float(t)/100))
print(total // 1000 * 1000)
~~~

출력 138000. 양수 금액 기준. 실제 금융 계산은 부동소수점 대신 Decimal 등 적합한 정밀도 사용을 고려한다.

### 자릿수 및 문자 메시지 요금

~~~python
print(len(input()))  # 양의 정수의 일반적인 십진 문자열 기준
~~~

1234 → 4. 숫자 크기가 아니라 글자 수를 세므로 str 유지. 선행 0을 숫자 자릿수에서 제외해야 하는 별도 조건이라면 정수 변환 후 다시 문자열로 바꾼다.

~~~python
s = input()
print(len(s)//10*100)
~~~

12글자 → 100원, 43글자 → 400원. 공백·특수문자를 포함하며 10글자 미만의 나머지는 과금하지 않는 규칙.

## 2. 컨테이너와 Lookup Table

### 경품 선택

~~~python
t = ('camera','TV','computer','smart phone')
a = int(input())
print(t[a-1])
~~~

입력 2 → TV. 1부터 시작하는 번호를 0부터 시작하는 인덱스로 변환한다. map 객체에서는 a-1을 할 수 없다.

### 숫자 맞추기 1, 2

~~~python
n = list(map(int, input().split()))
m = int(input())
print(m in n)
~~~

~~~python
n = list(map(int, input().split()))
m = int(input())
t = ('BAD','GOOD')
print(t[m in n])
~~~

1 5 90 -45 87 / -45 → True 또는 GOOD. False는 인덱스 0, True는 인덱스 1. `n[m]`은 존재 검색이 아닌 위치 조회다.

### 이름과 가격 연결 — [5-11] 유형

~~~python
f = ('apple','orange','banana','mango')
p = (100,80,120,90)
tag = dict(zip(f,p))
price = tag[input()]
print(tag)
print(price)
~~~

banana → 가격 120. 같은 유형을 자동차 이름/가격 조회로 확장할 수 있다.

~~~python
names = input().split()
prices = map(int, input().split())
d = dict(zip(names, prices))
print(d[input()])
~~~

### 일련번호 부여 — [5-13] 유형

~~~python
f = ('apple','orange','banana','mango')
tag = dict(enumerate(f,1))
tag1 = dict(zip(range(1,len(f)+1), f))
print(tag)
print(tag1)
~~~

두 결과 모두 {1:'apple',2:'orange',3:'banana',4:'mango'} (표시 공백은 Python 기본 형식). enumerate는 번호를 붙이고 zip은 대응되는 값을 묶는다.

### 학생 예금의 합

~~~python
d = {'kim':34000,'lee':12000,'park':1200,'lew':0,'song':3420}
print(sum(d.values()))
~~~

50620. d[0]은 key 0을 찾으며 range는 금액을 가져오는 기능이 아니다. 필요한 것은 value만이다.

## 3. 슬라이싱, 범위, 합

### 자리 뒤집기

~~~python
l = input().split(',')
print(*l[::-1], sep='-')
~~~

kim,lee,moon → moon-lee-kim. *가 없으면 리스트 객체 하나만 전달돼 sep가 원소 사이에 적용되지 않는다. join을 배우지 않은 조건에서도 해결 가능.

### 알맹이들의 합

~~~python
l = list(map(int, input().split()))
print(sum(l[2:-2]))
~~~

28 273 28 18 293 20 10 3 → 359. 앞뒤 각각 두 원소를 제외한다. 주어진 템플릿이 `[int(x) for x in input().split()]`이라면 해당 줄을 그대로 유지해도 된다(리스트 컴프리헨션).

### 두 수 사이의 숫자 합

~~~python
a, b = map(int, input().split())
print(sum(range(a+1,b)))
~~~

1 11 → 54. 양 끝 제외. 반복문 직접 작성이 필요 없다.

### 0부터 시작하는 n개의 3의 배수 합

~~~python
n = int(input())
print(sum(range(0,n*3,3)))
~~~

10 → 135. 0,3,...,27까지 정확히 10개.

### 중복 없는 합

~~~python
a = set(map(int, input().split()))
print(sum(a))
~~~

1 2 3 3 3 4 → 10. 순서 보장이 필요 없는 중복 제거에 set이 적합하다.

## 4. 최댓값, 위치, 정렬, 문자열 검색

### 최대값과 위치 — [5-17] 유형

~~~python
x = map(int, input().split())
z = list(x)
max_val = max(z)
max_pos = z.index(max_val)+1
print(max_val)
print(max_pos)
~~~

10 30 50 20 40 → 50과 3을 각각 한 줄에 출력. str(x)는 map 객체의 문자열 표현이지 숫자 리스트가 아니다. index에는 찾을 원소를 넘긴다. 최댓값이 중복이면 최초 위치.

### 최초 최솟값 이후의 최초 최댓값까지 거리

~~~python
a = list(map(int, input().split()))
min_pos = a.index(min(a))
max_pos = a.index(max(a), min_pos+1)
print(max_pos-min_pos)
~~~

3 1 2 4 1 5 4 2 5 5 → 4. 최초 최솟값 뒤에 전체 최댓값이 존재한다는 문제 조건을 사용한다. index의 두 번째 인자는 검색 시작 위치.

### 키 큰 사람부터 줄 세우기

~~~python
a = map(float, input().split())
b = sorted(a, reverse=True)
print(*b)
print(b[0], b[-1])
~~~

172.8 190 188.2 169.9 201 172.7 →

~~~text
201.0 190.0 188.2 172.8 172.7 169.9
201.0 169.9
~~~

sorted는 list 반환. 이미 정렬되었으므로 최댓값과 최솟값을 인덱스로 바로 조회한다. True 철자와 언패킹에 주의.

### 이름순 자리 배치 (보충 연습)

~~~python
names = input().split()
print(*sorted(names))
~~~

lee kim park → kim lee park. 단순 사전식 정렬 연습이며 실제 과제의 상세 입출력 조건은 별도 확인.

### 찾는 단어 수 세기

~~~python
s = input().split()
w = input()
print(s.count(w))
~~~

hello python hello / hello → 2. 공백으로 분리된 완전한 단어 기준. 문자열 자체의 count는 부분 문자열도 세므로 단어 정의에 맞게 사용한다.

### 단어 바꾸기 (replace 없이)

~~~python
s = input()
o, n = input().split()
a = s.index(o)
print(s[:a] + n + s[a+len(o):])
~~~

I don't dislike python. / dislike like → I don't like python. 교체 대상 문자열이 한 번 존재한다는 전제. 기존 문자열은 불변이므로 앞부분+새 단어+뒷부분을 연결한다. 일반 텍스트에서 단어 경계까지 검사하는 방식과는 다르다.

## 5. map과 합산

### 모든 실수를 반올림

~~~python
f = (3.14,-5.625,100.4,25.8)
print(*map(round,f))
~~~

3 -6 100 26. 함수 객체 round를 전달하며 round()를 먼저 호출하지 않는다.

### 대응 원소 거듭제곱

~~~python
v = (10,4,2,-10)
e = (2,3,4,2)
print(*map(pow,v,e))
~~~

100 64 16 100. pow는 두 iterable에서 원소를 하나씩 받는다.

### 성적집계

~~~python
t = ((34,70,92),(90,95,100),(55,66,77),(88,66,92),(0,90,88))
a = list(map(sum,t))
print(min(a)+5,max(a)+5)
~~~

183 290. 각 학생의 합은 [196,285,198,246,178]. 모두 5점 가산이므로 최솟값/최댓값에 나중에 더해도 동일하다. map 결과를 두 번 사용하므로 list로 저장한다.

## 6. 사용자 정의 함수 — 누적 덧셈기

~~~python
z = 0
def func(n):
    global z
    z += n
    return z

x = map(int, input().split())
y = map(func,x)
print(*y)
~~~

1 2 3 4 10 → 1 3 6 10 20. n은 각 호출에서 정수 하나다. 함수 안에서 z=0을 실행하면 매번 초기화되고, return 없이는 값이 반환되지 않는다.

## 7. Lambda 연습

### [7-8] 실수를 반올림한 뒤 제곱

~~~python
x = input().split()
print(*map(lambda v: round(float(v))**2, x))
~~~

12.3 3.4 -5.18 4 -20.1 → 144 9 25 16 400. map 한 번으로 형변환, 반올림, 제곱을 결합한다.

### [7-9] 제조코드의 다중 기준 선택

~~~python
x = input().split()
y = min(x, key=lambda w: (w[1:7], w[0], w[-1]))
print(y)
~~~

각 코드가 lot 1자, 제조일 6자, 오크통 1자라는 형식에 맞춰 제조일 → lot → 오크통 순으로 비교한다.

입력: a201811x b201810t s190909n t190908y a190910z a190908y  
출력: a190908y

오답 `map(lambda x: min(x), x)`는 각 문자열의 가장 작은 문자를 구해 '0' 등을 반환할 뿐, 전체 코드 중 하나를 고르지 않는다.

### [7-10] 창고 정리

~~~python
import ast
x = ast.literal_eval(input())
print(tuple(sorted(x, key=lambda w: (w[1], -w[2]))))
~~~

입력 형식은 튜플 리터럴. 강의 템플릿이 `x = eval(input())`이라면 실습의 템플릿 변경 제한을 따르되, 실제 프로그램에서는 임의 코드 실행 위험 때문에 eval을 피한다. literal_eval 역시 신뢰할 수 없는 대용량 입력에는 안전성을 보장하지 않는다.

입력:
~~~text
(('x720',2012,6),('x730',2012,8),('y6200',2013,1),('a210',2012,8))
~~~

출력:
~~~text
(('x730', 2012, 8), ('a210', 2012, 8), ('x720', 2012, 6), ('y6200', 2013, 1))
~~~

연도 오름차순, 월 내림차순, 같으면 입력 순서. -w[2]로 월만 방향을 바꾼다. w[0]을 추가하면 불필요하게 모델명 순으로 정렬된다. 출력은 튜플이어야 하므로 tuple() 사용.

## 8. 오답 노트 — 문제를 읽으면 떠올릴 규칙

| 요구/실수 | 선택할 도구 |
|---|---|
| 정수 하나 vs 여러 개 | int vs map(int, split()) |
| 저장된 금액을 합산 | sum(d.values()), range 불필요 |
| 이미 있는 데이터의 앞뒤 제거 | slicing |
| 새로 숫자 범위 제공 | range |
| 값을 위치로 착각 | a.index(x) 또는 x in a |
| 최초 위치 뒤에서 다시 검색 | index(x,start) |
| 원소가 없을 때 -1 기대 | index는 ValueError; in은 False |
| 리스트 표시 대신 한 줄 값 출력 | print(*a, sep=...) |
| 여러 번 사용할 map 결과 | 먼저 list |
| 원소 전부 변경 vs 하나 선택 | map vs min/max |
| 정렬 기준만 변경 | key=lambda |
| 전체 정렬 방향 vs 한 숫자 기준 | reverse=True vs 음수 비교 키 |
| 함수 호출 사이 값 유지 | global 등 상태 관리 |
| 함수 계산 결과를 다음 단계에 전달 | return |

## 9. 직접 다시 풀기

- [ ] 입력한 숫자들의 합과 평균을 반복문 없이 구하기
- [ ] 리스트의 최초 최댓값 위치 구하기
- [ ] 앞뒤 두 원소를 제외한 합 구하기
- [ ] 이름과 가격을 dict로 만들어 조회하기
- [ ] 0부터 n개의 3의 배수 합 구하기
- [ ] 중복 제거 후 정렬하고 출력하기
- [ ] 누적 함수의 반환값을 map으로 출력하기
- [ ] 다중 튜플에서 특정 항목 기준 min/max 구하기
- [ ] 숫자 기준 두 개를 서로 다른 방향으로 정렬하기

실습 결과는 위의 예시 입력과 비교하고, 제출 시스템의 전체 테스트 통과 여부는 직접 확인한다.
