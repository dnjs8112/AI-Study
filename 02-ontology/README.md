# RDF · Turtle · OWL · FOL

## 역할 구분

| 개념 | 의미 | 역할 |
|---|---|---|
| RDF | Resource Description Framework | 주어–술어–목적어 그래프로 사실 표현 |
| Turtle (TTL) | Terse RDF Triple Language | RDF 그래프의 텍스트 직렬화 |
| OWL | Web Ontology Language | 클래스와 속성 및 공리로 의미를 정의 |
| FOL | First-Order Logic | 변수, 술어, 양화사를 이용한 논리 표현 |
| SPARQL | SPARQL Protocol and RDF Query Language | RDF 그래프 질의 |
| SHACL | Shapes Constraint Language | 데이터가 정해진 조건을 충족하는지 검증 |

JSON → RDF는 자동으로 의미가 생기는 과정이 아니다. 식별자와 관계를 매핑해야 한다. RDF 그래프와 OWL 온톨로지는 동일한 Turtle 형식으로 표현될 수 있다. OWL DL은 기술 논리 기반이며 모든 FOL을 표현하는 것은 아니다.

## 일반 예제

```turtle
@prefix ex: <https://example.org/study/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
ex:Sensor a owl:Class .
ex:TemperatureSensor a owl:Class ;
  rdfs:subClassOf ex:Sensor .
ex:sensor01 a ex:TemperatureSensor .
```

사실: sensor01은 TemperatureSensor이다.
공리: 모든 TemperatureSensor는 Sensor이다.
추론: sensor01은 Sensor이다 (해당 공리를 이용하는 추론 환경에서).

FOL로 표현하는 예: ∀x (TemperatureSensor(x) → Sensor(x)).

## 메타데이터와 온톨로지
메타데이터는 자료의 속성을 기술한다. 온톨로지는 개념과 관계, 공리를 형식화한다. 둘은 배타적이지 않으며 메타데이터를 RDF로 표현하고 온톨로지의 어휘를 사용하기도 한다.

## 참고
- [RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/)
- [Turtle](https://www.w3.org/TR/turtle/)
- [OWL 2 Overview](https://www.w3.org/TR/owl2-overview/)
