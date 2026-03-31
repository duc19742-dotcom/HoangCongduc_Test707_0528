import sys
import math
from PyQt5.QtWidgets import QApplication, QWidget
from transposition_ui import Ui_Form


class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # Gắn nút
        self.ui.btnEncrypt.clicked.connect(self.encrypt)
        self.ui.btnDecrypt.clicked.connect(self.decrypt)
        self.ui.btnClear.clicked.connect(self.clear)

    # ===== logic =====
    def encrypt_transposition(self, text, key):
        result = [''] * key
        for col in range(key):
            pointer = col
            while pointer < len(text):
                result[col] += text[pointer]
                pointer += key
        return ''.join(result)

    def decrypt_transposition(self, text, key):
        num_cols = math.ceil(len(text) / key)
        num_rows = key
        num_shaded = (num_cols * num_rows) - len(text)

        result = [''] * num_cols
        col = 0
        row = 0

        for char in text:
            result[col] += char
            col += 1

            if (col == num_cols) or (col == num_cols - 1 and row >= num_rows - num_shaded):
                col = 0
                row += 1

        return ''.join(result)

    # ===== button =====
    def encrypt(self):
        try:
            text = self.ui.txtInput.toPlainText()
            key = int(self.ui.txtKey.text())
            result = self.encrypt_transposition(text, key)
            self.ui.txtOutput.setPlainText(result)
        except:
            self.ui.txtOutput.setPlainText("Lỗi key!")

    def decrypt(self):
        try:
            text = self.ui.txtInput.toPlainText()
            key = int(self.ui.txtKey.text())
            result = self.decrypt_transposition(text, key)
            self.ui.txtOutput.setPlainText(result)
        except:
            self.ui.txtOutput.setPlainText("Lỗi key!")

    def clear(self):
        self.ui.txtInput.clear()
        self.ui.txtKey.clear()
        self.ui.txtOutput.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())