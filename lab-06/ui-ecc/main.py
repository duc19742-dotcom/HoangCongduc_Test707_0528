import sys
import base64
from PyQt5.QtWidgets import QApplication, QWidget, QMessageBox
from ecc_ui import Ui_Form

from Crypto.PublicKey import ECC
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import HKDF
from cryptography.fernet import Fernet


class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.private_key = None
        self.public_key = None
        self.cipher_tool = None

        # Nối nút
        self.ui.btnGenerateKey.clicked.connect(self.generate_keys)
        self.ui.btnEncrypt.clicked.connect(self.encrypt_text)
        self.ui.btnDecrypt.clicked.connect(self.decrypt_text)
        self.ui.btnClear.clicked.connect(self.clear_all)

    # ===== GENERATE KEY =====
    def generate_keys(self):
        try:
            self.private_key = ECC.generate(curve='P-256')
            self.public_key = self.private_key.public_key()

            shared_material = (
                str(self.private_key.d) + str(self.public_key.pointQ.x)
            ).encode()

            key = HKDF(
                master=shared_material,
                key_len=32,
                salt=b'',
                hashmod=SHA256,
                num_keys=1
            )

            fernet_key = base64.urlsafe_b64encode(key)
            self.cipher_tool = Fernet(fernet_key)

            QMessageBox.information(self, "Thông báo", "Generate key thành công!")

        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Lỗi tạo key: {e}")

    # ===== ENCRYPT =====
    def encrypt_text(self):
        try:
            text = self.ui.txtInput.toPlainText().strip()

            if not text:
                QMessageBox.warning(self, "Thông báo", "Nhập plain text.")
                return

            if self.cipher_tool is None:
                QMessageBox.warning(self, "Thông báo", "Bấm GenerateKey trước.")
                return

            encrypted = self.cipher_tool.encrypt(text.encode())

            # ⚠️ QLineEdit → setText
            self.ui.txtCipher.setText(encrypted.decode())

        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Lỗi mã hoá: {e}")

    # ===== DECRYPT =====
    def decrypt_text(self):
        try:
            # ⚠️ QLineEdit → text()
            cipher = self.ui.txtCipher.text().strip()

            if not cipher:
                QMessageBox.warning(self, "Thông báo", "Nhập cipher text.")
                return

            if self.cipher_tool is None:
                QMessageBox.warning(self, "Thông báo", "Bấm GenerateKey trước.")
                return

            decrypted = self.cipher_tool.decrypt(cipher.encode())

            self.ui.txtOutput.setPlainText(decrypted.decode())

        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Lỗi giải mã: {e}")

    # ===== CLEAR =====
    def clear_all(self):
        self.ui.txtInput.clear()
        self.ui.txtCipher.clear()
        self.ui.txtOutput.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())