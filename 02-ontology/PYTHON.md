# Python 기반 RDF 변환 학습

Excel/CSV의 행은 개체 후보, 열은 속성 후보이다. 열마다 의미와 자료형을 정의하고 안정적인 URI를 부여한다. Protégé는 클래스·속성·개체 모델을 설계하는 도구이며, RDFLib은 RDF 그래프 처리, Owlready2는 Python 기반 온톨로지 작업에 활용할 수 있다.

## 최소 예제 (설명용, 실행 검증 별도)

```python
from rdflib import Graph, Namespace, Literal, RDF

EX = Namespace("https://example.org/study/")
g = Graph()
g.bind("ex", EX)
g.add((EX.sensor01, RDF.type, EX.Sensor))
g.add((EX.sensor01, EX.serialNumber, Literal("S001")))
g.serialize(destination="ontology.ttl", format="turtle")
```

다음 단계: 입력 테이블 파싱 → URI 매핑 → 자료형 정규화 → SHACL 검증 → 저장 및 SPARQL 질의.

Excel은 초기 데이터 정리와 현업 참여에 편하고, 온톨로지 편집기는 복잡한 관계·공리 설계에 적합하다. 둘을 병행할 수 있다.

참고: [RDFLib](https://rdflib.readthedocs.io/) · [Protégé](https://protege.stanford.edu/) · [Owlready2](https://owlready2.readthedocs.io/)
