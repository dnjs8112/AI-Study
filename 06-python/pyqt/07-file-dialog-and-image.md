# 파일 선택과 이미지 뷰어 (12/29)
기준: PyQt5 5.15.x. 수업 코드와 질문을 바탕으로 재구성한 예제. 실제 .ui 파일은 별도 필요.

## 1. 기능으로 API 찾기
| 하고 싶은 일 | API | 반환값 |
|---|---|---|
| 파일 하나 선택 | QFileDialog.getOpenFileName | (str 경로, str 필터) |
| 여러 파일 선택 | QFileDialog.getOpenFileNames | (list[str], str 필터) |
| 저장할 위치 선택 | QFileDialog.getSaveFileName | (str 경로, str 필터) |
| 폴더 선택 | QFileDialog.getExistingDirectory | str |
| 폴더 URL 선택 | QFileDialog.getExistingDirectoryUrl | QUrl |
| 이미지 읽기 | QPixmap(path) | QPixmap 객체 |
| 이미지 표시 | QLabel.setPixmap(pixmap) | None |
| 파일 이름 추출 | QFileInfo(path).fileName() | str |

QFileDialog는 QtWidgets, QPixmap은 QtGui, QUrl/QFileInfo는 QtCore. 파일 선택창은 경로를 반환할 뿐 파일을 읽거나 저장하지 않는다.

## 2. 인자와 반환값
```python
from PyQt5.QtWidgets import QFileDialog
path, selected_filter = QFileDialog.getOpenFileName(
    self, "이미지 열기", "",
    "JPEG (*.jpg *.jpeg);;PNG (*.png);;모든 파일 (*)",
    "JPEG (*.jpg *.jpeg)"
)
if not path:
    return
print(path, selected_filter)
```
인자 순서: 부모 위젯, 제목, 시작 폴더, 필터 문자열, 초기 선택 필터. 필터 종류 사이에는 ;; 사용, 한 종류의 확장자 사이에는 공백. 취소 시 path는 빈 문자열. 튜플 전체의 참/거짓으로 취소를 판단하지 않는다. 저장창도 같은 형태지만 실제 쓰기는 open() 또는 이미지 save() 등으로 별도 구현한다.

```python
folder = QFileDialog.getExistingDirectory(self, "폴더 선택", "")
if folder:
    print(folder)
```

## 3. 이미지 뷰어 실습
Designer: btnOpen(QPushButton), lblImage(QLabel), QScrollArea 내부 scrollAreaWidgetContents에 라벨 배치. 레이아웃과 스크롤 정책을 확인한다.
```python
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import QFileInfo

# Form.__init__에서 setupUi 이후:
# self.btnOpen.clicked.connect(self.open_image)

# Form의 메서드
def open_image(self):
    path, _ = QFileDialog.getOpenFileName(
        self, "이미지 열기", "",
        "비트맵 (*.bmp);;JPEG (*.jpg *.jpeg);;GIF (*.gif);;PNG (*.png);;ICO (*.ico)",
        "JPEG (*.jpg *.jpeg)"
    )
    if not path:
        return
    pixmap = QPixmap(path)
    if pixmap.isNull():
        QMessageBox.warning(self, "오류", "이미지를 읽을 수 없습니다.")
        return
    self.lblImage.setPixmap(pixmap)
    self.lblImage.resize(pixmap.size())
    self.setWindowTitle("이미지뷰어 : " + QFileInfo(path).fileName())
```
데이터 흐름: 클릭 → 파일 경로(str) → QPixmap 객체 → QLabel 화면 → 제목 변경. resize는 레이아웃이 크기를 다시 결정할 수 있으므로 원본 크기로 스크롤할 때는 setMinimumSize(pixmap.size())와 scrollArea의 widgetResizable 설정을 함께 확인. GIF는 QPixmap으로 정지 이미지 표시, 애니메이션은 QMovie 사용.

## 4. 링크 표시
```python
from PyQt5.QtCore import QUrl
from html import escape
url = QFileDialog.getExistingDirectoryUrl(self, "폴더 URL 선택")
if not url.isEmpty():
    s = escape(url.toString(), quote=True)
    self.label.setText(f'<a href="{s}">{s}</a>')
    self.label.setOpenExternalLinks(True)
    self.label.adjustSize()
```
QLabel의 AutoText/RichText가 링크를 해석. 일반 로컬 경로는 QUrl.fromLocalFile(path) 사용. QUrl("C:/...")는 C를 URL scheme으로 잘못 해석할 수 있다. 직접 링크 처리 시 linkActivated(str)와 QDesktopServices.openUrl 활용.

## 5. 오류 확인
- 파일 선택 후 경로가 튜플 그대로라면 path, _로 분리.
- 창이 뜨지만 이미지가 안 나오면 pixmap.isNull(), 경로, 지원 형식 확인.
- 라벨 objectName, 레이아웃, 스크롤 크기 확인.
- 리소스 경로 :/와 일반 파일 경로를 구분.
- 프로젝트에서는 이미지 가져오기 → 미리보기 → 분류 결과/CSV 저장으로 기능을 단계적으로 확장.

참고: [QFileDialog](https://doc.qt.io/qt-5/qfiledialog.html), [QPixmap](https://doc.qt.io/qt-5/qpixmap.html), [QLabel](https://doc.qt.io/qt-5/qlabel.html).
