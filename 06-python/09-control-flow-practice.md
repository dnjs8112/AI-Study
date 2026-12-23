# 9과 — if, for, while, 제어문 실습

출처: Py_Lab_for_VS_Code.py [9-1]~[9-25] 및 학습 대화. 세부 채점 조건이 없는 문제는 일반 패턴으로 정리.

## if / elif / else
if-elif-else는 먼저 참인 분기 하나만 실행. 독립 if는 각각 검사.
```python
def compare(n):
    return any(n%i == 0 for i in (2,3,5))
```
학점/주차요금 문제는 경계값, 할인·절사 순서를 문제에서 확인. 위 배수 함수는 하나라도 해당하는지 확인하는 일반 예시이며 원래 문제의 출력 규격은 별도 확인.

## for, unpack [9-9~9-12]
```python
t = ('kim','lee','park','kim','song','lee')
print(*(i for i,x in enumerate(t) if x=='kim'))
def my_sum(y):
    s = 0
    for x in y:
        s += x
    return s
print(my_sum(map(int,input().split())))
```
```python
for a,b,*c in ([1,2,3,4],('kim','lee','park'),(-1,-2)):
    print(a,b,c)
```
index는 첫 위치만 반환, enumerate로 모든 위치 찾기.
return이 반복문 내부이면 첫 반복에서 함수가 종료될 수 있음.

## 중첩 for / 별 / 전치 [9-14~9-17]
```python
for i in range(5):
    for j in range(5):
        print('*',end='')
    print()
n = 4
for i in range(1,n+1):
    print(' '*(n-i)+'*'*(2*i-1))
t = ((1,2,3,4),(5,6,7,8),(9,10,11,12))
for j in range(len(t[0])):
    for i in range(len(t)):
        print(t[i][j],end=' ')
    print()
# 또는 for row in zip(*t): print(*row)
```
외부 반복은 행(전치에서는 출력 열), 내부 반복은 각 원소.

## break, continue, for-else [9-18~9-25]
```python
for i in range(10):
    if i>7: break
    if not i%3: continue
    print(i)
```
break는 가장 가까운 반복만 탈출, continue는 다음 반복, for-else는 break 없이 종료 시 실행.
```python
def prime(n):
    if n<2: return False
    for i in range(2,n):
        if n%i == 0: return False
    return True
while True:
    m = int(input())
    if m == -1: break
    print(m)
```
알밤 선별/분류는 조건별 append, 실제 기준은 문제 확인.
## 지정 삭제자 (9과 자습)
```python
def remove(l,n):
    x = []
    for i in l:
        if i != n:
            x.append(i)
    return x
# 또는 return [i for i in l if i != n]
```
append 반환값 None. pop은 제거된 원소, index는 위치.
## 문자열 겹치는 패턴
```python
n = input()
m = input()
cnt = 0
for i in range(len(n)-len(m)+1):
    if n[i:i+len(m)] == m:
        cnt += 1
print(cnt)
```
비어 있지 않은 패턴 가정. aaabb/aa → 2. count는 겹침 제외.
