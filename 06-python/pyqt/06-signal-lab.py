"""독립 실행 PyQt5 시그널 실험실.
실행: python 06-signal-lab.py
Designer 없이 실행하도록 위젯을 코드에서 생성했다.
수업의 gui.ui + Main.py 구조를 대체하는 것이 아니라 이벤트 관찰용이다.
GUI 런타임 테스트는 수행하지 않았음.
"""
import sys
from PyQt5.QtCore import QMetaMethod, QTimer
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGroupBox,
    QPushButton, QCheckBox, QRadioButton, QButtonGroup, QLineEdit,
    QComboBox, QLabel, QPlainTextEdit,
)


class Lab(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('PyQt5 signal laboratory')
        self.resize(760, 650)
        self.lang = []
        self.ticks = 0
        layout = QVBoxLayout(self)

        self.log = QPlainTextEdit()
        self.log.setReadOnly(True)
        self.log.setMaximumBlockCount(250)

        # 1. 클릭과 토글의 차이
        row = QHBoxLayout()
        self.push = QPushButton('일반 버튼')
        self.toggle = QPushButton('토글 버튼')
        self.toggle.setCheckable(True)
        self.push.pressed.connect(lambda: self.record('push.pressed'))
        self.push.released.connect(lambda: self.record('push.released'))
        self.push.clicked.connect(lambda b: self.record('push.clicked', b))
        self.push.toggled.connect(lambda b: self.record('push.toggled', b))
        self.toggle.clicked.connect(lambda b: self.record('toggle.clicked', b))
        self.toggle.toggled.connect(lambda b: self.record('toggle.toggled', b))
        set_checked = QPushButton('코드로 체크 반전')
        set_checked.clicked.connect(self.flip_toggle)
        for button in (self.push, self.toggle, set_checked):
            row.addWidget(button)
        layout.addLayout(row)

        # 2. 체크박스 그룹: 객체 + bool 전달
        group_box = QGroupBox('체크 순서 기억')
        group_layout = QHBoxLayout(group_box)
        self.group = QButtonGroup(self)
        self.group.setExclusive(False)
        for name in ('C', 'C++', 'Java', 'Python'):
            box = QCheckBox(name, group_box)
            self.group.addButton(box)
            group_layout.addWidget(box)
        self.group.buttonToggled.connect(self.on_lang)
        self.lang_label = QLabel('[]')
        layout.addWidget(group_box)
        layout.addWidget(self.lang_label)

        # 3. 별도 라디오 그룹
        radios = QGroupBox('학년')
        radio_layout = QHBoxLayout(radios)
        self.years = QButtonGroup(self)
        self.year = '1학년'
        for name in ('1학년', '2학년', '3학년'):
            radio = QRadioButton(name, radios)
            self.years.addButton(radio)
            radio_layout.addWidget(radio)
            if name == self.year:
                radio.setChecked(True)
        self.years.buttonClicked.connect(self.on_year)
        layout.addWidget(radios)

        # 4. 사용자 입력 vs setText
        row = QHBoxLayout()
        self.line = QLineEdit()
        self.line.setPlaceholderText('직접 입력')
        self.line.textChanged.connect(lambda s: self.record('textChanged', s))
        self.line.textEdited.connect(lambda s: self.record('textEdited', s))
        self.line.returnPressed.connect(lambda: self.record('returnPressed'))
        self.line.editingFinished.connect(lambda: self.record('editingFinished'))
        copy = QPushButton('setText("Hello")')
        copy.clicked.connect(lambda: self.line.setText('Hello'))
        row.addWidget(self.line)
        row.addWidget(copy)
        layout.addLayout(row)

        # 5. 콤보박스
        row = QHBoxLayout()
        self.combo = QComboBox()
        self.combo.setEditable(True)
        self.combo.addItems(['C', 'Java', 'Python'])
        self.combo.activated[int].connect(lambda i: self.record('activated', i))
        self.combo.highlighted[int].connect(lambda i: self.record('highlighted', i))
        self.combo.currentIndexChanged[int].connect(
            lambda i: self.record('currentIndexChanged[int]', i))
        self.combo.currentIndexChanged[str].connect(
            lambda s: self.record('currentIndexChanged[str]', s))
        self.combo.currentTextChanged.connect(
            lambda s: self.record('currentTextChanged', s))
        index_button = QPushButton('코드로 index=2')
        index_button.clicked.connect(lambda: self.combo.setCurrentIndex(2))
        row.addWidget(self.combo)
        row.addWidget(index_button)
        layout.addLayout(row)

        # 6. 타이머
        row = QHBoxLayout()
        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.tick)
        start = QPushButton('타이머 시작')
        stop = QPushButton('타이머 정지')
        start.clicked.connect(lambda: self.timer.start())
        stop.clicked.connect(self.timer.stop)
        self.tick_label = QLabel('0')
        for widget in (start, stop, self.tick_label):
            row.addWidget(widget)
        layout.addLayout(row)

        # 실제 설치된 Qt 객체의 property / signal 이름을 조회
        row = QHBoxLayout()
        for title, obj in [('버튼 API', self.toggle), ('입력창 API', self.line),
                           ('콤보 API', self.combo)]:
            button = QPushButton(title)
            button.clicked.connect(lambda checked=False, w=obj: self.inspect(w))
            row.addWidget(button)
        clear = QPushButton('로그 지우기')
        clear.clicked.connect(self.log.clear)
        row.addWidget(clear)
        layout.addLayout(row)
        layout.addWidget(self.log, 1)

    def record(self, name, *args):
        # repr로 문자열과 정수/불리언의 차이를 확인
        values = ', '.join(repr(a) for a in args)
        self.log.appendPlainText(f'{name}({values})')

    def flip_toggle(self):
        self.toggle.setChecked(not self.toggle.isChecked())

    def on_lang(self, button, checked):
        name = button.text()
        if checked and name not in self.lang:
            self.lang.append(name)
        elif not checked and name in self.lang:
            self.lang.remove(name)
        self.lang_label.setText(str(self.lang))
        self.record('buttonToggled', name, checked)

    def on_year(self, radio):
        self.year = radio.text()
        self.record('buttonClicked', self.year)

    def tick(self):
        self.ticks += 1
        self.tick_label.setText(str(self.ticks))
        self.record('timeout', self.ticks)

    def inspect(self, obj):
        meta = obj.metaObject()
        self.record('class', meta.className())
        self.record('properties', [
            meta.property(i).name() for i in range(meta.propertyCount())])
        signals = []
        for i in range(meta.methodCount()):
            method = meta.method(i)
            if method.methodType() == QMetaMethod.Signal:
                signals.append(bytes(method.methodSignature()).decode())
        self.record('signals', signals)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Lab()
    window.show()
    sys.exit(app.exec_())
