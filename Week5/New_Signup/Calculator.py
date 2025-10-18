import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QPushButton, QVBoxLayout, QWidget, QHBoxLayout


class Calculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.setGeometry(100, 100, 300, 400)
        self.initUI()

    def initUI(self):
        # Main layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout()

        # Input field
        self.input_field = QLineEdit()
        self.input_field.setReadOnly(True)
        self.input_field.setStyleSheet("font-size: 20px; height: 50px;")
        self.layout.addWidget(self.input_field)

        # Buttons layout
        self.buttons_layout = QVBoxLayout()

        # Buttons
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", "=", "+"],
        ]

        for row in buttons:
            row_layout = QHBoxLayout()
            for button in row:
                btn = QPushButton(button)
                btn.setStyleSheet("font-size: 20px; height: 50px; width: 50px;")
                btn.clicked.connect(self.on_button_click)
                row_layout.addWidget(btn)
            self.buttons_layout.addLayout(row_layout)

        self.layout.addLayout(self.buttons_layout)
        self.central_widget.setLayout(self.layout)

    def on_button_click(self):
        sender = self.sender().text()

        if sender == "C":
            self.input_field.setText("")
        elif sender == "=":
            try:
                expression = self.input_field.text()
                result = str(eval(expression))
                self.input_field.setText(result)
            except Exception:
                self.input_field.setText("Error")
        else:
            self.input_field.setText(self.input_field.text() + sender)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    calculator = Calculator()
    calculator.show()
    sys.exit(app.exec_())
