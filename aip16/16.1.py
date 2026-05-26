import sys
import urllib.request
import json
from PyQt5 import QtWidgets, QtCore


class CurrencyConverterApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Конвертер валют")
        self.setFixedSize(480, 580)
        self.init_ui()

    def init_ui(self):
        central = QtWidgets.QWidget()
        central.setStyleSheet("background-color: #22222e;")
        self.setCentralWidget(central)

        layout = QtWidgets.QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 20)
        layout.setSpacing(0)

        # Красная шапка
        header = QtWidgets.QFrame()
        header.setFixedHeight(200)
        header.setStyleSheet("background-color: #fb5b5d;")
        header_layout = QtWidgets.QVBoxLayout(header)
        header_layout.setAlignment(QtCore.Qt.AlignCenter)

        title = QtWidgets.QLabel("КОНВЕРТЕР ВАЛЮТ")
        title.setAlignment(QtCore.Qt.AlignCenter)
        title.setStyleSheet("color: white; font-family: Impact; font-size: 28px; letter-spacing: 2px;")
        header_layout.addWidget(title)

        hint = QtWidgets.QLabel("Введите сумму и коды валют  (USD, EUR, RUB...)")
        hint.setAlignment(QtCore.Qt.AlignCenter)
        hint.setStyleSheet("color: rgba(255,255,255,0.8); font-size: 13px;")
        header_layout.addWidget(hint)

        layout.addWidget(header)

        # Поля ввода
        fields_layout = QtWidgets.QVBoxLayout()
        fields_layout.setContentsMargins(50, 30, 50, 0)
        fields_layout.setSpacing(14)

        field_style = """
            background-color: #22222e;
            border: 2px solid #f66867;
            border-radius: 30px;
            color: white;
            font-family: Impact;
            font-size: 18px;
            padding: 0 20px;
        """

        self.input_cur = QtWidgets.QLineEdit()
        self.input_cur.setPlaceholderText("Из валюты  (например: USD)")
        self.input_cur.setFixedHeight(55)
        self.input_cur.setAlignment(QtCore.Qt.AlignCenter)
        self.input_cur.setStyleSheet(field_style)
        fields_layout.addWidget(self.input_cur)

        self.input_sum = QtWidgets.QLineEdit()
        self.input_sum.setPlaceholderText("Сколько  (например: 100)")
        self.input_sum.setFixedHeight(55)
        self.input_sum.setAlignment(QtCore.Qt.AlignCenter)
        self.input_sum.setStyleSheet(field_style)
        fields_layout.addWidget(self.input_sum)

        self.output_cur = QtWidgets.QLineEdit()
        self.output_cur.setPlaceholderText("В валюту  (например: EUR)")
        self.output_cur.setFixedHeight(55)
        self.output_cur.setAlignment(QtCore.Qt.AlignCenter)
        self.output_cur.setStyleSheet(field_style)
        fields_layout.addWidget(self.output_cur)

        self.output_sum = QtWidgets.QLineEdit()
        self.output_sum.setPlaceholderText("Итого")
        self.output_sum.setFixedHeight(55)
        self.output_sum.setAlignment(QtCore.Qt.AlignCenter)
        self.output_sum.setReadOnly(True)
        self.output_sum.setStyleSheet(field_style.replace("#f66867", "#44cc88"))
        fields_layout.addWidget(self.output_sum)

        layout.addLayout(fields_layout)
        layout.addSpacing(20)

        # Кнопка
        self.btn = QtWidgets.QPushButton("КОНВЕРТИРОВАТЬ")
        self.btn.setFixedHeight(55)
        self.btn.setFixedWidth(380)
        self.btn.setStyleSheet("""
            QPushButton {
                background-color: #fb5b5d;
                border-radius: 27px;
                color: white;
                font-family: Impact;
                font-size: 20px;
                letter-spacing: 1px;
            }
            QPushButton:pressed { background-color: #fa4244; }
            QPushButton:hover   { background-color: #fc6e70; }
        """)
        self.btn.clicked.connect(self.do_convert)

        btn_row = QtWidgets.QHBoxLayout()
        btn_row.addWidget(self.btn)
        layout.addLayout(btn_row)

        self.status = QtWidgets.QLabel("")
        self.status.setAlignment(QtCore.Qt.AlignCenter)
        self.status.setStyleSheet("color: #f66867; font-size: 14px;")
        layout.addWidget(self.status)

    def do_convert(self):
        from_cur = self.input_cur.text().strip().upper()
        to_cur   = self.output_cur.text().strip().upper()
        sum_str  = self.input_sum.text().strip()

        if not from_cur or not to_cur or not sum_str:
            self.status.setText("Заполните все три поля!")
            return

        try:
            amount = float(sum_str)
        except ValueError:
            self.status.setText("Сумма должна быть числом!")
            return

        try:
            url = f"https://api.exchangerate-api.com/v4/latest/{from_cur}"
            with urllib.request.urlopen(url, timeout=5) as response:
                data = json.loads(response.read())

            if to_cur not in data["rates"]:
                self.status.setText(f"Неизвестная валюта: {to_cur}")
                return

            rate = data["rates"][to_cur]
            result = round(amount * rate, 2)

            self.output_sum.setText(str(result))
            self.status.setText(f"{amount} {from_cur}  ->  {result} {to_cur}")
            self.status.setStyleSheet("color: #44cc88; font-size: 14px;")

        except Exception as e:
            self.status.setText(f"Ошибка: {e}")
            self.status.setStyleSheet("color: #f66867; font-size: 14px;")


app = QtWidgets.QApplication(sys.argv)
window = CurrencyConverterApp()
window.show()
sys.exit(app.exec_())
