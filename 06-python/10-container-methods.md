# 10과 — 컨테이너 주요 메서드 및 실습

출처: Py_Lab_for_VS_Code.py [10-1]~[10-15]와 학습 대화. 시험 범위 핵심.

## list [10-1]
```python
l = [1]
l.append(4)
l.insert(1,5)
l.append((3,'KIM'))
l.extend((6,'LEW'))
print(l) # [1,5,4,(3,'KIM'),6,'LEW']
```
append는 객체 하나, extend는 iterable 원소 각각. insert(i,x)는 위치 i 앞에 값 x.
append/extend/insert/remove/sort/reverse는 None 반환. pop은 삭제된 값.
index는 첫 일치 위치, count는 일치 개수. remove는 첫 일치 값 삭제.

## 전학생 자리 배치 [10-2]
```python
a = [1,4,7,10]
while True:
    m = int(input())
    if m == 0: break
    for i,x in enumerate(a):
        if m<x:
            a.insert(i,m)
            break
    else:
        a.append(m)
    print(a)
```
양수 키 가정에서 인접 비교 a[i]<=m<=a[i+1]도 가능 (range(len(a)-1), insert(i+1,m), for-else append).
내림차순 응용:
```python
a = [90,75,60,40]
while True:
    m = int(input())
    if m == -1: break
    for i,x in enumerate(a):
        if m>x:
            a.insert(i,m)
            break
    else:
        a.append(m)
    print(a)
```
값 a[i+1]을 인덱스로 사용하지 않기. 중첩 반복의 break 범위 확인.

## str / tuple / dict
문자열/튜플 불변: 인덱스로 직접 대입 불가. 문자열 split, join, strip, replace, find, count. find 실패는 -1, index 실패는 ValueError.
```python
n = int(input())
d = dict(input().split() for i in range(n))
print(d[input()])
```
각 행 키/값 두 개. dict는 삽입 순서를 유지하지만 위치 인덱싱이 아니라 키 조회.
keys(), values(), items(), get(key,default), update(), pop(key).
```python
d = dict(zip(['apple','pear'],[100,200]))
print(d['apple'])
```
## 2차원 입력 / 반 인원 비교
```python
n = int(input())
l = [input().split() for i in range(n)]
m = list(map(len,l))
print(m.index(min(m))+1)
```
최소 길이의 첫 반 번호를 요구할 때 사용. 동률 기준/출력 대상은 원문 확인.

## set [10-11~10-13]
| 연산 | 의미 |
|---|---|
| a & b | 교집합 |
| a \| b | 합집합 |
| a - b | 차집합 |
| a ^ b | 대칭차집합 |

add, update, discard(없어도 오류 없음), remove(없으면 KeyError).
```python
x = ('kim','lee','park','song','moon','lew')
y = ('min','park','kong','mo','lew')
print(len(set(x)&set(y))) # 2
K = int(input())
for x in range(K):
    N,M = map(int,input().split())
    r = list(map(int,input().split()))
    print(*sorted(set(range(1,N+1))-set(r)))
```
range 끝 미포함. set 순서는 보장되지 않으므로 정렬 필요 시 sorted.

## 문자별 횟수 [10-15]
```python
n = '2378C946C736B8B30B38B478749ZZ928623234234'
c1 = {}
for x in set(n):
    c1[x] = n.count(x)
c2 = dict(map(lambda x:(x,n.count(x)),set(n)))
c3 = {x:n.count(x) for x in set(n)}
```
출력 순서가 요구되면 sorted(set(n)) 등을 사용.
