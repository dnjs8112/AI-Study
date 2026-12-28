# 프로젝트 준비 — 타이머, 스레드, 구현 순서

수업에서 충분히 다루지 못한 부분을 위한 추가 학습용. 이 예제는 실제 장치나 모델을 연결하지 않은 기본 패턴이며 실행 환경에서 테스트하지 않았다.

## 1. QTimer — 일정 시간마다 짧은 작업

```python
from PyQt5.QtCore import QTimer

# __init__에서 setupUi 이후
self.counter = 0
self.timer = QTimer(self)
self.timer.timeout.connect(self.update_value)
self.timer.start(1000)   # ms

def update_value(self):
    self.counter += 1
    self.lblValue.setText(str(self.counter))
```
stop()으로 중지. 타이머는 스레드가 아니며 GUI 스레드에서 오래 걸리는 작업을 실행하면 화면이 멈춘다. 센서값 표시, 시계, 짧은 상태 갱신에 유용. 정밀 실시간 보장 없음.

## 2. QThread — 긴 작업은 GUI 밖으로

간단한 1회 작업 예제. GUI 위젯은 메인 스레드에서만 갱신.
```python
from PyQt5.QtCore import QThread, pyqtSignal

class Worker(QThread):
    result = pyqtSignal(str)
    def run(self):
        # 실제 AI 추론/센서 읽기 등으로 교체
        self.result.emit('처리 완료')

# Form의 메서드:
def start_work(self):
    self.btnStart.setEnabled(False)
    self.worker = Worker(self)
    self.worker.result.connect(self.show_result)
    self.worker.finished.connect(self.work_finished)
    self.worker.start()

def show_result(self, text):
    self.lblResult.setText(text)

def work_finished(self):
    self.btnStart.setEnabled(True)
```
start_work는 btnStart.clicked에 연결. 종료 시 실행 중인 스레드를 정리해야 하며, 장시간/반복 작업은 중단 요청, 타임아웃, finished 처리 등을 추가한다. 예제는 즉시 종료되는 작업 기준이다. 반복 worker의 QObject.moveToThread 방식도 후속 학습 주제.

## 3. 파일 선택 / 화면 전환

```python
path, _ = QFileDialog.getOpenFileName(self, '이미지 선택', '', 'Images (*.png *.jpg)')
if path:
    self.lblImage.setPixmap(QPixmap(path))
# StackedWidget 전환
self.stackedWidget.setCurrentIndex(1)
```
QFileDialog는 QtWidgets, QPixmap은 QtGui. 경로가 없으면 취소. 화면 전환 인덱스는 0부터 시작.

## 4. 2일 프로젝트 구현 순서

| 순서 | 해야 할 것 |
|---|---|
| 1 | 주제와 필수 기능 2~3개 정의 |
| 2 | Designer로 한 화면 구현, objectName 정리 |
| 3 | 입력 → 버튼 → 결과 Label의 최소 흐름 완성 |
| 4 | 검증/오류 메시지, 데이터 저장 또는 갱신 |
| 5 | 여유가 있으면 파일/이미지/타이머 등 추가 |
| 6 | 실행 테스트, README, 시연 자료 |

후속 AI 연계 주제 예: 이미지 데이터 선택·라벨링 GUI, 센서 데이터 모니터링 GUI. 지금 AI 모델까지 완성할 필요는 없다. 실제 AI 연동은 이후 프로젝트에서 추가.

## 5. 복습 문제

- setupUi 전후에 self.btnOK에 접근하면 어떤 차이가 있나?
- clicked와 toggled의 발생 조건과 전달값은?
- textChanged와 textEdited는 setText에 어떻게 반응하나?
- findChild와 findChildren의 반환값은?
- self.lang과 함수 안 lang의 수명 차이는?
- qrc 파일을 변환하는 명령은?
- 화면이 멈추는 긴 연산은 왜 타이머만으로 해결되지 않나?

답은 01~03에서 Ctrl+F로 찾아 확인. 외우기보다 작은 GUI를 직접 만들며 사용한다.

참고: [Qt5 QThread 문서 미러](https://www.typeerror.org/docs/qt~5.15/qthread), [PyQt5 Reference Guide](https://www.riverbankcomputing.com/static/Docs/PyQt5/).
