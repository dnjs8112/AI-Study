# Python 시험 직전 20분 복습 (teststudy)

> 학습 기록 기반 복습용. 사용자에게 안내된 범위는 10과까지, 예외 처리와 클래스 제외. 실제 출제 예상은 아님. 시험 중 AI 작성 자료 열람 가능 여부는 강사 지침을 확인할 것.

## 1. 핵심 입출력 및 메서드 (5분)

| 동작 | 코드 |
|---|---|
| 정수 하나 | `n = int(input())` |
| 정수 두 개 | `a,b = map(int,input().split())` |
| 정수 리스트 | `l = list(map(int,input().split()))` |
| 쉼표 기준 분리 | `input().split(',')` |
| 한 줄 출력 | `print(*l)` |
| 줄마다 출력 | `print(*l,sep='\n')` |
| 문자열 연결 | `'-'.join(l)` (원소가 문자열이어야 함) |
| 역순 | `l[::-1]` |
| 최댓값 위치 | `l.index(max(l))` |
| 위치와 값 | `for i,x in enumerate(l):` |
| 중복 제거 | `set(l)` |
| 빠진 원소 | `set(a)-set(b)` |
| 개수 | `l.count(x)` |
| 존재 여부 | `x in l` |

| 메서드 | 동작 | 반환값 |
|---|---|---|
| append(x) | 맨 뒤 추가 | None |
| extend(l) | 여러 원소 추가 | None |
| insert(i,x) | i번 위치에 삽입 | None |
| remove(x) | 첫 번째 일치 값 삭제 | None |
| pop(i) | 해당 위치 삭제 | 삭제된 값 |
| index(x) | 첫 번째 일치 위치 | 인덱스 |
| sort() | 원본 정렬 | None |
| sorted(l) | 새 정렬 리스트 | 리스트 |

```python
a.insert(i,m)       # 올바름: 위치, 값
# a = a.insert(i,m) # 잘못됨: a가 None이 됨
```

**i는 위치, a[i]는 값. 내림차순이어도 인덱스를 음수로 바꾸지 않는다.**

## 2. 함수 및 빌트인 (5분)

- map: 각 원소 변환, filter: 조건을 만족하는 원소 선택
- lambda: 간단한 함수, sorted: 정렬
- all: 모두 참이면 True (빈 iterable도 True), any: 하나라도 참이면 True (빈 iterable은 False)

```python
list(map(lambda x:x**2, l))
list(filter(lambda x:x%2==0, l))
sorted(l, key=lambda x:x[1])
sorted(l, key=lambda x:x[1], reverse=True)
sorted(l, key=lambda x:(x[0], -x[1])) # 두 번째 원소가 숫자일 때
```

map/filter에는 함수를 직접 전달하고 sorted에는 key=로 정렬 기준을 전달한다.

```python
def func(x):
    return x**2
l = [1,2,3,4]
print(*map(func,l)) # 1 4 9 16
```

map이 원소별 반복을 담당하므로 func에서 다시 반복하지 않는다.

```python
[x**2 for x in l]
[x for x in l if x%2==0]
[x if x>0 else 0 for x in l]
{k:v for k,v in zip(a,b)}
{x for x in l if x>0}
(x for x in l) # generator, tuple 아님
```

컴프리헨션: 저장할 값 → for → 선택 조건. 조건에 따라 값 자체를 변경하는 if-else는 for 앞.
map/filter/generator는 한 번 순회하면 소진되므로 재사용 시 list()로 저장.

## 3. 문제별 핵심 코드 (7분)

### 3.1 정렬 리스트 삽입

```python
a = [90,75,60,40]
while True:
    m = int(input())
    if m == -1: break
    for i,x in enumerate(a):
        if m > x:
            a.insert(i,m)
            break
    else:
        a.append(m)
    print(a)
```

오름차순이면 초기 리스트도 오름차순으로 두고 m < x 사용. 종료값은 문제에 맞게 변경.
for-else는 break 없이 끝난 경우에만 실행.

### 3.2 지정 삭제자

```python
def remove(l,n):
    return [x for x in l if x != n]
```

삭제할 값 이외의 원소를 모아 새 리스트를 반환한다.

### 3.3 딕셔너리 생성 및 조회

```python
d = dict(zip(names,prices))
print(d[input()])
```

```python
n = int(input())
d = dict(input().split() for i in range(n))
print(d[input()])
```

입력 각 줄은 키와 값 두 개. d[key]는 값, keys()/values()/items()는 각각 키/값/(키,값).

### 3.4 이차원 리스트 및 최소 인원 반 번호

```python
n = int(input())
l = [list(map(int,input().split())) for i in range(n)]
print(*l,sep='\n')
m = list(map(len,l))
print(m.index(min(m))+1)
```

행 길이 계산은 문자열 원소에도 동일. index는 동률일 때 첫 위치. 실제 출력은 문제에서 요구하는 것만 출력.

### 3.5 빠진 번호 찾기

```python
n = int(input())
l = list(map(int,input().split()))
a = set(range(1,n+1))
b = set(l)
print(*sorted(a-b))
```

### 3.6 겹치는 문자열 패턴 세기 (패턴이 비어 있지 않다고 가정)

```python
n = input()
m = input()
cnt = 0
for i in range(len(n)):
    if n[i:i+len(m)] == m:
        cnt += 1
print(cnt)
```

aaabb에서 aa는 0,1번 위치에 존재: 2회. str.count는 겹치는 패턴을 세지 않음.
범위를 range(len(n)-len(m)+1)로 줄여도 됨.

### 3.7 소수 판별

```python
n = int(input())
if n < 2:
    print('no prime')
else:
    for i in range(2,n):
        if n%i == 0:
            print('no prime')
            break
    else:
        print('prime')
```

### 3.8 정삼각형 별 찍기

```python
n = int(input())
for i in range(1,n+1):
    print(' '*(n-i)+'*'*(2*i-1))
```

n=4이면 공백 3,2,1,0개 / 별 1,3,5,7개.

## 4. 최종 점검 (3분)

- [ ] input() 괄호와 문자열/정수 구분
- [ ] range(n)은 n 미포함, a[i+1] 비교 시 range(len(a)-1)
- [ ] insert(i,m): 위치와 값 구분
- [ ] 누적 변수는 반복문 밖에서 초기화
- [ ] break는 가장 가까운 반복문만 종료
- [ ] return은 함수 내부에서 사용
- [ ] for-else와 if-else 들여쓰기
- [ ] 함수에서 전역 변수에 재대입하려면 global
- [ ] dict 키와 list 인덱스 구분
- [ ] 출력 형식, 공백, 대소문자 확인

## 문제 표현 → 문법

| 요구 | 문법 |
|---|---|
| 각각 변환 | map |
| 조건 만족 원소만 | for + if / filter |
| 위치와 번호 | index, enumerate |
| 특정 기준 정렬 | sorted, key |
| 두 데이터 연결 | zip, dict |
| 중복 없이 | set |
| 특정 값까지 반복 | while, break |
| 누적 | cnt += 1 |
| 일정 길이 비교 | 슬라이싱 |

핵심: 값/인덱스, 반환값, 들여쓰기, 함수 입력/출력, 일반 for문부터 작성.
60분 10문제 기준 쉬운 문제 먼저, 출력 형식 확인. 확인용 print는 제출 전에 제거.
