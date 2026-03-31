# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Form(object):
    def setupUi(self, Form):
        Form.setObjectName("Form")
        Form.resize(768, 510)

        self.btnDecrypt = QtWidgets.QPushButton(Form)
        self.btnDecrypt.setGeometry(QtCore.QRect(500, 450, 75, 23))
        self.btnDecrypt.setObjectName("btnDecrypt")

        self.label_2 = QtWidgets.QLabel(Form)
        self.label_2.setGeometry(QtCore.QRect(190, 150, 100, 21))
        self.label_2.setObjectName("label_2")

        self.txtInput = QtWidgets.QTextEdit(Form)
        self.txtInput.setGeometry(QtCore.QRect(280, 150, 401, 71))
        self.txtInput.setObjectName("txtInput")

        self.label_3 = QtWidgets.QLabel(Form)
        self.label_3.setGeometry(QtCore.QRect(190, 240, 100, 21))
        self.label_3.setObjectName("label_3")

        # ⚠️ Cipher dùng QLineEdit
        self.txtCipher = QtWidgets.QLineEdit(Form)
        self.txtCipher.setGeometry(QtCore.QRect(280, 240, 401, 61))
        self.txtCipher.setObjectName("txtCipher")

        self.label_4 = QtWidgets.QLabel(Form)
        self.label_4.setGeometry(QtCore.QRect(160, 400, 120, 31))
        self.label_4.setObjectName("label_4")

        self.txtOutput = QtWidgets.QTextEdit(Form)
        self.txtOutput.setGeometry(QtCore.QRect(270, 350, 411, 71))
        self.txtOutput.setObjectName("txtOutput")

        self.btnEncrypt = QtWidgets.QPushButton(Form)
        self.btnEncrypt.setGeometry(QtCore.QRect(390, 450, 75, 23))
        self.btnEncrypt.setObjectName("btnEncrypt")

        self.btnGenerateKey = QtWidgets.QPushButton(Form)
        self.btnGenerateKey.setGeometry(QtCore.QRect(270, 450, 91, 23))
        self.btnGenerateKey.setObjectName("btnGenerateKey")

        self.btnClear = QtWidgets.QPushButton(Form)
        self.btnClear.setGeometry(QtCore.QRect(600, 450, 75, 23))
        self.btnClear.setObjectName("btnClear")

        self.label = QtWidgets.QLabel(Form)
        self.label.setGeometry(QtCore.QRect(350, 60, 111, 51))
        self.label.setObjectName("label")

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)

    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "ECC"))
        self.btnDecrypt.setText(_translate("Form", "Decrypt"))
        self.label_2.setText(_translate("Form", "Plain Text"))
        self.label_3.setText(_translate("Form", "Cipher Text"))
        self.label_4.setText(_translate("Form", "Decrypted Text"))
        self.btnEncrypt.setText(_translate("Form", "Encrypt"))
        self.btnGenerateKey.setText(_translate("Form", "GenerateKey"))
        self.btnClear.setText(_translate("Form", "Clear"))
        self.label.setText(_translate("Form", "ECC"))