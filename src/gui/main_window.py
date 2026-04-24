#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Главное окно приложения
"""

from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QFrame, QSplitter, 
                             QStatusBar, QMenuBar, QMenu, QAction, QFileDialog)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QIcon, QPixmap

from src.gui.widgets.image_loader import ImageLoaderWidget
from src.gui.widgets.style_selector import StyleSelectorWidget
from src.gui.widgets.output_panel import OutputPanelWidget


class MainWindow(QMainWindow):
    """Главное окно приложения ChineseOCR"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ChineseOCR - Анализ стиля иероглифов")
        self.setMinimumSize(1200, 800)
        
        # Инициализация компонентов
        self._init_menu_bar()
        self._init_central_widget()
        self._init_status_bar()
        
    def _init_menu_bar(self):
        """Создание меню приложения"""
        menubar = self.menuBar()
        
        # Меню "Файл"
        file_menu = menubar.addMenu("Файл")
        
        open_action = QAction("Открыть изображение", self)
        open_action.setShortcut("Ctrl+O")
        open_action.triggered.connect(self._open_image)
        file_menu.addAction(open_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("Выход", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Меню "Настройки"
        settings_menu = menubar.addMenu("Настройки")
        
        lang_action = QAction("Язык интерфейса", self)
        settings_menu.addAction(lang_action)
        
        # Меню "Справка"
        help_menu = menubar.addMenu("Справка")
        
        about_action = QAction("О программе", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)
        
    def _init_central_widget(self):
        """Создание центрального виджета"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # Заголовок
        header_label = QLabel("Система распознавания китайских иероглифов с анализом стиля")
        header_label.setStyleSheet("font-size: 18px; font-weight: bold; padding: 10px;")
        header_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header_label)
        
        # Разделитель
        splitter = QSplitter(Qt.Horizontal)
        
        # Левая панель - Загрузка изображения
        self.image_loader = ImageLoaderWidget()
        self.image_loader.image_loaded.connect(self._on_image_loaded)
        splitter.addWidget(self.image_loader)
        
        # Правая панель - Анализ и результат
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setSpacing(10)
        
        # Выбор стиля
        self.style_selector = StyleSelectorWidget()
        self.style_selector.style_selected.connect(self._on_style_selected)
        right_layout.addWidget(self.style_selector)
        
        # Панель результатов
        self.output_panel = OutputPanelWidget()
        right_layout.addWidget(self.output_panel)
        
        splitter.addWidget(right_panel)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(1, 1)
        
        main_layout.addWidget(splitter)
        
        # Кнопка обработки
        process_btn = QPushButton("▶ Обработать изображение")
        process_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding: 15px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        process_btn.clicked.connect(self._process_image)
        main_layout.addWidget(process_btn)
        
    def _init_status_bar(self):
        """Создание строки состояния"""
        self.statusBar().showMessage("Готов к работе. Загрузите изображение для анализа.")
        
    def _open_image(self):
        """Открытие диалога выбора файла"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите изображение",
            "",
            "Изображения (*.png *.jpg *.jpeg *.bmp *.tiff);;Все файлы (*)"
        )
        if file_path:
            self.image_loader.load_image(file_path)
            
    def _on_image_loaded(self, image_path):
        """Обработчик события загрузки изображения"""
        self.statusBar().showMessage(f"Изображение загружено: {image_path}")
        self.output_panel.set_status("Изображение готово к обработке")
        
    def _on_style_selected(self, style):
        """Обработчик выбора стиля"""
        self.statusBar().showMessage(f"Выбран стиль: {style}")
        
    def _process_image(self):
        """Обработка изображения (заглушка для будущей логики)"""
        # Здесь будет вызов ядра системы
        self.output_panel.set_status("Обработка... (функционал в разработке)")
        self.statusBar().showMessage("Запуск модуля анализа...")
        
    def _show_about(self):
        """Окно о программе"""
        from PyQt5.QtWidgets import QMessageBox
        QMessageBox.about(
            self,
            "О программе",
            "ChineseOCR - Система распознавания китайских иероглифов\n"
            "с анализом стиля\n\n"
            "Научно-исследовательская работа\n"
            "Версия: 0.1 (каркас)\n\n"
            "© 2024"
        )
