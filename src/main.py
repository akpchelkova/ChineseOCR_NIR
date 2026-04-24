#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Китайский OCR - Система распознавания и анализа стиля
Научно-исследовательская работа
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PyQt5.QtWidgets import QApplication
from src.gui.main_window import MainWindow
from src.utils.logger import setup_logger

def main():
    # Настройка логирования
    logger = setup_logger()
    logger.info("Запуск приложения ChineseOCR_NIR...")
    
    # Создание приложения
    app = QApplication(sys.argv)
    app.setApplicationName("ChineseOCR - Анализ стиля")
    app.setOrganizationName("NIR_Project")
    
    # Загрузка стилей
    try:
        with open("src/gui/styles/theme.qss", "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())
        logger.info("Стили интерфейса загружены")
    except FileNotFoundError:
        logger.warning("Файл стилей не найден, используется тема по умолчанию")
    
    # Создание и показ главного окна
    window = MainWindow()
    window.show()
    
    logger.info("Главное окно отображено")
    
    # Запуск цикла событий
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
