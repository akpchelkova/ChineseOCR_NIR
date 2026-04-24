#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Модуль логирования
"""

import logging
from datetime import datetime


def setup_logger():
    """Настройка логгера"""
    logger = logging.getLogger("ChineseOCR")
    logger.setLevel(logging.INFO)
    
    # Консольный обработчик
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Формат
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_handler.setFormatter(formatter)
    
    logger.addHandler(console_handler)
    
    return logger
