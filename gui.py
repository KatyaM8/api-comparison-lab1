import sys, os
import time
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QLabel, QTextEdit

from PySide6.QtCore import Slot
#from services.yandex_translate import translate_text
from PySide6.QtGui import QIcon

from services.yandex_translate import translate_text_yandex as translate_yandex
from services.mymemory_translate import translate_text_mymemory as translate_mymemory


#основной класс окна

class WinMain(QWidget):
    def __init__(self)-> None:
        super().__init__()

        self.setWindowTitle("Translators")
        self.resize(900, 600)

        self.initUi()

    #буду компоновать элементы в этой функции
    def initUi(self) -> None:

        main_layout: QVBoxLayout = QVBoxLayout(self)

        #Поле ввода (по центру)
        self.input_field: QLineEdit = QLineEdit()
        self.input_field.setFixedHeight(50)
        self.input_field.setFixedWidth(600)
        self.input_field.setPlaceholderText("Введите текст для перевода...")
        center_h: QHBoxLayout = QHBoxLayout()
        center_h.addStretch(1)
        center_h.addWidget(self.input_field, 3)  #для растяжения
        center_h.addStretch(1)

        main_layout.addLayout(center_h)

        #Две кнопки: Яндекс и MyMemory
        btns_h: QHBoxLayout = QHBoxLayout()
        self.yandex_btn: QPushButton = QPushButton("Перевести Яндексом")
        self.yandex_btn.clicked.connect(self.on_translate_yandex)
        btns_h.addWidget(self.yandex_btn)

        self.mymemory_btn: QPushButton = QPushButton("Перевести MyMemory")
        self.mymemory_btn.clicked.connect(self.on_translate_mymemory)
        btns_h.addWidget(self.mymemory_btn)

        main_layout.addLayout(btns_h)

        # 3) Результаты — две колонки (HBox)
        results_h: QHBoxLayout = QHBoxLayout()

        # 3.1 Левая колонка — Яндекс
        left_col = QVBoxLayout()
        left_col.addWidget(QLabel("Яндекс"))
        self.yandex_result: QTextEdit = QTextEdit()
        self.yandex_result.setReadOnly(True)
        left_col.addWidget(self.yandex_result)
        results_h.addLayout(left_col, 1)

        # отдельное окно с временем Яндекса
        left_col.addWidget(QLabel("Время Яндекс:"))
        self.yandex_time: QTextEdit = QTextEdit()
        self.yandex_time.setReadOnly(True)
        self.yandex_time.setFixedHeight(40)
        left_col.addWidget(self.yandex_time)

        results_h.addLayout(left_col, 1)

        # 3.2 Правая колонка — MyMemory
        right_col: QVBoxLayout = QVBoxLayout()
        right_col.addWidget(QLabel("MyMemory"))
        self.mymemory_result: QTextEdit = QTextEdit()
        self.mymemory_result.setReadOnly(True)
        right_col.addWidget(self.mymemory_result)
        results_h.addLayout(right_col, 1)

        # отдельное окно с временем MyMemory
        right_col.addWidget(QLabel("Время MyMemory:"))
        self.mymemory_time: QTextEdit = QTextEdit()
        self.mymemory_time.setReadOnly(True)
        self.mymemory_time.setFixedHeight(40)
        right_col.addWidget(self.mymemory_time)

        results_h.addLayout(right_col, 1)

        main_layout.addLayout(results_h)


    #слот для кнопки яндекса
    @Slot()
    def on_translate_yandex(self) -> None:
        text: str = self.input_field.text().strip() # берём текст из поля ввода
        start: float = time.perf_counter()
        try:
            translated: str = translate_yandex(
                text,
                target_language="en",
                source_language="ru"
            )
            elapsed: float = time.perf_counter() - start
            self.yandex_result.setPlainText(str(translated))
            self.yandex_time.setPlainText(f"{elapsed:.3f} s")
        except Exception as e:
            self.yandex_result.setPlainText(f"Ошибка: {e}")

    #слот для кнопки mymemory
    @Slot()
    def on_translate_mymemory(self) -> None:
        text: str = self.input_field.text().strip()
        start: float = time.perf_counter()
        try:
            translated: str = translate_mymemory(
                text,
                target_language="en",
                source_language="ru"
            )
            elapsed: float = time.perf_counter() - start
            self.mymemory_result.setPlainText(str(translated))
            self.mymemory_time.setPlainText(f"{elapsed:.3f} s")
        except Exception as e:
            self.mymemory_result.setPlainText(f"Ошибка: {e}")










