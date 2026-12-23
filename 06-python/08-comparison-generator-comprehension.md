# 8과 — 비교 연산, Generator, Comprehension

출처: Py_Lab_for_VS_Code.py [8-1]~[8-15] 및 학습 질문. 아래 해설과 완성 코드는 복습용 재구성이다.

## 비교 및 논리
```python
a = 10
print(0 <= a < 10) # False
print(0 <= a <= 10) # True
n = int(input())
print(n%3 == 0 or n%7 == 0)
```
0, None, False, 빈 컨테이너는 거짓. 음수도 0이 아니므로 참.
and/or는 단락 평가. all은 모두 참, any는 하나라도 참.
all([])은 True, any([])은 False.

## Generator [8-4~8-10]
```python
t = (1,-3,7,-2,8)
a = (x for x in t)
print(*a)
print(*a) # 이미 소진
print(*(x*x for x in t if x>0))
x = (int(n) for n in input().split())
print(sum(x))
```
map과 생성식의 비교:
```python
t = (1,3,7,2,6,8)
l = list(map(lambda x:x*x,t))
l1 = [x*x for x in t]
```
a로 시작하는 단어만 골라 앞 글자를 바꾸는 복습 예:
```python
t = input().split()
print(*('*'+x[1:] for x in t if x.startswith('a')))
```
문자열은 불변이므로 x[0]='*' 불가. 전체 단어를 보존해야 하는 문제라면 조건식을 for 앞에 쓴다.
```python
s1,s2 = 'abc','1234'
print(*(x+y for x in s1 for y in s2))
m = ((11,2,33,4),(5,6),(90,10,11,12))
r = tuple(y for x in m for y in x)
print(min(r),max(r),sum(r))
```
중첩 생성식은 왼쪽 for가 바깥쪽 반복.

## Comprehension [8-11~8-15]
```python
l = [x for x in range(5)]
s = {x*x for x in [1,2,3,3,4]}
t = (('a',90),('b',80),('c',95))
d = {k:v for k,v in t}
```
귤 선별/두 배 문제는 조건에 맞는 원소를 선택한 뒤 변환하는 유형. 실습 파일에는 조건 상세가 없어 임의 정답 대신 일반 패턴:
```python
# 예시: 양수만 선별, 두 배
l = [2*x for x in map(int,input().split()) if x>0]
```
다차원 리스트의 참조 공유:
```python
x = [[]]*4
x[0].extend((1,2))
print(x) # 네 행 모두 [1,2]
y = [[] for i in range(4)]
y[0].extend((1,2))
print(y) # 첫 행만 변경
z = [[0]*3 for i in range(4)]
z[0][0] = 1
```
행마다 새 리스트를 만들려면 comprehension 사용.
