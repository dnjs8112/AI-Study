# Python 학습 노트

2026년 12월 집중 학습 과정에서 다룬 기초 문법, 객체·컨테이너, 내장 함수, 사용자 정의 함수, Lambda를 복습하기 위한 정리. 강의 자료와 실습 관련 학습 질문을 바탕으로 재구성했으며, 강의 원본이나 개인 대화는 포함하지 않는다. 시험 범위와 7과 이후 전체 진도는 별도로 확인할 필요가 있다.

## 학습 지도

| 문서 | 내용 |
|---|---|
| [01. 기초 문법과 객체](01-basics-objects.md) | 입력·출력, 형변환, 연산자, Namespace, 참조, 컨테이너, 복사 |
| [02. 내장 함수와 실전 문법](02-builtins-cheatsheet.md) | 반환 타입, Iterator, map/zip/enumerate, 인덱싱, 슬라이싱, 출력, 오류 방지 |
| [03. 함수와 Lambda](03-functions-lambda.md) | def, return, global, 인자 전달, 매개변수, key, 다중 정렬 |
| [04. 실습과 오답 복습](04-practice.md) | 실제 학습에서 다룬 유형, 풀이 코드, 결과, 오답 원인 |

## 핵심 접근법

**문제의 요구사항 → 현재 데이터 타입 → 함수 선택 → 반환 타입 → 출력 형식**

~~~mermaid
flowchart TD
 A["입력: str"] --> B{"데이터가 몇 개인가?"}
 B -->|하나| C["int / float 또는 str 유지"]
 B -->|여러 개| D["split → list[str]"]
 D --> E["map(int/float, ...)"]
 E --> F{"여러 번 사용할까?"}
 F -->|예| G["list / tuple / set으로 저장"]
 F -->|아니오| H["sum / sorted / dict 등으로 바로 처리"]
 G --> I["검색 / 정렬 / 비교 / 변환"]
 H --> J["출력 형식 확인"]
 I --> J
~~~

## 시험 직전 체크리스트

- [ ] 정수 하나: `int(input())` / 여러 정수: `map(int, input().split())`
- [ ] `map`, `zip`, `enumerate`의 반환값은 Iterator이며 소진될 수 있다.
- [ ] `sorted`는 리스트 반환, `list.sort`는 원본 수정 후 None 반환.
- [ ] dict는 위치가 아닌 key로 value 조회; 반복하면 key가 나온다.
- [ ] `index`는 위치, `count`는 횟수, `in`은 존재 여부.
- [ ] `range`와 슬라이싱의 stop은 제외.
- [ ] `print(*a, sep='-')`에서 별표는 함수 인자로 펼치는 문법.
- [ ] `return`은 결과 전달, `print`는 출력.
- [ ] 함수에서 이름 재대입과 공유 객체의 내부 수정은 서로 다르다.
- [ ] `global`은 전역 이름에 대입할 때 사용.
- [ ] `lambda`는 함수 객체; `map`에는 첫 인자로, `min/max/sorted`의 비교 기준에는 `key=`로 전달.
- [ ] `min/max`는 비교 키가 아니라 원래 원소를 반환.
- [ ] 숫자 정렬 기준마다 음수 부호를 이용하여 방향을 지정할 수 있다.

## 공식 참고 문서

- [Python 내장 함수](https://docs.python.org/ko/3/library/functions.html)
- [내장 자료형](https://docs.python.org/ko/3/library/stdtypes.html)
- [함수 정의와 특수 매개변수](https://docs.python.org/ko/3/tutorial/controlflow.html)
- [실행 모델과 이름 해석](https://docs.python.org/ko/3/reference/executionmodel.html)
- [데이터 모델](https://docs.python.org/ko/3/reference/datamodel.html)
- [얕은 복사와 깊은 복사](https://docs.python.org/ko/3/library/copy.html)
- [정렬 HOWTO](https://docs.python.org/ko/3/howto/sorting.html)

[상위 학습 지도](../README.md)
