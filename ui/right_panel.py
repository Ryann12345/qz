from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QFrame, QTabWidget, QCheckBox, QSpacerItem,
    QSizePolicy, QGraphicsDropShadowEffect, QProgressBar,
    QButtonGroup, QRadioButton, QGridLayout
)
from PyQt5.QtCore import Qt, pyqtSignal, QSize, QPropertyAnimation, QEasingCurve, QPoint
from PyQt5.QtGui import QFont, QCursor, QColor

from .styles import Colors, get_secondary_button_stylesheet, get_tag_stylesheet
from datetime import datetime, timedelta


class RightPanel(QWidget):
    document_checked = pyqtSignal(str, bool)
    favorite_toggled = pyqtSignal(str, str, bool)
    
    def __init__(self):
        super().__init__()
        self.current_country = None
        self.current_visa_type = None
        self.is_favorite = False
        self.setup_ui()
        
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {Colors.BG_SECONDARY};
            }}
        """)
        
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
        """)
        
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(40, 40, 40, 40)
        self.content_layout.setSpacing(32)
        
        self.show_placeholder()
        
        self.scroll.setWidget(self.content_widget)
        layout.addWidget(self.scroll)
        
    def clear_content_layout(self):
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)
            if item.widget():
                item.widget().setParent(None)
            elif item.layout():
                self.clear_sub_layout(item.layout())
            del item
    
    def clear_sub_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().setParent(None)
            elif item.layout():
                self.clear_sub_layout(item.layout())
            del item
        
    def show_placeholder(self):
        self.clear_content_layout()
        
        placeholder_container = QWidget()
        placeholder_layout = QVBoxLayout(placeholder_container)
        placeholder_layout.setContentsMargins(0, 100, 0, 0)
        
        icon_label = QLabel("✈️")
        icon_label.setStyleSheet(f"""
            QLabel {{
                font-size: 80px;
                background: transparent;
            }}
        """)
        icon_label.setAlignment(Qt.AlignCenter)
        placeholder_layout.addWidget(icon_label)
        
        title_label = QLabel("开始规划您的签证申请")
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 24px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
                margin-top: 20px;
            }}
        """)
        title_label.setAlignment(Qt.AlignCenter)
        placeholder_layout.addWidget(title_label)
        
        desc_label = QLabel("请从左侧选择目的地国家和签证类型\n查看详细的申请材料、时间线和费用信息")
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
                margin-top: 12px;
                line-height: 1.8;
            }}
        """)
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        placeholder_layout.addWidget(desc_label)
        
        placeholder_layout.addStretch()
        
        self.content_layout.addWidget(placeholder_container)
        
    def update_content(self, country_code, visa_type_code, country_info, visa_info, doc_progress, is_favorite):
        self.current_country = country_code
        self.current_visa_type = visa_type_code
        self.is_favorite = is_favorite
        self.doc_progress = doc_progress
        
        self.clear_content_layout()
        
        header = self.create_header_section(country_info, visa_info)
        self.content_layout.addWidget(header)
        
        overview = self.create_overview_section(country_info, visa_info)
        self.content_layout.addWidget(overview)
        
        tabs = QTabWidget()
        tabs.setStyleSheet(f"""
            QTabWidget::pane {{
                border: none;
                background-color: transparent;
            }}
            QTabBar::tab {{
                background-color: transparent;
                color: {Colors.TEXT_SECONDARY};
                border: none;
                padding: 14px 28px;
                font-weight: 600;
                font-size: 14px;
                border-bottom: 3px solid transparent;
            }}
            QTabBar::tab:selected {{
                color: {Colors.PRIMARY};
                border-bottom-color: {Colors.PRIMARY};
            }}
            QTabBar::tab:hover:!selected {{
                color: {Colors.TEXT_PRIMARY};
            }}
        """)
        
        materials_tab = self.create_materials_tab(visa_info, doc_progress)
        tabs.addTab(materials_tab, "📋 材料清单")
        
        timeline_tab = self.create_timeline_tab(visa_info)
        tabs.addTab(timeline_tab, "📅 时间线")
        
        costs_tab = self.create_costs_tab(visa_info)
        tabs.addTab(costs_tab, "💰 费用明细")
        
        risks_tab = self.create_risks_tab(visa_info)
        tabs.addTab(risks_tab, "⚠️ 风险提示")
        
        self.content_layout.addWidget(tabs)
        
        self.content_layout.addStretch()
        
    def create_header_section(self, country_info, visa_info):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.PRIMARY_LIGHT});
                border-radius: 16px;
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(20)
        
        flag_label = QLabel(country_info["flag"])
        flag_label.setStyleSheet(f"""
            QLabel {{
                font-size: 60px;
                background: transparent;
            }}
        """)
        layout.addWidget(flag_label)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(6)
        
        country_name = QLabel(country_info["name"])
        country_name.setStyleSheet(f"""
            QLabel {{
                font-size: 28px;
                font-weight: 800;
                color: {Colors.TEXT_LIGHT};
                background: transparent;
            }}
        """)
        info_layout.addWidget(country_name)
        
        visa_name = QLabel(visa_info["name"])
        visa_name.setStyleSheet(f"""
            QLabel {{
                font-size: 16px;
                font-weight: 500;
                color: rgba(255, 255, 255, 0.9);
                background: transparent;
            }}
        """)
        info_layout.addWidget(visa_name)
        
        desc = QLabel(visa_info["description"])
        desc.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                color: rgba(255, 255, 255, 0.75);
                background: transparent;
                margin-top: 4px;
            }}
        """)
        info_layout.addWidget(desc)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        self.favorite_btn = QPushButton("⭐ 收藏" if not self.is_favorite else "★ 已收藏")
        self.favorite_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.favorite_btn.setMinimumHeight(44)
        self.favorite_btn.setMinimumWidth(120)
        self.update_favorite_button_style()
        self.favorite_btn.clicked.connect(self.on_favorite_clicked)
        layout.addWidget(self.favorite_btn)
        
        return frame
        
    def update_favorite_button_style(self):
        if self.is_favorite:
            self.favorite_btn.setText("★ 已收藏")
            self.favorite_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: rgba(255, 255, 255, 0.2);
                    color: {Colors.TEXT_LIGHT};
                    border: 2px solid rgba(255, 255, 255, 0.5);
                    border-radius: 10px;
                    padding: 10px 20px;
                    font-weight: 600;
                    font-size: 14px;
                }}
                QPushButton:hover {{
                    background-color: rgba(255, 255, 255, 0.3);
                }}
            """)
        else:
            self.favorite_btn.setText("☆ 收藏")
            self.favorite_btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: rgba(255, 255, 255, 0.15);
                    color: {Colors.TEXT_LIGHT};
                    border: 2px dashed rgba(255, 255, 255, 0.4);
                    border-radius: 10px;
                    padding: 10px 20px;
                    font-weight: 600;
                    font-size: 14px;
                }}
                QPushButton:hover {{
                    background-color: rgba(255, 255, 255, 0.25);
                    border-style: solid;
                }}
            """)
        
    def create_overview_section(self, country_info, visa_info):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 12px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(30)
        
        stats = [
            {
                "icon": "⏱️",
                "title": "办理时长",
                "value": f"{visa_info['processing_days']} 个工作日",
                "desc": "使馆审核时间"
            },
            {
                "icon": "📆",
                "title": "签证有效期",
                "value": f"{visa_info['validity_days'] // 30} 个月" if visa_info['validity_days'] >= 30 else f"{visa_info['validity_days']} 天",
                "desc": "最长停留"
            },
            {
                "icon": "🏨",
                "title": "单次停留",
                "value": f"{visa_info['stay_days']} 天",
                "desc": "入境后可停留"
            },
            {
                "icon": "📄",
                "title": "材料数量",
                "value": f"{len(visa_info.get('required_documents', []))} 项",
                "desc": "需要准备"
            }
        ]
        
        for i, stat in enumerate(stats):
            stat_frame = self.create_stat_card(stat)
            layout.addWidget(stat_frame)
            
            if i < len(stats) - 1:
                separator = QFrame()
                separator.setFrameShape(QFrame.VLine)
                separator.setStyleSheet(f"""
                    QFrame {{
                        color: {Colors.BORDER_LIGHT};
                        background-color: {Colors.BORDER_LIGHT};
                        width: 1px;
                    }}
                """)
                layout.addWidget(separator)
        
        return frame
        
    def create_stat_card(self, stat):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        
        icon_label = QLabel(stat["icon"])
        icon_label.setStyleSheet(f"""
            QLabel {{
                font-size: 24px;
                background: transparent;
            }}
        """)
        layout.addWidget(icon_label)
        
        title_label = QLabel(stat["title"])
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
            }}
        """)
        layout.addWidget(title_label)
        
        value_label = QLabel(stat["value"])
        value_label.setStyleSheet(f"""
            QLabel {{
                font-size: 18px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(value_label)
        
        desc_label = QLabel(stat["desc"])
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 11px;
                color: {Colors.TEXT_MUTED};
                background: transparent;
            }}
        """)
        layout.addWidget(desc_label)
        
        return widget
        
    def create_materials_tab(self, visa_info, doc_progress):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 20, 0, 0)
        layout.setSpacing(16)
        
        docs = visa_info.get("required_documents", [])
        
        progress_frame = QFrame()
        progress_layout = QHBoxLayout(progress_frame)
        progress_layout.setContentsMargins(16, 16, 16, 16)
        progress_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 12px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        completed = 0
        for doc in docs:
            doc_id = doc["id"]
            if doc_id in doc_progress and doc_progress[doc_id]["status"] == "completed":
                completed += 1
        
        progress_text = QLabel(f"材料准备进度: {completed}/{len(docs)}")
        progress_text.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        progress_layout.addWidget(progress_text)
        progress_layout.addStretch()
        
        progress_bar = QProgressBar()
        progress_bar.setMinimum(0)
        progress_bar.setMaximum(len(docs))
        progress_bar.setValue(completed)
        progress_bar.setTextVisible(False)
        progress_bar.setFixedHeight(10)
        progress_bar.setFixedWidth(250)
        progress_bar.setStyleSheet(f"""
            QProgressBar {{
                background-color: {Colors.BG_TERTIARY};
                border-radius: 5px;
                border: none;
            }}
            QProgressBar::chunk {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.PRIMARY_LIGHT});
                border-radius: 5px;
            }}
        """)
        progress_layout.addWidget(progress_bar)
        
        layout.addWidget(progress_frame)
        
        categories = {}
        for doc in docs:
            category = doc.get("category", "其他材料")
            if category not in categories:
                categories[category] = []
            categories[category].append(doc)
        
        for category, category_docs in categories.items():
            category_frame = QFrame()
            category_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: {Colors.BG_PRIMARY};
                    border-radius: 12px;
                    border: 1px solid {Colors.BORDER_LIGHT};
                }}
            """)
            
            category_layout = QVBoxLayout(category_frame)
            category_layout.setContentsMargins(20, 20, 20, 20)
            category_layout.setSpacing(12)
            
            category_header = QHBoxLayout()
            category_title = QLabel(f"📁 {category}")
            category_title.setStyleSheet(f"""
                QLabel {{
                    font-size: 15px;
                    font-weight: 700;
                    color: {Colors.TEXT_PRIMARY};
                    background: transparent;
                }}
            """)
            category_header.addWidget(category_title)
            
            category_count = QLabel(f"{len(category_docs)} 项")
            category_count.setStyleSheet(f"""
                QLabel {{
                    font-size: 12px;
                    color: {Colors.TEXT_MUTED};
                    background: transparent;
                }}
            """)
            category_header.addWidget(category_count)
            category_header.addStretch()
            
            category_layout.addLayout(category_header)
            
            for doc in category_docs:
                doc_frame = self.create_document_item(doc, doc_progress)
                category_layout.addWidget(doc_frame)
            
            layout.addWidget(category_frame)
        
        layout.addStretch()
        
        return widget
        
    def create_document_item(self, doc, doc_progress):
        doc_id = doc["id"]
        is_completed = doc_id in doc_progress and doc_progress[doc_id]["status"] == "completed"
        
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_SECONDARY if not is_completed else Colors.SUCCESS + "10"};
                border-radius: 10px;
                border: 1px solid {Colors.SUCCESS if is_completed else Colors.BORDER_LIGHT};
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(16)
        
        checkbox = QCheckBox()
        checkbox.setChecked(is_completed)
        checkbox.setCursor(QCursor(Qt.PointingHandCursor))
        checkbox.setStyleSheet(f"""
            QCheckBox::indicator {{
                width: 22px;
                height: 22px;
                border-radius: 6px;
                border: 2px solid {Colors.BORDER_MEDIUM};
                background-color: {Colors.BG_PRIMARY};
            }}
            QCheckBox::indicator:checked {{
                background-color: {Colors.SUCCESS};
                border-color: {Colors.SUCCESS};
            }}
            QCheckBox::indicator:hover {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        checkbox.stateChanged.connect(
            lambda state, did=doc_id: self.document_checked.emit(did, state == Qt.Checked)
        )
        layout.addWidget(checkbox)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(4)
        
        name_label = QLabel(doc["name"])
        name_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: {'700' if not is_completed else '500'};
                color: {Colors.TEXT_PRIMARY if not is_completed else Colors.TEXT_MUTED};
                background: transparent;
                text-decoration: {'none' if not is_completed else 'line-through'};
            }}
        """)
        info_layout.addWidget(name_label)
        
        notes_label = QLabel(doc["notes"])
        notes_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
            }}
        """)
        notes_label.setWordWrap(True)
        info_layout.addWidget(notes_label)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        if is_completed:
            status_label = QLabel("✓ 已完成")
            status_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 12px;
                    font-weight: 600;
                    color: {Colors.SUCCESS};
                    background: transparent;
                }}
            """)
            layout.addWidget(status_label)
        
        return frame
        
    def create_timeline_tab(self, visa_info):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 20, 0, 0)
        layout.setSpacing(0)
        
        timeline = visa_info.get("timeline", [])
        
        today = datetime.now()
        
        for i, item in enumerate(timeline):
            step_frame = self.create_timeline_step(item, i, len(timeline), today)
            layout.addWidget(step_frame)
        
        layout.addStretch()
        
        return widget
        
    def create_timeline_step(self, item, index, total, today):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: transparent;
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(0, 16, 0, 16)
        layout.setSpacing(20)
        
        dot_container = QVBoxLayout()
        dot_container.setSpacing(0)
        
        dot = QLabel()
        dot.setFixedSize(20, 20)
        dot.setAlignment(Qt.AlignCenter)
        
        date_offset = item.get("date_offset", 0)
        step_date = today + timedelta(days=date_offset)
        
        is_past = date_offset < -3
        is_current = -3 <= date_offset <= 2
        is_future = date_offset > 2
        
        if is_past:
            dot.setStyleSheet(f"""
                QLabel {{
                    background-color: {Colors.SUCCESS};
                    border-radius: 10px;
                    border: 2px solid {Colors.SUCCESS};
                }}
            """)
            dot.setText("✓")
        elif is_current:
            dot.setStyleSheet(f"""
                QLabel {{
                    background-color: {Colors.PRIMARY};
                    border-radius: 10px;
                    border: 3px solid {Colors.PRIMARY + "30"};
                }}
            """)
        else:
            dot.setStyleSheet(f"""
                QLabel {{
                    background-color: {Colors.BG_PRIMARY};
                    border-radius: 10px;
                    border: 2px solid {Colors.BORDER_MEDIUM};
                }}
            """)
        
        dot_container.addWidget(dot)
        
        if index < total - 1:
            line = QFrame()
            line.setFrameShape(QFrame.VLine)
            line.setFixedHeight(40)
            line.setStyleSheet(f"""
                QFrame {{
                    background-color: {Colors.BORDER_LIGHT};
                    width: 2px;
                }}
            """)
            dot_container.addWidget(line)
        
        dot_container.addStretch()
        layout.addLayout(dot_container)
        
        content_frame = QFrame()
        content_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 12px;
                border: 1px solid {Colors.BORDER_LIGHT};
                padding: 16px;
            }}
        """)
        
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(16, 16, 16, 16)
        content_layout.setSpacing(8)
        
        header_layout = QHBoxLayout()
        
        title_label = QLabel(item["title"])
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        date_str = step_date.strftime("%m月%d日")
        date_label = QLabel(date_str)
        date_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12px;
                font-weight: 600;
                color: {Colors.PRIMARY if is_current else Colors.TEXT_MUTED};
                background: transparent;
                padding: 4px 12px;
                background-color: {Colors.PRIMARY + "15" if is_current else Colors.BG_SECONDARY};
                border-radius: 4px;
            }}
        """)
        header_layout.addWidget(date_label)
        
        content_layout.addLayout(header_layout)
        
        desc_label = QLabel(item["description"])
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
                line-height: 1.6;
            }}
        """)
        desc_label.setWordWrap(True)
        content_layout.addWidget(desc_label)
        
        layout.addWidget(content_frame, 1)
        
        return frame
        
    def create_costs_tab(self, visa_info):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 20, 0, 0)
        layout.setSpacing(16)
        
        costs = visa_info.get("costs", [])
        
        categories = {}
        total_amount = 0
        
        for cost in costs:
            category = cost.get("category", "其他费用")
            if category not in categories:
                categories[category] = []
            categories[category].append(cost)
            total_amount += cost["amount"]
        
        summary_frame = QFrame()
        summary_frame.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.PRIMARY_LIGHT});
                border-radius: 12px;
            }}
        """)
        
        summary_layout = QHBoxLayout(summary_frame)
        summary_layout.setContentsMargins(24, 20, 24, 20)
        
        total_label = QLabel("💰 预估总费用")
        total_label.setStyleSheet(f"""
            QLabel {{
                font-size: 16px;
                font-weight: 600;
                color: {Colors.TEXT_LIGHT};
                background: transparent;
            }}
        """)
        summary_layout.addWidget(total_label)
        summary_layout.addStretch()
        
        amount_label = QLabel(f"¥ {total_amount:,.0f}")
        amount_label.setStyleSheet(f"""
            QLabel {{
                font-size: 32px;
                font-weight: 800;
                color: {Colors.TEXT_LIGHT};
                background: transparent;
            }}
        """)
        summary_layout.addWidget(amount_label)
        
        layout.addWidget(summary_frame)
        
        for category, category_costs in categories.items():
            category_frame = QFrame()
            category_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: {Colors.BG_PRIMARY};
                    border-radius: 12px;
                    border: 1px solid {Colors.BORDER_LIGHT};
                }}
            """)
            
            category_layout = QVBoxLayout(category_frame)
            category_layout.setContentsMargins(20, 20, 20, 20)
            category_layout.setSpacing(12)
            
            category_total = sum(c["amount"] for c in category_costs)
            
            header_layout = QHBoxLayout()
            category_title = QLabel(f"📌 {category}")
            category_title.setStyleSheet(f"""
                QLabel {{
                    font-size: 15px;
                    font-weight: 700;
                    color: {Colors.TEXT_PRIMARY};
                    background: transparent;
                }}
            """)
            header_layout.addWidget(category_title)
            header_layout.addStretch()
            
            category_amount = QLabel(f"¥ {category_total:,.0f}")
            category_amount.setStyleSheet(f"""
                QLabel {{
                    font-size: 14px;
                    font-weight: 700;
                    color: {Colors.PRIMARY};
                    background: transparent;
                }}
            """)
            header_layout.addWidget(category_amount)
            
            category_layout.addLayout(header_layout)
            
            for cost in category_costs:
                cost_item = self.create_cost_item(cost)
                category_layout.addWidget(cost_item)
            
            layout.addWidget(category_frame)
        
        layout.addStretch()
        
        return widget
        
    def create_cost_item(self, cost):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_SECONDARY};
                border-radius: 8px;
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(16)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(4)
        
        name_label = QLabel(cost["name"])
        name_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        info_layout.addWidget(name_label)
        
        desc_label = QLabel(cost["description"])
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
            }}
        """)
        info_layout.addWidget(desc_label)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        amount = cost["amount"]
        currency = cost.get("currency", "CNY")
        
        if amount == 0:
            amount_label = QLabel("免费")
            amount_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 14px;
                    font-weight: 600;
                    color: {Colors.SUCCESS};
                    background: transparent;
                }}
            """)
        else:
            amount_label = QLabel(f"¥ {amount:,.0f}")
            amount_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 16px;
                    font-weight: 700;
                    color: {Colors.TEXT_PRIMARY};
                    background: transparent;
                }}
            """)
        layout.addWidget(amount_label)
        
        return frame
        
    def create_risks_tab(self, visa_info):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 20, 0, 0)
        layout.setSpacing(16)
        
        risks = visa_info.get("risks", [])
        
        for risk in risks:
            risk_frame = self.create_risk_item(risk)
            layout.addWidget(risk_frame)
        
        layout.addStretch()
        
        return widget
        
    def create_risk_item(self, risk):
        level = risk.get("level", "medium")
        
        level_config = {
            "high": {
                "color": Colors.DANGER,
                "bg_color": "#FEE2E2",
                "label": "高风险",
                "icon": "🔴"
            },
            "medium": {
                "color": Colors.WARNING,
                "bg_color": "#FEF3C7",
                "label": "中风险",
                "icon": "🟡"
            },
            "low": {
                "color": Colors.INFO,
                "bg_color": "#DBEAFE",
                "label": "低风险",
                "icon": "🔵"
            }
        }
        
        config = level_config.get(level, level_config["medium"])
        
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 12px;
                border: 2px solid {config['bg_color']};
            }}
        """)
        
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)
        
        header_layout = QHBoxLayout()
        
        icon_label = QLabel(config["icon"])
        icon_label.setStyleSheet(f"""
            QLabel {{
                font-size: 20px;
                background: transparent;
            }}
        """)
        header_layout.addWidget(icon_label)
        
        title_label = QLabel(risk["title"])
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 16px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        
        level_label = QLabel(config["label"])
        level_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12px;
                font-weight: 700;
                color: {config['color']};
                background-color: {config['bg_color']};
                padding: 6px 14px;
                border-radius: 6px;
            }}
        """)
        header_layout.addWidget(level_label)
        
        layout.addLayout(header_layout)
        
        desc_label = QLabel(risk["description"])
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
                line-height: 1.7;
            }}
        """)
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)
        
        mitigation_frame = QFrame()
        mitigation_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {config['bg_color']};
                border-radius: 8px;
            }}
        """)
        
        mitigation_layout = QHBoxLayout(mitigation_frame)
        mitigation_layout.setContentsMargins(16, 14, 16, 14)
        mitigation_layout.setSpacing(12)
        
        bulb_label = QLabel("💡")
        bulb_label.setStyleSheet(f"""
            QLabel {{
                font-size: 18px;
                background: transparent;
            }}
        """)
        mitigation_layout.addWidget(bulb_label)
        
        mitigation_text = QLabel(f"<b>应对建议：</b>{risk['mitigation']}")
        mitigation_text.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
                line-height: 1.7;
            }}
        """)
        mitigation_text.setWordWrap(True)
        mitigation_text.setTextFormat(Qt.RichText)
        mitigation_layout.addWidget(mitigation_text)
        
        layout.addWidget(mitigation_frame)
        
        return frame
        
    def on_favorite_clicked(self):
        self.is_favorite = not self.is_favorite
        self.update_favorite_button_style()
        self.favorite_toggled.emit(self.current_country, self.current_visa_type, self.is_favorite)