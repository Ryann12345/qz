from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QFrame, QComboBox, QLineEdit, QButtonGroup,
    QRadioButton, QSizePolicy, QSpacerItem, QGraphicsOpacityEffect
)
from PyQt5.QtCore import Qt, pyqtSignal, QSize
from PyQt5.QtGui import QFont, QCursor

from .styles import Colors, get_secondary_button_stylesheet, get_tag_stylesheet
from data.mock_data import COUNTRIES, CONTINENTS, get_country_info
from utils.storage import load_favorites, is_favorite


class LeftPanel(QWidget):
    country_selected = pyqtSignal(str)
    visa_type_selected = pyqtSignal(str, str)
    favorite_selected = pyqtSignal(str, str)
    create_plan_requested = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self.current_country = None
        self.current_visa_type = None
        self.setup_ui()
        
    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().setParent(None)
            elif item.layout():
                self.clear_layout(item.layout())
            del item
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(28)
        
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {Colors.BG_PRIMARY};
            }}
        """)
        
        search_section = self.create_search_section()
        layout.addWidget(search_section)
        
        continent_section = self.create_continent_section()
        layout.addWidget(continent_section)
        
        country_list_section = self.create_country_list_section()
        layout.addWidget(country_list_section)
        
        visa_type_section = self.create_visa_type_section()
        layout.addWidget(visa_type_section)
        
        favorite_section = self.create_favorite_section()
        layout.addWidget(favorite_section)
        
        create_plan_btn = QPushButton("+ 生成旅行清单")
        create_plan_btn.setCursor(QCursor(Qt.PointingHandCursor))
        create_plan_btn.setMinimumHeight(48)
        create_plan_btn.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.PRIMARY_LIGHT});
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 12px;
                padding: 12px 24px;
                font-weight: 700;
                font-size: 15px;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY_LIGHT}, stop:1 {Colors.PRIMARY});
            }}
        """)
        create_plan_btn.clicked.connect(self.on_create_plan_clicked)
        layout.addWidget(create_plan_btn)
        
        layout.addStretch()
        
    def create_search_section(self):
        frame = QFrame()
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        title = QLabel("🔍 搜索目的地")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
            }}
        """)
        layout.addWidget(title)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("输入国家名称搜索...")
        self.search_input.textChanged.connect(self.on_search_changed)
        self.search_input.setMinimumHeight(44)
        self.search_input.setStyleSheet(f"""
            QLineEdit {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid transparent;
                border-radius: 10px;
                padding: 10px 16px;
                font-size: 14px;
                color: {Colors.TEXT_PRIMARY};
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
                background-color: {Colors.BG_PRIMARY};
            }}
            QLineEdit:hover {{
                background-color: {Colors.BG_PRIMARY};
            }}
        """)
        layout.addWidget(self.search_input)
        
        return frame
        
    def create_continent_section(self):
        frame = QFrame()
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        title = QLabel("🌍 按大洲筛选")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
            }}
        """)
        layout.addWidget(title)
        
        continents_layout = QHBoxLayout()
        continents_layout.setSpacing(8)
        
        self.continent_buttons = QButtonGroup(self)
        
        all_btn = QPushButton("全部")
        all_btn.setCheckable(True)
        all_btn.setChecked(True)
        all_btn.setCursor(QCursor(Qt.PointingHandCursor))
        all_btn.setMinimumHeight(36)
        all_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 8px;
                padding: 8px 16px;
                font-weight: 600;
                font-size: 13px;
            }}
            QPushButton:checked {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_LIGHT};
            }}
            QPushButton:!checked {{
                background-color: {Colors.BG_SECONDARY};
                color: {Colors.TEXT_SECONDARY};
            }}
            QPushButton:!checked:hover {{
                background-color: {Colors.BG_TERTIARY};
            }}
        """)
        all_btn.clicked.connect(lambda: self.on_continent_selected(None))
        continents_layout.addWidget(all_btn)
        self.continent_buttons.addButton(all_btn)
        
        for continent in ["亚洲", "欧洲", "北美洲", "大洋洲"]:
            btn = QPushButton(continent)
            btn.setCheckable(True)
            btn.setCursor(QCursor(Qt.PointingHandCursor))
            btn.setMinimumHeight(36)
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {Colors.BG_SECONDARY};
                    color: {Colors.TEXT_SECONDARY};
                    border: none;
                    border-radius: 8px;
                    padding: 8px 16px;
                    font-weight: 500;
                    font-size: 13px;
                }}
                QPushButton:checked {{
                    background-color: {Colors.PRIMARY};
                    color: {Colors.TEXT_LIGHT};
                }}
                QPushButton:!checked:hover {{
                    background-color: {Colors.BG_TERTIARY};
                }}
            """)
            btn.clicked.connect(lambda checked, c=continent: self.on_continent_selected(c))
            continents_layout.addWidget(btn)
            self.continent_buttons.addButton(btn)
        
        continents_layout.addStretch()
        layout.addLayout(continents_layout)
        
        return frame
        
    def create_country_list_section(self):
        frame = QFrame()
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        title = QLabel("🏳️ 选择国家")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
            }}
        """)
        layout.addWidget(title)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
        """)
        
        self.country_container = QWidget()
        self.country_layout = QVBoxLayout(self.country_container)
        self.country_layout.setContentsMargins(0, 0, 0, 0)
        self.country_layout.setSpacing(8)
        
        scroll.setWidget(self.country_container)
        layout.addWidget(scroll)
        
        self.populate_countries()
        
        return frame
        
    def create_visa_type_section(self):
        frame = QFrame()
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        title = QLabel("📋 签证类型")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
            }}
        """)
        layout.addWidget(title)
        
        self.visa_type_container = QWidget()
        self.visa_type_layout = QVBoxLayout(self.visa_type_container)
        self.visa_type_layout.setContentsMargins(0, 0, 0, 0)
        self.visa_type_layout.setSpacing(8)
        
        placeholder = QLabel("请先选择国家")
        placeholder.setStyleSheet(f"""
            QLabel {{
                color: {Colors.TEXT_MUTED};
                font-size: 13px;
                padding: 10px;
            }}
        """)
        self.visa_type_layout.addWidget(placeholder)
        
        layout.addWidget(self.visa_type_container)
        
        return frame
        
    def create_favorite_section(self):
        frame = QFrame()
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        title_layout = QHBoxLayout()
        
        title = QLabel("⭐ 我的收藏")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
            }}
        """)
        title_layout.addWidget(title)
        
        title_layout.addStretch()
        
        self.fav_count_label = QLabel("0 个")
        self.fav_count_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12px;
                color: {Colors.TEXT_MUTED};
            }}
        """)
        title_layout.addWidget(self.fav_count_label)
        
        layout.addLayout(title_layout)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setMaximumHeight(150)
        scroll.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
        """)
        
        self.favorite_container = QWidget()
        self.favorite_layout = QVBoxLayout(self.favorite_container)
        self.favorite_layout.setContentsMargins(0, 0, 0, 0)
        self.favorite_layout.setSpacing(6)
        
        scroll.setWidget(self.favorite_container)
        layout.addWidget(scroll)
        
        self.refresh_favorites()
        
        return frame
        
    def populate_countries(self, continent=None, search_text=""):
        self.clear_layout(self.country_layout)
        
        country_codes = []
        if continent:
            country_codes = CONTINENTS.get(continent, [])
        else:
            country_codes = list(COUNTRIES.keys())
        
        if search_text:
            search_text = search_text.lower()
            filtered = []
            for code in country_codes:
                country_info = COUNTRIES[code]
                if (search_text in country_info["name"].lower() or
                    search_text in code.lower()):
                    filtered.append(code)
            country_codes = filtered
        
        for country_code in country_codes:
            country_info = COUNTRIES[country_code]
            
            country_btn = QPushButton(
                f"{country_info['flag']}  {country_info['name']}"
            )
            country_btn.setCursor(QCursor(Qt.PointingHandCursor))
            country_btn.setMinimumHeight(48)
            country_btn.setCheckable(True)
            country_btn.setProperty("country_code", country_code)
            
            is_fav = is_favorite(country_code, list(country_info["visa_types"].keys())[0])
            fav_indicator = " ⭐" if is_fav else ""
            
            country_btn.setText(f"{country_info['flag']}  {country_info['name']}{fav_indicator}")
            
            country_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {Colors.BG_SECONDARY};
                    color: {Colors.TEXT_PRIMARY};
                    border: 2px solid transparent;
                    border-radius: 12px;
                    padding: 14px 18px;
                    font-weight: 500;
                    font-size: 14px;
                    text-align: left;
                }}
                QPushButton:checked {{
                    background-color: {Colors.PRIMARY};
                    border-color: {Colors.PRIMARY};
                    color: {Colors.TEXT_LIGHT};
                }}
                QPushButton:hover:!checked {{
                    background-color: {Colors.BG_TERTIARY};
                    border-color: {Colors.BORDER_MEDIUM};
                }}
            """)
            country_btn.clicked.connect(lambda checked, c=country_code: self.on_country_clicked(c))
            self.country_layout.addWidget(country_btn)
        
        if not country_codes:
            no_results = QLabel("未找到匹配的国家")
            no_results.setStyleSheet(f"""
                QLabel {{
                    color: {Colors.TEXT_MUTED};
                    font-size: 13px;
                    padding: 20px;
                    text-align: center;
                }}
            """)
            no_results.setAlignment(Qt.AlignCenter)
            self.country_layout.addWidget(no_results)
            
        self.country_layout.addStretch()
        
    def populate_visa_types(self, country_code):
        self.clear_layout(self.visa_type_layout)
        
        country_info = get_country_info(country_code)
        if not country_info:
            return
        
        visa_types = country_info.get("visa_types", {})
        
        self.visa_type_buttons = QButtonGroup(self)
        
        for visa_code, visa_info in visa_types.items():
            visa_btn = QPushButton()
            visa_btn.setCursor(QCursor(Qt.PointingHandCursor))
            visa_btn.setMinimumHeight(60)
            visa_btn.setCheckable(True)
            visa_btn.setProperty("visa_code", visa_code)
            
            is_fav = is_favorite(country_code, visa_code)
            fav_indicator = " ⭐" if is_fav else ""
            
            visa_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {Colors.BG_SECONDARY};
                    color: {Colors.TEXT_PRIMARY};
                    border: 2px solid transparent;
                    border-radius: 12px;
                    padding: 16px 18px;
                    text-align: left;
                }}
                QPushButton:checked {{
                    background-color: {Colors.PRIMARY};
                    border-color: {Colors.PRIMARY};
                    color: {Colors.TEXT_LIGHT};
                }}
                QPushButton:checked QLabel {{
                    color: {Colors.TEXT_LIGHT};
                }}
                QPushButton:hover:!checked {{
                    background-color: {Colors.BG_TERTIARY};
                    border-color: {Colors.BORDER_MEDIUM};
                }}
            """)
            
            btn_layout = QVBoxLayout(visa_btn)
            btn_layout.setContentsMargins(4, 4, 4, 4)
            btn_layout.setSpacing(4)
            
            name_label = QLabel(f"{visa_info['name']}{fav_indicator}")
            name_label.setStyleSheet(f"""
                QLabel {{
                    font-weight: 600;
                    font-size: 14px;
                    color: {Colors.TEXT_PRIMARY};
                    background: transparent;
                }}
            """)
            btn_layout.addWidget(name_label)
            
            desc_label = QLabel(f"{visa_info['description']} | {visa_info['processing_days']}个工作日")
            desc_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 12px;
                    color: {Colors.TEXT_SECONDARY};
                    background: transparent;
                }}
            """)
            btn_layout.addWidget(desc_label)
            
            visa_btn.clicked.connect(
                lambda checked, c=country_code, v=visa_code: self.on_visa_type_clicked(c, v)
            )
            self.visa_type_layout.addWidget(visa_btn)
            self.visa_type_buttons.addButton(visa_btn)
        
        self.visa_type_layout.addStretch()
        
    def refresh_favorites(self):
        self.clear_layout(self.favorite_layout)
        
        favorites = load_favorites()
        
        self.fav_count_label.setText(f"{len(favorites)} 个")
        
        if not favorites:
            placeholder = QLabel("暂无收藏，点击右侧⭐添加")
            placeholder.setStyleSheet(f"""
                QLabel {{
                    color: {Colors.TEXT_MUTED};
                    font-size: 12px;
                    padding: 10px;
                }}
            """)
            self.favorite_layout.addWidget(placeholder)
            self.favorite_layout.addStretch()
            return
        
        for fav in favorites:
            country_code = fav["country"]
            visa_type_code = fav["visa_type"]
            
            country_info = get_country_info(country_code)
            if not country_info:
                continue
            
            visa_info = get_visa_info = country_info.get("visa_types", {}).get(visa_type_code)
            if not visa_info:
                continue
            
            fav_btn = QPushButton()
            fav_btn.setCursor(QCursor(Qt.PointingHandCursor))
            fav_btn.setMinimumHeight(44)
            fav_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {Colors.BG_SECONDARY};
                    border: 1px solid {Colors.BORDER_LIGHT};
                    border-radius: 8px;
                    padding: 8px 12px;
                    text-align: left;
                }}
                QPushButton:hover {{
                    background-color: {Colors.BG_TERTIARY};
                    border-color: {Colors.PRIMARY};
                }}
            """)
            
            btn_layout = QVBoxLayout(fav_btn)
            btn_layout.setContentsMargins(4, 4, 4, 4)
            btn_layout.setSpacing(2)
            
            name_label = QLabel(f"{country_info['flag']} {country_info['name']}")
            name_label.setStyleSheet(f"""
                QLabel {{
                    font-weight: 600;
                    font-size: 13px;
                    color: {Colors.TEXT_PRIMARY};
                    background: transparent;
                }}
            """)
            btn_layout.addWidget(name_label)
            
            type_label = QLabel(visa_info["name"])
            type_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 11px;
                    color: {Colors.TEXT_SECONDARY};
                    background: transparent;
                }}
            """)
            btn_layout.addWidget(type_label)
            
            fav_btn.clicked.connect(
                lambda checked, c=country_code, v=visa_type_code: 
                self.favorite_selected.emit(c, v)
            )
            self.favorite_layout.addWidget(fav_btn)
        
        self.favorite_layout.addStretch()
        
    def on_search_changed(self, text):
        self.populate_countries(search_text=text)
        
    def on_continent_selected(self, continent):
        self.populate_countries(continent=continent)
        
    def on_country_clicked(self, country_code):
        self.current_country = country_code
        self.country_selected.emit(country_code)
        self.populate_visa_types(country_code)
        
    def on_visa_type_clicked(self, country_code, visa_type_code):
        self.current_country = country_code
        self.current_visa_type = visa_type_code
        self.visa_type_selected.emit(country_code, visa_type_code)
        
    def on_create_plan_clicked(self):
        self.create_plan_requested.emit()
        
    def select_country(self, country_code):
        for i in range(self.country_layout.count()):
            widget = self.country_layout.itemAt(i).widget()
            if widget and hasattr(widget, "property"):
                if widget.property("country_code") == country_code:
                    widget.setChecked(True)
                    self.on_country_clicked(country_code)
                    break