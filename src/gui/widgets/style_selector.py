#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QRadioButton, 
                             QButtonGroup, QGroupBox, QPushButton)
from PyQt5.QtCore import Qt, pyqtSignal


class StyleSelectorWidget(QWidget):
    
    style_selected = pyqtSignal(str)
    
    STYLES = {
        "Разговорный": "Неформальная переписка, сообщения, чаты",
        "Официально-деловой": "Документы, письма, официальные бумаги",
        "Научный": "Статьи, исследования, техническая литература",
        "Художественный": "Литература, поэзия, творческие тексты",
        "Каллиграфический": "Традиционная каллиграфия, древние стили",
        "Печатный": "Книги, газеты, журналы, шрифты"
    }
    
    def __init__(self):
        super().__init__()
        self._init_ui()
        self.selected_style = None
        
    def _init_ui(self):
        layout = QVBoxLayout(self)
        
        title = QLabel("🎨 Выбор стиля текста")
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        self.style_group = QGroupBox("Рекомендованные стили:")
        group_layout = QVBoxLayout(self.style_group)
        
        self.button_group = QButtonGroup(self)
        
        self.status_label = QLabel(f"Текущий стиль: {list(self.STYLES.keys())[0]}")
        self.status_label.setStyleSheet("color: #4CAF50; font-weight: bold;")
        
        for i, (style_name, description) in enumerate(self.STYLES.items()):
            radio_btn = QRadioButton(f"{style_name}")
            radio_btn.setToolTip(description)
            self.button_group.addButton(radio_btn, i)
            radio_btn.toggled.connect(self._on_style_toggled)
            group_layout.addWidget(radio_btn)
        
        first_btn = self.button_group.buttons()[0]
        first_btn.setChecked(True)
        self.selected_style = list(self.STYLES.keys())[0]
        
        layout.addWidget(self.style_group)
        
        apply_btn = QPushButton("Применить стиль")
        apply_btn.clicked.connect(self._apply_style)
        layout.addWidget(apply_btn)
        
        layout.addWidget(self.status_label)
        
    def _on_style_toggled(self, checked):
        if checked:
            sender = self.sender()
            self.selected_style = sender.text()
            self.status_label.setText(f"Текущий стиль: {self.selected_style}")
            
    def _apply_style(self):
        self.style_selected.emit(self.selected_style)
