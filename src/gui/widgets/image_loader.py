#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Виджет загрузки изображения
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QPushButton, 
                             QFileDialog)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QPixmap, QImage


class ImageLoaderWidget(QWidget):
    """Виджет для загрузки и отображения изображения"""
    
    image_loaded = pyqtSignal(str)  # Сигнал: путь к изображению
    
    def __init__(self):
        super().__init__()
        self._init_ui()
        self.current_image_path = None
        
    def _init_ui(self):
        layout = QVBoxLayout(self)
        
        # Заголовок
        title = QLabel("📷 Загрузка изображения")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Область предпросмотра
        self.preview_label = QLabel()
        self.preview_label.setMinimumSize(400, 300)
        self.preview_label.setStyleSheet("""
            QLabel {
                background-color: #f0f0f0;
                border: 2px dashed #cccccc;
                border-radius: 5px;
            }
        """)
        self.preview_label.setAlignment(Qt.AlignCenter)
        self.preview_label.setText("Перетащите изображение\nили нажмите кнопку ниже")
        layout.addWidget(self.preview_label)
        
        # Кнопка загрузки
        self.load_btn = QPushButton("Выбрать файл")
        self.load_btn.clicked.connect(self._browse_file)
        layout.addWidget(self.load_btn)
        
        # Информация о файле
        self.info_label = QLabel("Файл не выбран")
        self.info_label.setStyleSheet("color: #666; font-size: 12px;")
        layout.addWidget(self.info_label)
        
    def _browse_file(self):
        """Открытие диалога выбора файла"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите изображение",
            "",
            "Изображения (*.png *.jpg *.jpeg *.bmp *.tiff);;Все файлы (*)"
        )
        if file_path:
            self.load_image(file_path)
            
    def load_image(self, file_path):
        """Загрузка изображения в предпросмотр"""
        self.current_image_path = file_path
        
        # Загрузка и отображение
        pixmap = QPixmap(file_path)
        scaled_pixmap = pixmap.scaled(
            self.preview_label.size(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        self.preview_label.setPixmap(scaled_pixmap)
        
        # Обновление информации
        import os
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path) / 1024  # КБ
        self.info_label.setText(f"📄 {file_name} | {file_size:.1f} КБ")
        
        # Отправка сигнала
        self.image_loaded.emit(file_path)
