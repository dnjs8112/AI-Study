# AI Study

생성형 AI, 지식그래프, 온톨로지와 의사결정 지원을 공부하며 정리하는 개인 기술 노트.

## 학습 지도

| 분야 | 문서 |
|---|---|
| 검색 증강 생성 | [RAG](01-rag/README.md) |
| 의미 모델링 | [RDF · Turtle · OWL · FOL](02-ontology/README.md) |
| 그래프 질의 | [SPARQL](02-ontology/SPARQL.md) |
| 데이터 검증과 추론 | [SHACL · TBox · ABox](02-ontology/VALIDATION.md) |
| Python 기초·실전 문법 | [Python 학습 노트](https://github.com/dnjs8112/Python) · [PyQt5 실습](https://github.com/dnjs8112/Python/tree/main/pyqt) |
| 소형 폐가전 수거 관리 | [ECO-EDGE 프로젝트](https://github.com/dnjs8112/ECO-EDGE) |
| Python 응용 실습 | [RDF 변환과 도구](02-ontology/PYTHON.md) |
| AI 의사결정 | [온톨로지 기반 생성 및 DSS](03-oag-dss/README.md) |
| 데이터베이스 | [RDB와 지식그래프](04-data/README.md) |
| 모델 학습 | [LoRA · QLoRA](05-llm/README.md) |
| 복습 순서 | [학습 기록](LEARNING_LOG.md) |

기존 학습 질문을 바탕으로 일반화한 개념 정리이다. 예제는 새로 작성한 설명용 예제이며, 회사 내부 자료나 실제 업무 데이터는 포함하지 않는다. 실습 완료 여부와 추가 학습 주제는 구분한다.

## 큰 그림

```mermaid
flowchart LR
 A["문서 / 구조 데이터"] --> B["RAG: 검색"]
 A --> C["RDF / OWL: 의미 모델"]
 C --> D["SHACL 검증 / 추론"]
 D --> E["SPARQL 질의"]
 B --> F["LLM 설명"]
 E --> F
 E --> G["명시적 판단 기준"]
 G --> F
```
