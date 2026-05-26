import sys
from PyQt5 import QtWidgets
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class BMIApp(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle('Калькулятор ИМТ')
        self.setFixedSize(400, 400)
        self.setStyleSheet('background-color: #f5f5f5;')
        self.init_ui()

    def init_ui(self):
        header = QtWidgets.QLabel('Калькулятор ИМТ', self)
        header.setGeometry(0, 0, 400, 60)
        header.setAlignment(Qt.AlignCenter)
        header.setFont(QFont('Arial', 11, QFont.Bold))
        header.setStyleSheet('background-color: #3f51b5; color: white;')

        lbl_w = QtWidgets.QLabel('Ваш вес (кг):', self)
        lbl_w.setGeometry(40, 85, 200, 25)
        lbl_w.setFont(QFont('Arial', 9))

        self.input_weight = QtWidgets.QLineEdit(self)
        self.input_weight.setGeometry(40, 112, 320, 45)
        self.input_weight.setPlaceholderText('Например: 70')
        self.input_weight.setFont(QFont('Arial', 10))
        self.input_weight.setStyleSheet(self.inp_style())

        lbl_h = QtWidgets.QLabel('Ваш рост (см):', self)
        lbl_h.setGeometry(40, 170, 200, 25)
        lbl_h.setFont(QFont('Arial', 9))

        self.input_height = QtWidgets.QLineEdit(self)
        self.input_height.setGeometry(40, 197, 320, 45)
        self.input_height.setPlaceholderText('Например: 175')
        self.input_height.setFont(QFont('Arial', 10))
        self.input_height.setStyleSheet(self.inp_style())

        btn = QtWidgets.QPushButton('📊 Рассчитать ИМТ', self)
        btn.setGeometry(40, 258, 320, 48)
        btn.setFont(QFont('Arial', 10, QFont.Bold))
        btn.setStyleSheet("""
            QPushButton { background-color: #3f51b5; color: white; border-radius: 24px; }
            QPushButton:pressed { background-color: #283593; }
        """)
        btn.clicked.connect(self.calculate)

        self.result = QtWidgets.QLabel('Введите данные и нажмите кнопку', self)
        self.result.setGeometry(20, 320, 360, 65)
        self.result.setAlignment(Qt.AlignCenter)
        self.result.setFont(QFont('Arial', 9))
        self.result.setWordWrap(True)
        self.result.setStyleSheet(
            'background: white; border: 2px solid #c5cae9; border-radius: 12px; color: #333;'
        )

    def inp_style(self):
        return 'border: 2px solid #7986cb; border-radius: 22px; padding-left: 15px; background: white;'

    def calculate(self):
        try:
            weight = float(self.input_weight.text())
            height_cm = float(self.input_height.text())
            height_m = height_cm / 100
            bmi = round(weight / (height_m ** 2), 1)

            if bmi < 18.5:
                cat, color = '⚠ Недостаточный вес', '#1565c0'
            elif bmi < 25:
                cat, color = '✅ Нормальный вес', '#2e7d32'
            elif bmi < 30:
                cat, color = '⚠ Избыточный вес', '#e65100'
            else:
                cat, color = '🔴 Ожирение', '#b71c1c'

            self.result.setText(f'ИМТ: {bmi}  —  {cat}')
            self.result.setStyleSheet(
                f'background: white; border: 2px solid {color}; '
                f'border-radius: 12px; color: {color}; font-weight: bold;'
            )

        except ValueError:
            self.result.setText('❌ Введите числа в оба поля!')
            self.result.setStyleSheet(
                'background: #ffebee; border: 2px solid red; border-radius: 12px; color: red;'
            )


app = QtWidgets.QApplication(sys.argv)
window = BMIApp()
window.show()
sys.exit(app.exec_())
