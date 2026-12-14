# TBox / ABox · OWL 추론 · SHACL 검증

| 요소 | 질문 |
|---|---|
| TBox | 어떤 클래스와 관계, 공리가 존재하는가? |
| ABox | 실제 개체에 대해 어떤 사실이 기록되었는가? |
| OWL reasoner | 주어진 공리와 사실에서 무엇이 논리적으로 따라오는가? |
| SHACL | 데이터가 정한 형식과 요구 조건을 만족하는가? |

OWL은 일반적으로 열린 세계 가정(Open World Assumption)을 사용한다. 사실이 기록되지 않았다는 이유만으로 거짓이라고 판단하지 않는다. SHACL은 검증 대상으로 주어진 그래프에서 필수 속성 누락 등을 검사할 수 있다. OWL의 cardinality 공리와 SHACL의 minCount는 목적과 의미가 다르다.

```turtle
@prefix ex: <https://example.org/study/> .
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
ex:SensorShape a sh:NodeShape ;
  sh:targetClass ex:Sensor ;
  sh:property [
    sh:path ex:serialNumber ;
    sh:minCount 1 ;
    sh:datatype xsd:string
  ] .
```

예제: Sensor 대상으로 일련번호 문자열이 최소 하나 존재하는지 검사한다. 추론된 클래스까지 검증 대상에 포함할지는 실행 환경의 추론 설정에 따라 달라질 수 있다.

[SHACL 표준](https://www.w3.org/TR/shacl/) · [OWL 2 Primer](https://www.w3.org/TR/owl2-primer/)
