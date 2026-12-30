# ECO-EDGE | 초기 기획 및 구현계획서 v0.6

**주제: 공개 평균중량을 활용한 소형 폐가전 수거 현황 관리 및 센서 데이터 검증**

- 작성 및 수정일: 2026-12-30
- 개발 기간: 2026-12-30 ~ 12-31 (개인 PyQt 프로젝트)
- 제출: 2027-01-04 오전 9시
- 상태: 기획 단계 / 구현 및 실증 전

## 0. 프로젝트 한눈에 보기

> **수거 담당자가 품목별 수량과 예상 중량을 확인하고, 센서 측정값을 실제 회수 중량과 대조해 점검할 기록을 찾는 PyQt5 관리 프로그램이다.**

수거 전에는 등록한 품목과 수량으로 물량을 가늠한다. 회수 후에는 센서가 기록한 중량과 현장 실측값을 비교한다. 센서 장애 시에도 품목 기록이 있으면 추정치를 참고할 수 있지만 센서 오류 표시는 유지한다. 향후 카메라와 온디바이스 AI로 품목 입력을 자동화한다.

[바로 사용할 CSV와 원문 자료 보기](#eco-data)

### 0.1 실제 적용 대상

- [당진시 중소형 폐가전 수거함 사진 및 설치 사례 — 연합뉴스 (2024-03-07)](https://www.yna.co.kr/view/AKR20240307042800063)
- [천안시 중소형 폐가전 전용수거함 설치 사진 — 뉴스투유 (2022-10-28)](https://ntu.ff.or.kr/22/?bmode=view&idx=13287131)

위 링크에서 실제 수거함 사진을 확인할 수 있다. 외부 사진의 재배포 권한이 확인되지 않아 원본 이미지 복사 대신 기사 링크를 사용한다.

대상 사용자는 수거센터 및 수거함 운영 담당자이다. 전기밥솥, 선풍기, 청소기, 헤어드라이어 등 해당 기관이 허용하는 소형 폐가전 품목을 관리하며, 주민의 별도 앱 사용을 전제로 하지 않는다.

### 0.2 주제 선정 동기 — 개인 경험과 공개 사실의 구분

2023년 대학 연구 활동 중 소형 폐가전 인식·분류 및 데이터 라벨링, 수거 데이터 분석을 경험했다. 당시 센서 측정값과 실제 회수량이 일치하지 않거나 센서 오류가 발생하는 문제를 접했다. 이를 계기로 수거함을 단순히 스마트화하는 것보다, 수집된 데이터가 신뢰할 수 있는 상태인지 확인하고 오류가 발생했을 때 운영자가 어떻게 대응할지 설계하는 것이 중요하다고 생각했다.

이번 프로젝트는 그 경험을 출발점으로 독립적으로 설계·구현하는 교육용 프로토타입이다. 과거 연구 참여 경험은 개발 동기이며 공개 검증된 통계나 본 프로젝트의 성과가 아니다. 연구실 원본, 내부 수치·위치·식별자·지도·소스코드는 공개하지 않는다. 공개 가능한 기존 자료와 별도로 생성한 가상 테스트 데이터만 사용한다.

## 1. 공개 선행 사례 및 자료 조사 (2026-12-30)

| 자료 | 확인된 사실 | 설계에 반영할 부분 |
|---|---|---|
| [성남시 IoT 수거함 시범사업 — 머니투데이, 2023-08-04](https://www.mt.co.kr/society/2023/08/04/2023080414304013999) | 공동주택 약 70곳에 IoT 수거함 400개 설치 계획 발표 | 기존 수거함에 대한 관리 SW 개선이라는 적용 시나리오 |
| [현장 설명 — 아름방송, 2023-08](https://www.abn.co.kr/news/newsDetail.do?newseq=122722) | 센서로 적재 상태 파악을 지원하는 사업 취지 설명 | 이미 존재하는 적재량 감지 기술과 개선 범위를 구분 |
| [한국환경공단 수거함 거점 정보 API](https://www.data.go.kr/data/15156650/openapi.do) | 거점명, 주소 및 운영정보 조회 API 제공 | 추후 복수 거점 지도 연계 후보. 중량·고장 이력 API는 아님 |
| [Im, Chang & Park (2025), Waste Management](https://pubmed.ncbi.nlm.nih.gov/39874855/) | 국내 폐가전 방문수거 증빙 사진과 등록 기록의 불일치 검출 연구. 19,101장 이미지, YOLOv8 모델 mAP50 0.950 보고 | 향후 영상 검수 및 사람 확인 절차 설계 |
| [Brouwer et al. (2023), Waste Management & Research](https://doi.org/10.1177/0734242X231160691) | 일반 재활용품 수거의 초음파 측정과 운전자의 육안 기록을 비교하고 방문 횟수와 넘침 간 균형 분석 | 센서 외 수동 확인 및 수거 정책 비교 |
| [Smart Bins 현장 연구 (2021)](https://doi.org/10.1365/s40702-021-00778-0) | 현장 실험에서 통신 손실, 개별 측정 이상값 및 설치 위치에 따른 오차 확인 | 결측·이상값·장치 상태를 분리하고 확인 절차 마련 |
| [Sensoneo 초음파 적재량 센서](https://www.sensoneo.com/products/ultrasonic-bin-sensor/) | 적재 수준 감지와 수거 이벤트 알림을 제공하는 상용 제품 | 기본 적재량 감지 자체는 신규 발명이 아님 |

### 1.1 유사 특허

| 특허 | 관련 내용 |
|---|---|
| [US9927278B2 (2018)](https://patents.google.com/patent/US9927278B2/en) | 스마트 수거함 센서 장착 구조 및 열 영향 저감. [명세서](https://patents.justia.com/patent/9927278)에 결로 등 환경 문제 설명 |
| [KR102715130B1 (2024)](https://patents.google.com/patent/KR102715130B1/ko) | 소형 가전 재활용 서비스에서 카메라 영상 및 중량 정보 활용 |

선행기술은 유사 기능 존재를 확인하기 위한 조사이며 특허 신규성·진보성·침해 여부의 판단은 아니다. 기존 사업과 논문의 수치는 해당 사업 또는 실험에 한정된다. 본 프로젝트의 성능이나 비용 절감 수치가 아니다.

**공개 데이터 조사 결과:** 위 사업의 설치 계획 및 거점정보 API는 확인했으나, 과거 연구에서 다루었던 수거함별 센서 측정 중량·실제 회수 중량·장애 이력과 일치하는 공개 원본은 찾지 못했다. 동일 연구 또는 사업에 속했다는 주장도 하지 않는다. 거점과 평균중량은 공개자료를 참고하고, 투입·회수 기록과 센서값에는 SIMULATED를 표시한다.

## 2. 목표 및 차별화 방향

| 구분 | 내용 |
|---|---|
| WHY | 폐가전 자원순환 체계 및 회수 물류 효율 향상 |
| WHAT | 품목별 예상 중량 산출, 센서 데이터의 신뢰성 검증, 오류 상태 식별, 회수 물량 대조, 수거 업무 연속성 지원 |
| HOW | PyQt 관리 화면, 규칙 기반 검증, CSV 이력 관리, 추후 AI 영상 인식·센서 연동 |
| 기대 효과 | 잘못된 측정값에 의한 수거 판단 감소, 수기 검수 지원, 장치 점검 대상 조기 확인 |
| 차별화 방향 | 센서가 정상일 때의 자동화뿐 아니라 센서가 고장 났을 때도 정보의 신뢰도를 명시하고 대체 절차를 제공 |

비용 절감은 아직 검증하지 않았다. 기존 센서와 관리 데이터부터 활용하고, 추가 하드웨어는 실제 필요성과 설치·통신·유지 비용을 비교하여 도입한다. 센서 장애 대응이 모든 상용 시스템에 없는 기능이라는 주장은 하지 않는다.

## 3. 시스템 처리 구조

```mermaid
flowchart TD
 K["품목별 수량과 공개 평균중량"] --> L["예상 중량과 기준 연도"]
 L --> G
 A["수거함 측정 및 투입 기록"] --> B["측정값 / 마지막 갱신 시각 검증"]
 B --> C{"사용 가능한 데이터인가?"}
 C -->|정상| D["유효한 측정값 및 품목 집계"]
 C -->|오류 또는 결측| E["오류 표시 / 재확인 요청"]
 E --> F["정상인 보조 센서 또는 현장 확인"]
 D --> G["관리자 관제 화면"]
 F --> G
 G --> H["수거 또는 점검 대상 검토"]
 H --> I["실제 회수량 입력 및 대조"]
 I --> J["오차 / 정정 / 회수 이력 저장"]
```

- AS-IS 가정: 센서 측정값을 그대로 신뢰하면 장애·결측·오차가 발생했을 때 잘못된 판단이 가능하다.
- TO-BE 목표: 측정값 검증 → 오류 구분 → 대체 확인 → 회수량 대조 → 기록으로 이어지는 절차를 제공한다.
- V1은 PC 파일 및 수동 입력으로 위 절차의 핵심을 시연한다.

### 3.1 기술별 역할 (최종 확장 구상)

| 기술 | 역할 |
|---|---|
| 카메라·YOLO 계열 객체 탐지 | 투입 품목·수량 인식, 저신뢰 결과는 수동 검수 |
| 이벤트 ID 및 중복 방지 | 연속 프레임에 동일 물품이 나타나도 한 번만 집계 |
| 로드셀 | 영점 보정 후 무게 및 무게 변화량 측정 |
| 거리 센서 | 빈 수거함 기준과 현재 거리 비교로 적재 높이 추정 |
| Raspberry Pi 등 | 기기 내 추론, 센서 처리 및 데이터 전달 |
| PyQt | 기록 검증, 상태 표시, 실측값 비교, 수거·점검 판단 지원 |
| CSV | 입력 원본과 검증 결과, 수동 확인 결과, 회수 이력 보존 |

거리 센서의 적재 높이 지표는 실제 부피 적재율과 다르며 폐가전 모양·배치에 따라 보정이 필요하다. 센서 무게를 수량이나 부피로 임의 환산하지 않는다.

### 3.2 장애 및 환경 변화 대응

| 상황 | 하드웨어 예방 (향후) | 소프트웨어 대응 |
|---|---|---|
| 비·눈·결로·동결 | 방수 하우징, 차양, 방습·온도 범위 검토 | 오류 및 오래된 값 표시, 재측정 요청 |
| 전원·배터리 문제 | 잔량 점검, 안정적 전원, 교체 계획 | 마지막 수신 시각 표시, 연결 장애 알림 |
| 센서 과부하·값 이상 | 정격 선정, 보정, 과부하 보호 | 범위 검사, 비정상 값 검수 |
| 카메라 오염·가려짐 | 보호 구조 및 투입구 촬영 설계 | 저신뢰·미인식 표시, 수동 확인 |
| 통신 중단 | 로컬 저장 및 재전송 | 현재값과 마지막 정상값 구분, 중복 저장 방지 |
| 일부 또는 전체 센서 장애 | 현장 점검 | 정상 센서만 사용. 전체 장애 시 자동 판단 중지, 기존 일정·수동 확인으로 전환 |

비·눈이 센서 오류의 실제 원인이라는 인과관계는 확인되지 않았다. 장애 원인은 센서 종류, 설치 환경, 전원, 통신 및 점검 결과로 확인해야 한다. 방수 등급만으로 결로·동결이 방지된다고 가정하지 않는다.

## 4. 이번 PyQt 구현 범위 (V1)

**단일 창에서 가상의 수거 기록을 불러와 센서 상태와 실제 회수 중량 차이를 확인하는 프로그램을 먼저 완성한다.** AI, 카메라, 하드웨어, 실시간 통신, 모델 학습은 이번 필수 범위가 아니다.

| ID | 우선순위 | 요구사항 / 완료 기준 |
|---|---|---|
| FR-01 | 필수 | 예제 CSV 불러오기 및 표 표시 |
| FR-02 | 필수 | 센서 상태 및 수치 유효성 검사, 결측과 0 구분 |
| FR-03 | 필수 | 센서값과 실제 회수 중량 비교, 오차 계산 |
| FR-04 | 필수 | 정상·검수 필요·센서 오류 상태 구분 및 집계 |
| FR-05 | 필수 | 분석 결과 CSV 내보내기 |
| FR-06 | 우선 | 수동 기록 추가 및 검수 결과 수정 |
| FR-07 | 우선 | 이미지 선택·표시 및 수동 품목·수량 등록 |
| FR-08 | 선택 | 가상 적재 높이 기준 수거 필요 여부 및 장애 시 판단 보류 표시 |
| FR-09 | 선택 | 검색·필터·그래프·오류 이력 분석 |
| FR-10 | 우선 | 품목별 수량과 공개 평균중량을 연결해 예상 중량과 기준 연도 표시. 미등록 품목은 확인 요청 |

우선 FR-01~05를 완성하고 FR-10을 시연한다. 사진 등록과 그래프는 그다음 순서로 둔다.

### 4.1 UI/UX 설계 및 사용자 업무 흐름

**확정 제안:** 하나의 MainWindow에서 상단 파일 처리 버튼과 상태별 필터, 왼쪽 수거 기록 목록, 오른쪽 선택 기록 상세, 하단 안내를 제공한다. 색상·로고·장식보다 기능과 사용성을 먼저 구현한다. 이전 시안의 사진은 선택 기록 상세 영역 안에 배치하며 사진이 없어도 업무를 수행할 수 있다. 사용자 테스트 전 설계안이다.

```mermaid
flowchart LR
 A["자료 폴더 선택"] --> B["두 CSV 읽기 및 기준표 연결"]
 B --> C["검증 / 예상 중량 / 오차 계산"]
 C --> D["상태별 목록 및 요약"]
 D --> E["기록 한 번 클릭"]
 E --> F["중량 3종 / 품목 / 조치 안내"]
 F --> G["실측 입력 및 재계산 (우선 확장)"]
 F --> H["결과 CSV 저장"]
 G --> H
```

| 사용자 행동 | 시스템 처리 / 화면 반응 |
|---|---|
| 자료 불러오기 | 두 파일을 한 번에 읽고 기준표로 계산, 성공한 경우 전체 화면 갱신 |
| 전체/정상/검수 필요/센서 오류/검수 대기 클릭 | 선택한 상태의 기록만 표시. 요약 건수는 전체 자료 기준 유지 |
| 왼쪽 기록 한 번 클릭 | record_id로 해당 상세 데이터 조회. 품목 정보가 없는 건은 추정 불가 |
| 실측값 입력 및 적용 (우선 확장) | 선택 기록의 실측값을 메모리에서 수정, 오차·상태·목록·요약 재계산 |
| 결과 CSV 저장 | 전체 분석 기록을 별도 파일로 내보냄. 필터 선택과 무관 |
| 새로고침 (선택) | 같은 폴더 다시 읽기. 수정 미저장 시 확인 후 실행 |

초기 화면은 '자료를 불러와 주세요'로 표시하고 저장 및 수정 버튼을 비활성화한다. 로딩 취소는 오류가 아니며 기존 화면을 유지한다. 목록이 비면 이전 상세 정보를 지우고 '해당 기록 없음'을 표시한다. 파일 오류는 한 번의 경고창으로 안내하며 기존 정상 자료를 덮어쓰지 않는다. 결과 저장은 상단 하나의 버튼으로 통일하고 상세 영역의 '실측값 적용'과 구분한다. 점검 기록 버튼은 실제 저장 기능 구현 시에만 활성화한다.

### 4.2 Qt Designer Object Inspector 구조

Widget Box의 영문 카테고리를 기준으로 다음 객체를 생성한다. 괄호 안은 ObjectName, 대괄호는 Layout이다. MainWindow는 New Form의 Main Window 템플릿에서 생성하고 centralwidget에 최상위 Vertical Layout을 적용한다. 초기 창 크기 1280×800은 권장값이며 고정 크기가 아니다.

```text
MainWindow (MainWindow)
└─ centralwidget [verticalLayoutMain : QVBoxLayout]
   ├─ QWidget (widHeader) [horizontalLayoutHeader]
   │  ├─ QLabel (lblTitle)
   │  ├─ Horizontal Spacer
   │  └─ QLabel (lblMode)
   ├─ QWidget (widToolbar) [horizontalLayoutToolbar]
   │  ├─ QPushButton (btnOpen)
   │  ├─ QPushButton (btnExport)
   │  ├─ QPushButton (btnReload) [선택]
   │  └─ Horizontal Spacer
   ├─ QWidget (widSummary) [gridLayoutSummary : QGridLayout]
   │  ├─ QPushButton (btnAll)
   │  ├─ QPushButton (btnNormal)
   │  ├─ QPushButton (btnReview)
   │  ├─ QPushButton (btnError)
   │  └─ QPushButton (btnPending)
   ├─ QWidget (widBody) [horizontalLayoutBody : QHBoxLayout]
   │  ├─ QGroupBox (grpRecords) [verticalLayoutRecords]
   │  │  ├─ QLineEdit (txtSearch) [선택]
   │  │  └─ QTableWidget (tblRecords)
   │  └─ QGroupBox (grpDetail) [verticalLayoutDetail]
   │     ├─ QLabel (lblRecordID)
   │     ├─ QLabel (lblBinID)
   │     ├─ QGroupBox (grpWeights) [gridLayoutWeights]
   │     │  ├─ QLabel (lblEstimatedTitle), QLabel (lblEstimated)
   │     │  ├─ QLabel (lblSensorTitle), QLabel (lblSensor)
   │     │  ├─ QLabel (lblActualTitle), QLabel (lblActual)
   │     │  └─ QLabel (lblReference)
   │     ├─ QWidget (widItemArea) [horizontalLayoutItems]
   │     │  ├─ QGroupBox (grpImage) [verticalLayoutImage] [선택]
   │     │  │  ├─ QLabel (lblImage)
   │     │  │  └─ QPushButton (btnLoadImage)
   │     │  └─ QGroupBox (grpItems) [verticalLayoutItems]
   │     │     ├─ QTableWidget (tblItems)
   │     │     └─ QLabel (lblItemTotal)
   │     ├─ QGroupBox (grpResult) [verticalLayoutResult]
   │     │  ├─ QLabel (lblStatus)
   │     │  ├─ QLabel (lblErrorRate)
   │     │  └─ QLabel (lblGuide)
   │     └─ QWidget (widActions) [horizontalLayoutActions] [우선 확장]
   │        ├─ QLabel (lblActualInputTitle)
   │        ├─ QLineEdit (txtActualInput)
   │        └─ QPushButton (btnApplyActual)
   └─ QLabel (lblMessage)
```

왼쪽과 오른쪽 가로 stretch는 2:3 또는 1:2로 시작한다. 모든 GroupBox 내부에도 Layout을 지정한다. QSplitter는 좌우 폭을 사용자가 조절하도록 하고 싶을 때만 추가한다. 상단 요약은 각 버튼에 '정상\n2건'과 같이 이름과 건수를 함께 표시하면 별도 카드 QLabel 없이 구현할 수 있다.

| Designer Widget Box 카테고리 | 찾아야 할 위젯 | 적용 |
|---|---|---|
| Layouts | Vertical Layout, Horizontal Layout, Grid Layout | 전체 세로 구성, 본문 좌우 배치, 요약 및 중량 정렬 |
| Spacers | Horizontal Spacer, Vertical Spacer | 여백 유지 |
| Containers | Widget, Group Box | 관련 정보 그룹화 |
| Buttons | Push Button | 파일 열기/저장, 상태 필터, 적용 |
| Item Widgets (Item-Based) | Table Widget | 기록 목록, 품목 표 |
| Input Widgets | Line Edit, Combo Box, Spin Box | 실측 입력 및 검색, 추후 수동 품목/수량 등록 |
| Display Widgets | Label | 제목, 중량, 상태, 안내, 이미지 |

### 4.3 주요 ObjectName 및 Property Editor 설정

| ObjectName | text / title / 열 | 핵심 속성 |
|---|---|---|
| lblTitle | ECO-EDGE | 폐가전 수거 관리 시스템 | font.bold=true |
| lblMode | 가상 데이터 모드 | 실데이터와 구분 |
| btnOpen | 자료 불러오기 | minimumHeight=48 |
| btnExport | 결과 CSV 저장 | minimumHeight=48, enabled=false 초기 |
| btnAll/btnNormal/btnReview/btnError/btnPending | 전체/정상/검수 필요/센서 오류/검수 대기 | minimumHeight=64, checkable=true 권장; 코드에서 선택 상태 하나만 유지 |
| grpRecords | ① 수거 기록 목록 | 좌측 영역 |
| txtSearch | 수거함 번호 또는 기록 번호 검색 | placeholderText (선택) |
| tblRecords | 기록 번호, 수거함, 상태 | columnCount=3, rowCount=0, selectionBehavior=SelectRows, selectionMode=SingleSelection, editTriggers=NoEditTriggers |
| grpDetail | ② 선택 기록 상세 | 우측 영역 |
| lblRecordID/lblBinID | 기록 번호 / 수거함 번호 | 초기 '--' |
| lblEstimated/lblSensor/lblActual | 예상 / 센서 / 실제 회수 중량 | 초기 '미확인', kg 단위 표기 |
| lblReference | 평균중량 기준: 2022년 | 출처와 추정 여부 표기, wordWrap=true |
| tblItems | 품목, 수량(대), 대당 kg, 예상 kg | columnCount=4, rowCount=0, NoEditTriggers |
| lblItemTotal | 품목 수량 및 예상 합계 | 부분 합계와 전체 추정 구분 |
| grpImage/lblImage | 수거 물품 사진 / 사진 없음 | alignment=AlignCenter, wordWrap=true; 선택 |
| lblStatus/lblErrorRate/lblGuide | 상태 / 센서 오차율 / 다음 행동 | wordWrap=true, 상태 문구 항상 표시 |
| txtActualInput | 실측 중량 입력 (kg) | placeholderText='미입력', 명시적 적용 버튼, 선택 전 disabled |
| btnApplyActual | 실측값 적용 | minimumHeight=48, 선택 전 disabled |
| lblMessage | 자료를 불러와 주세요 | wordWrap=true |

테이블 헤더는 코드 또는 Designer의 Edit Items로 지정한다. 헤더 크기 조절과 행 높이(예: 40~44px)는 코드에서 QHeaderView / verticalHeader로 설정한다. 모든 주요 버튼과 라벨에 읽기 쉬운 글자 크기(14~16pt부터 검토), 충분한 대비와 여백, Tab 순서 설정을 적용한다. 글자 확대는 시간이 남으면 추가한다. 사용성 기준은 실제 모니터 배율에서 확인하며 고령 사용자 대상 검증은 추후 진행한다.

### 4.4 사용 기술과 시그널·슬롯

| 기술 | 사용 목적 | 우선순위 |
|---|---|---|
| Qt Designer, pyuic, QMainWindow, setupUi(self) | gui.ui → gui.py, main.py 연결 | 필수 |
| QPushButton.clicked.connect | 열기/필터/저장/실측 적용 연결 | 필수 |
| QFileDialog.getExistingDirectory / getSaveFileName | 폴더 한 번 선택 및 결과 저장 경로 지정 | 필수 |
| csv.DictReader / DictWriter | 열 이름 기준 CSV 읽기/쓰기 | 필수 |
| pathlib.Path | 실행 폴더가 달라도 기준표 및 선택 폴더 경로 연결 | 필수 |
| list/dict, for, if, sum, float/int, try/except, math.isfinite | ID 및 품목 매칭, 입력 검사, 계산 | 필수 |
| QTableWidgetItem, setRowCount(), setItem() | 테이블 채우기 | 필수 |
| itemSelectionChanged(), currentRow(), item().text() | 한 번 클릭으로 record_id 읽고 상세 갱신 | 필수 |
| QLabel.setText(), QPushButton.setText(), setEnabled() | 상태 및 숫자 갱신 | 필수 |
| QMessageBox.warning/information/question | 파일 오류·저장 성공·덮어쓰기/재로딩 확인 | 필수 |
| QLabel.setStyleSheet(), QTableWidgetItem.setForeground(QBrush(QColor(...))) | 상태 글자색 표시; 색만으로 구분하지 않음 | 우선 |
| QLineEdit + QDoubleValidator 또는 입력 시 숫자 검사 | 실측 입력 및 명시적 적용, 빈 값과 0 구분 | 우선 |
| QPixmap + scaled(KeepAspectRatio) | 사진 표시 | 선택 |
| QThread, pyqtSignal, QTimer, OpenCV | 실시간 영상·센서 처리 | 향후 |

**스레드 사용 결정:** V1은 작은 로컬 CSV를 읽고 사칙연산을 하므로 메인 스레드에서 처리한다. 불필요한 QThread·사용자 정의 시그널·eventFilter는 사용하지 않는다. V2/V3에서 카메라/장시간 추론/센서 통신으로 GUI가 멈추는 경우 worker thread에 작업을 맡기고 결과만 signal로 메인 스레드에 전달한다. worker에서 GUI 위젯을 직접 변경하지 않는다. QTimer는 주기적 갱신용이지 장시간 작업을 자동으로 비동기화하는 기능이 아니다.

QMessageBox.warning은 대화상자를 띄우는 기능이고 빨간 오류 글자는 QLabel/QTableWidgetItem의 색상 속성으로 구현한다. 오류 기록을 선택할 때마다 모달 경고창을 띄우지 않고 상태·사유·조치 안내를 지속 표시한다. 파일 읽기 실패나 잘못된 입력 등 즉시 조치가 필요한 경우에만 경고창을 사용한다.

참고: [Qt Designer Layouts](https://doc.qt.io/qt-6/designer-layouts.html), [Qt Table Widget](https://doc.qt.io/qt-6/qtablewidget.html), [QFileDialog](https://doc.qt.io/qt-6/qfiledialog.html), [QMessageBox](https://doc.qt.io/qt-6/qmessagebox.html), [Qt Threading Basics](https://doc.qt.io/qt-6/thread-basics.html), [Python csv](https://docs.python.org/3/library/csv.html). Qt 공식 문서는 Qt6 기준 설명을 참고하며 구현 API 및 import는 PyQt5를 사용한다.

### 4.5 Designer 작업 순서

1. Main Window 생성 → gui.ui 저장 → 기본 실행 확인.
2. centralwidget에 들어갈 헤더·버튼·요약·본문·하단 그룹을 먼저 배치.
3. 본문 왼쪽과 오른쪽 GroupBox 생성, 각 내부 위젯 배치 후 각각 Layout 적용.
4. 헤더/버튼/요약 Layout → 본문 Horizontal Layout → centralwidget Vertical Layout 순서로 적용.
5. Property Editor에서 위 ObjectName, text/title, minimumSize 등을 지정하고 Tab Order 확인.
6. Ctrl+R로 Preview하여 창 크기를 바꿔 보고 글자·표가 잘리는지 확인.
7. `python -m PyQt5.uic.pyuic -x gui.ui -o gui.py`로 변환. 생성된 gui.py를 수정하지 않고 main.py에서 연결.
8. 자료 불러오기 → 테이블 표시 → 선택 상세 → 예상 중량 → 오류 표시 → 저장 순서로 기능 하나씩 확인.


## 5. 데이터 설계 및 상태 판단

다음 값은 실제 연구 데이터를 수정하거나 복제한 것이 아닌, 기능 테스트를 위해 독립적으로 만든 가상 데이터다.

```csv
record_id,bin_id,sensor_weight_kg,actual_weight_kg,sensor_state,source
SIM-001,DEMO-A,10,10,ok,SIMULATED
SIM-002,DEMO-A,12,15,ok,SIMULATED
SIM-003,DEMO-B,,8,failure,SIMULATED
SIM-004,DEMO-C,9,,ok,SIMULATED
SIM-005,DEMO-C,0,0,ok,SIMULATED
```

- 센서값과 실제값의 부호 있는 차이 = 센서값 - 실제값 (kg)
- 절대 오차율 = abs(센서값 - 실제값) / 실제값 × 100 (%)
- 실제값이 0이면 오차율 N/A. 절대 오차(kg)는 계산 가능하다.
- 값이 결측·비수치·음수이거나 센서 오류로 표시된 경우 정상 0으로 치환하지 않는다. 오차 계산을 보류하고 사유를 표시한다.
- 센서값은 유효하나 실측값이 없으면 검수 대기 상태로 표시한다.
- 시연용 오차 기준 예: 10% 이상은 검수 필요. 운영 기준이 아닌 임의 설정이며 실제 센서 오차 특성에 맞춰 조정한다.
- 정상값의 수거 판단과 센서의 정상 여부는 별개의 판단이다. 고장난 값만으로 수거 불필요라고 결론 내리지 않는다.

| 가상 사례 | 예상 결과 |
|---|---|
| SIM-001: 10kg / 10kg | 정상, 0% |
| SIM-002: 12kg / 15kg | 검수 필요, 20% |
| SIM-003: 센서 고장 / 실측 8kg | 센서 오류, 오차 N/A |
| SIM-004: 실측 미입력 | 검수 대기 |
| SIM-005: 둘 다 0kg | 절대 오차 0kg, 비율 N/A, 무게 일치 |

입력 원본을 덮어쓰지 않고 검증 결과(차이, 오차율, 검수 상태, 사유)를 별도 CSV에 저장한다. 기록의 수정 및 센서 복구 후 상태 변경은 추후 이력화한다. 학습용 객체 라벨 데이터와 수거 관리 CSV는 별개다.

### 5.1 예상 중량과 센서 오류를 함께 보여주는 시연

두 시연 파일의 `record_id`로 동일 회수 건을 찾고, 품목명으로 기준표의 2022년 값을 조회한다. 예상 중량(kg)은 각 품목의 수량에 대당 평균중량을 곱한 뒤 합산한다.

| SIM-003의 가상 투입 내역 | 수량 | 평균 kg/대 | 예상 kg |
|---|---:|---:|---:|
| 헤어드라이어 | 2 | 0.57 | 1.14 |
| 전기주전자 | 3 | 0.99 | 2.97 |
| 토스터기 | 1 | 1.32 | 1.32 |
| 가정용 커피메이커 | 1 | 2.40 | 2.40 |
| 합계 | 7 | | 7.83 |

**화면 예상 결과** — 예상 7.83 kg · 센서 오류 · 회수 실측 8.00 kg(가상) · 센서 오차율 N/A. 추정치와 실측값의 차이 0.17 kg을 센서 오차로 기록하지 않는다.

- 품목 내역이 없는 건은 추정 불가로 표시한다. 일부 기준값이 없으면 누락 품목과 확인된 소계만 보여준다.
- 결과 CSV에 `estimated_weight_kg`, `reference_year`, `estimate_status`를 별도 저장한다. 적재율은 중량으로 환산하지 않으며 높이 정보가 없으면 미확인으로 둔다.

### 5.2 파일 한 번 불러오기 및 데이터 연결

기준표는 프로그램 내 `data/reference_weights.csv`를 기본 제공하며 `Path(__file__).resolve().parent` 기준으로 읽는다. 사용자에게 별도 선택을 요구하지 않는다. 앱 실행 중 외부 API나 인터넷 연결이 필요 없다.

자료 불러오기 버튼은 `QFileDialog.getExistingDirectory()`로 폴더를 한 번 선택하게 한다. 그 폴더의 `demo_records.csv` 및 `demo_items.csv`를 함께 읽는다. 두 파일의 지정된 이름은 V1 시연 규칙이다. 파일·필수 헤더 누락, 중복 record_id, 기준표 중복 품목, 연결되지 않는 품목 기록은 오류로 안내하고 기존 정상 화면을 유지한다. 개별 행의 센서값 결측·비수치·음수는 기록을 삭제하거나 0으로 바꾸지 않고 검증 상태와 사유를 보여준다. 파일 선택 취소는 아무 처리도 하지 않는다.

```text
reference_weights.csv → weights[category] = 기준값 및 연도
demo_items.csv        → items_by_id[record_id] = 해당 품목 행 목록
demo_records.csv      → records_by_id[record_id] = 해당 센서/실측 기록
                         ↓ record_id로 품목 조회
                         ↓ category로 평균중량 조회
                         → 예상 중량, 오차, 상태, 안내 계산
                         → 테이블 및 상세 화면 출력
```

품목명은 기준표와 정확히 대응하도록 한다(예: '커피메이커(가정용)'). 확인되지 않은 품목을 임의로 유사 품목에 매칭하지 않는다. 일부 기준이 없으면 추정 전체값을 확정하지 않고 확인된 소계와 누락 품목을 구분한다. 품목 기록 자체가 없는 경우 예상 중량은 '추정 불가'이며 0kg이 아니다. 필터 및 정렬 뒤에도 행 번호가 아닌 표시된 record_id로 상세 정보를 조회한다.

### 5.3 센서 상태·검수 상태·수거 단계 구분

기존 CSV는 회수 기록 단위이며 실시간 현재 적재량이나 수거 완료 여부를 증명하는 시간 정보는 없다. 따라서 V1 목록은 '수거 기록'으로 표시하며 '현재 적재 중'이라고 단정하지 않는다. 이후 collection_phase(수거 전/회수 완료), sensor_updated_at, collected_at, review_note, review_updated_at 등을 별도 추가할 수 있다. 기존 파일에 없는 시간이나 진행 단계를 임의로 생성하지 않는다.

| 조건 | 주 표시 | 다음 조치 |
|---|---|---|
| 센서 상태 failure 또는 측정값 무효 | 센서 오류 | 장치 확인; 추정값이 있어도 오류 유지 |
| 센서 정상, 실측 없음 | 검수 대기 | 실제 회수 중량 입력 |
| 센서 정상, 실측값 무효 | 검수 필요 | 실측 기록 확인 |
| 두 값 유효, 실측 > 0, 오차율 >= 10% | 검수 필요 | 측정/회수 기록 대조 |
| 실측 0, 센서 0 | 정상(중량 일치) | 오차율 계산 불가 표시 |
| 실측 0, 센서 > 0 | 검수 필요 | 절대 차이 표시, 비율 계산 불가 |
| 두 값 유효, 실측 > 0, 오차율 < 10% | 정상(설정 기준 이내) | 별도 조치 없음 |

V1 요약은 위 순서에 따른 단일 주 상태로 집계한다. 센서 장애를 우선 표시하되 실측값 미입력 등 다른 사유도 상세 안내에 보존한다. '정상'은 해당 기록의 검증 기준 이내라는 뜻이지 장치의 영구 정상 작동 또는 수거 불필요를 뜻하지 않는다. 추정값과 실측값 차이는 센서 오차율과 별개이다. 저장 결과에는 센서 원본 상태, 검수 상태, 사유, 예상중량 상태 및 데이터 출처를 유지한다.

## 6. 구현 전략 및 파일 구조

기존 PyQt5 수업 예제의 Qt Designer → pyuic → Ui_MainWindow → setupUi(self) 구조를 사용한다. main.py에서 시그널·슬롯과 Python 리스트·반복문·조건문·csv 표준 라이브러리를 활용한다.

```text
ECO-EDGE/
  PROJECT_PLAN.md
  main.py
  gui.ui
  gui.py
  data/demo_records.csv       # 가상 센서·회수 기록
  data/demo_items.csv         # 가상 투입 내역
  data/reference_weights.csv  # 공개 평균중량 5종
  output/                 # 검증 결과
  images/                 # 사용권이 확인된 이미지 (선택)
  README.md
```

| 함수 후보 | 기능 |
|---|---|
| loadCsv() | 폴더 선택, 두 입력 CSV와 내장 기준표 확인 및 읽기 |
| buildIndexes() | record_id 및 category 기반 딕셔너리 생성 |
| applyFilter() | 선택한 상태와 검색 조건에 맞는 기록 표시 |
| showDetail() | 선택 행의 record_id로 상세 정보 갱신 |
| applyActual() | 실측값 검증 후 메모리 수정 및 전체 재계산 (우선) |
| validateRecord() | 결측, 숫자 범위, 센서 상태 검사 |
| estimateWeight() | 품목별 수량과 기준표로 예상 중량 계산 |
| calculateError() | 중량 차이 및 오차율 계산 |
| refreshTable() | 표와 상태별 건수 갱신 |
| exportCsv() | 결과 CSV 저장 |
| loadImage() / registerRecord() | 사진·품목 수동 등록 (후순위) |

## 7. 개발 일정

### 12월 30일 — 최소 동작

- [ ] Qt Designer 기본 화면 및 실행
- [ ] 내장 기준표 및 입력 폴더의 CSV 2종 한 번에 읽기
- [ ] record_id / category 연결 및 예상 중량 계산
- [ ] 기록 테이블 및 상태별 요약/필터 출력
- [ ] 한 번 클릭하여 상세 표시, 품목 없는 경우 초기화
- [ ] 정상/오류/검수 대기 및 오차 계산

### 12월 31일 — 결과 저장 및 검증

- [ ] 분석 결과 CSV 저장
- [ ] SIM-003 예상 7.83 kg 및 센서 오류 유지 확인
- [ ] 결측, 비수치, 0kg, 파일 취소 및 잘못된 헤더 테스트
- [ ] 시간 여유 시 이미지 등록·수동 검수·적재 상태 표시
- [ ] 필터 상태와 저장 결과의 일치 여부, 파일 취소·누락 시 기존 화면 유지 확인
- [ ] 최소 기능 완료 후 실측값 입력 및 재계산 (여유 시)
- [ ] UI 정리, 실행 방법 작성 및 시연 녹화

## 8. 후속 확장 및 검증 계획

| 버전 | 구현 범위 | 검증 지표 |
|---|---|---|
| V1 PyQt | 공개 평균중량 기반 추정 및 가상 기록 검증 | 테스트 통과율, 오차 계산 정확성, 저장 결과 일치 |
| V2 딥러닝 | 이미지 객체 탐지 및 자동 품목 집계 | mAP, precision, recall, 품목별 개수 오차 |
| V3 온디바이스 AI | 실제 센서·카메라 연동 및 장애 대응 | 측정 오차, 추론 지연, 장애 탐지·복구, 오판 횟수 |
| V4 장기 | 복수 수거함 및 일정/경로 지원 | 방문 횟수, 적재 초과, 수거 지연, 운영비 |

후속 프로젝트는 교육과정에서 허용하는 기기·모델·범위에 따라 조정한다. 기존 정기 방문 정책과 상태 기반 정책을 동일한 가상 배출 조건에서 비교하되 방문 횟수만 줄이고 적재 초과나 수거 지연이 늘어나는 방식은 개선으로 판단하지 않는다. 실제 경제성은 설치비, 통신비, 유지보수비와 절감 가능한 운행·검수 비용을 함께 검토한다.

## 9. 제출 및 포트폴리오 계획

교육 공지에 따라 2027-01-04 오전 9시까지 소스코드 ZIP, 육성 시연영상, 실행방법 TXT를 하나의 제출용 ZIP으로 구성한다. 제출 명명 규칙은 공지에 따른다.

포트폴리오에는 경험 기반 문제 정의 → 공개 선행기술 조사 → 요구사항 → 구현 → 테스트 결과 → 한계 → 향후 AI 및 센서 연계 순서로 정리한다. 실제 측정 성과와 가상 테스트 결과를 분리하며 비공개 연구 자료를 공개하지 않는다.

## 10. 교수님께 설명할 주제 선정 문구

> 대학 연구 활동 중 소형 폐가전 인식 및 분류와 수거 데이터 분석을 경험하면서, 센서 측정값이 실제 회수량과 일치하지 않거나 장치 오류가 발생하면 수거 업무에 어려움이 생길 수 있다는 점에 관심을 갖게 되었습니다. 기존 스마트 수거함을 새로 개발하는 것이 아니라, 수거 데이터가 신뢰할 수 있는지 검증하고 장애가 발생했을 때 관리자가 대응할 수 있도록 지원하는 프로그램을 만들고자 합니다. 이번 PyQt 프로젝트에서는 공개된 품목별 평균중량과 가상의 수량으로 예상 물량을 산출합니다. 이와 함께 파일 입력, 센서 오류 구분, 실측 중량 비교, 결과 표시 및 저장 기능을 구현하고, 향후 딥러닝과 온디바이스 AI를 통해 폐가전 영상 인식 및 실제 센서 연동으로 확장할 계획입니다.

**확인할 사항:** 후속 프로젝트에서 V1 결과물 재사용 가능 여부, 기기 및 센서 제공 범위, 실제 운영 자료 사용 가능 여부.

<a id="eco-data"></a>

## 11. 자료실

### 프로젝트 첨부 파일

파일을 열고 GitHub의 **Download raw file** 버튼으로 CSV를 저장한다. 세 파일은 UTF-8 형식이며 API 키 없이 시연에 사용할 수 있다.

| CSV | 내용 |
|---|---|
| [reference_weights.csv](data/reference_weights.csv) | 한국전자제품자원순환공제조합의 제품별 평균중량 중 2022년 열 5종을 정리한 참고표 |
| [demo_records.csv](data/demo_records.csv) | 정상·오차·센서 고장·실측 누락·0 kg을 포함한 가상 기록 5건 |
| [demo_items.csv](data/demo_items.csv) | SIM-003 계산 검증용 가상 품목 4종, 총 7대 |

### 공개 원문과 후속 자료

- [한국전자제품자원순환공제조합 2021 연차보고서 PDF](https://moa.k-erc.or.kr/download/983#page=28) — PDF 28쪽 ‘제품별 평균중량’의 **2022년 열**을 사용했다. 전기포트는 전기주전자에 해당하는 경우에만 연결한다. 연도별 평균은 개별 제품의 실제 무게와 다를 수 있다.
- [폐전기·전자제품 의무대상품목 평균중량 정보 PDF](https://moa.k-erc.or.kr/download/638#page=5) — 과거 품목 분류와 중량 비교용. 시연 기준표에는 혼합하지 않았다.
- [한국환경공단 중소형 폐가전 수거함 거점 정보 API](https://www.data.go.kr/data/15156650/openapi.do) — 후속 버전의 거점 검색에 활용한다. 거점 정보에 가상 센서 기록을 연결해 실제 운영 이력으로 표시하지 않는다.
- [Kaggle E-Waste 데이터셋 검색](https://www.kaggle.com/datasets?search=e-waste) · [이미지 분류 노트북](https://www.kaggle.com/code/mxtuhin/e-waste-classification) — V2 후보 조사용. 국내 대상 품목, 라벨 형식, 이용 조건을 확인한 뒤 학습 자료를 선정한다.

### V2 객체 탐지 학습 자료

**1차 대상은 헤어드라이어, 토스터기, 커피메이커 3종이다.** 먼저 COCO 사전 학습 모델로 앞의 두 품목을 시험하고, Open Images V7에서 세 품목의 위치 라벨이 있는 사진을 선별해 추가 학습한다.

| 데이터셋 | 이미지와 라벨 | YOLO 클래스 확인 |
|---|---|---|
| Google Open Images V7 | [공식 다운로드 및 일부 품목만 받는 방법](https://storage.googleapis.com/openimages/web/download_v7.html) · [사진 미리보기](https://storage.googleapis.com/openimages/web/visualizer/index.html) | [Ultralytics Open Images V7 문서](https://docs.ultralytics.com/datasets/detect/open-images-v7/) |
| COCO 2017 | [공식 이미지 및 주석 다운로드](https://cocodataset.org/#download) | [Ultralytics COCO 문서](https://docs.ultralytics.com/datasets/detect/coco/) |

| 관리 품목 | Open Images V7 | COCO 80종 | 적용 시 확인할 점 |
|---|---|---|---|
| 헤어드라이어 | Hair dryer (231) | hair drier (78) | 두 데이터셋의 영문 표기가 다름 |
| 토스터기 | Toaster (537) | toaster (70) | 사전 학습 모델로 탐지 시험 |
| 커피메이커 | Coffeemaker (123) | 없음 | 가정용으로 확인한 경우에만 가정용 평균중량 적용 |
| 전기주전자 | Kettle (289) | 없음 | 일반 주전자와 구분 후 추가 |
| 전기프라이팬 | Frying pan (211) | 없음 | 전기식 여부를 확인할 수 있는 사진만 선별 |

괄호 속 번호는 위 Ultralytics 설정의 0부터 시작하는 인덱스다. 원본 데이터셋의 식별자와 구분한다. 세 품목만 학습할 때는 헤어드라이어 0, 토스터기 1, 커피메이커 2로 다시 번호를 매겨 라벨 파일과 학습 설정의 순서를 맞춘다.

- [ ] 품목별로 바운딩 박스가 있는 이미지 수와 이용 조건을 확인한다.
- [ ] 사진에 대상 품목이 여러 개 보이면 각 물품에 위치 라벨이 있는지 검수한다.
- [ ] 수거함 환경에서 직접 촬영한 사진 일부를 평가용으로 분리하고 가림·오염·조명에 따른 누락과 중복 탐지를 기록한다.

---

변경 이력: v0.1 초기 수거 관리 기획 → v0.2 현장 및 효율화 설계 보강 → v0.3 데이터 신뢰성 및 장애 대응 중심으로 개발 범위 조정, 공개 선행자료 재확인. → v0.4 공개 평균중량 기반 예상 물량 산출, 시연 CSV 3종 및 원문 자료실 추가. → v0.5 객체 탐지 학습 자료와 품목별 클래스 대응표 추가. → v0.6 메인윈도우 UI/UX·위젯·ObjectName·속성·기술 매핑, 파일 연결, 상태 분리 및 장애 대응 보강. 기존 버전은 Git 커밋 이력에서 확인 가능.
