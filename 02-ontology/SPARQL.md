# SPARQL — 그래프에서 필요한 사실 찾기

SQL은 테이블 중심, SPARQL은 트리플 패턴 매칭 중심이다. SELECT, FILTER, GROUP BY, 집계 등의 개념은 비교하여 이해할 수 있다.

```sparql
PREFIX ex: <https://example.org/study/>
SELECT ?sensor
WHERE {
  ?sensor a ex:TemperatureSensor .
}
```

이 질의는 TemperatureSensor로 표현된 대상을 찾는다. 상위 클래스 Sensor로 조회할 때는 명시적 트리플, 서브클래스 경로 또는 추론 설정에 따라 결과가 달라진다.

```sparql
PREFIX ex: <https://example.org/study/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT DISTINCT ?sensor WHERE {
  ?sensor a/rdfs:subClassOf* ex:Sensor .
}
```

## 실행 환경
RDFLib은 Python에서 그래프를 다루고 SPARQL을 실행할 수 있다. Apache Jena Fuseki는 SPARQL endpoint를 제공하는 서버이다. GraphDB 등도 그래프 저장 및 질의 기능을 제공한다. 제품별 추론 지원과 설정은 별도 확인한다.

자연어 → LLM이 SPARQL 후보 생성 → 어휘와 허용 범위 검사 → 쿼리 실행 → 결과 및 근거 설명. LLM이 작성한 질의가 올바른지 검증해야 한다. 읽기 전용 접근과 제한을 우선한다.

[SPARQL 1.1 Query](https://www.w3.org/TR/sparql11-query/)
