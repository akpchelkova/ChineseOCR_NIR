#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Панель вывода результатов
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTextEdit, 
                             QProgressBar, QGroupBox)
from PyQt5.QtCore import Qt


class OutputPanelWidget(QWidget):
    """Панель для отображения результатов обработки"""
    
    def __init__(self):
        super().__init__()
        self._init_ui()
        
    def _init_ui(self):
        layout = QVBoxLayout(self)
        
        # Заголовок
        title = QLabel("📊 Результаты обработки")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Статус обработки
        status_group = QGroupBox("Статус:")
        status_layout = QVBoxLayout(status_group)
        
        self.status_label = QLabel("Ожидание загрузки изображения...")
        self.status_label.setStyleSheet("font-size: 14px; color: #666;")
        status_layout.addWidget(self.status_label)
        
        # Прогресс бар
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 100)
        self.progress_bar.setValue(0)
        status_layout.addWidget(self.progress_bar)
        
        layout.addWidget(status_group)
        
        # Распознанный текст
        text_group = QGroupBox("Распознанный текст:")
        text_layout = QVBoxLayout(text_group)
        
        self.text_output = QTextEdit()
        self.text_output.setPlaceholderText("Здесь появится распознанный китайский текст...")
        self.text_output.setMinimumHeight(150)
        self.text_output.setStyleSheet("""
            QTextEdit {
                font-family: 'Microsoft YaHei', 'SimSun', sans-serif;
                font-size: 14px;
                background-color: #fafafa;
                border: 1px solid #ddd;
                border-radius: 3px;
            }
        """)
        text_layout.addWidget(self.text_output)
        
        layout.addWidget(text_group)
        
        # Анализ стиля
        analysis_group = QGroupBox("Анализ стиля:")
        analysis_layout = QVBoxLayout(analysis_group)
        
        self.analysis_label = QLabel("Анализ стиля будет показан после обработки")
        self.analysis_label.setWordWrap(True)
        analysis_layout.addWidget(self.analysis_label)
        
        layout.addWidget(analysis_group)
        
    def set_status(self, status_text):
        """Установка статуса обработки"""
        self.status_label.setText(status_text)
        
    def set_progress(self, value):
        """Установка прогресса (0-100)"""
        self.progress_bar.setValue(value)
        
    def set_recognized_text(self, text):
        """Установка распознанного текста"""
        self.text_output.setText(text)
        
    def set_style_analysis(self, analysis_text):
        """Установка результатов анализа стиля"""
        self.analysis_label.setText(analysis_text)
