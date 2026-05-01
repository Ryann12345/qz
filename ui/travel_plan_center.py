from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QScrollArea, QFrame, QTabWidget, QCheckBox, QProgressBar,
    QSpacerItem, QSizePolicy, QMessageBox, QStackedWidget,
    QGraphicsDropShadowEffect, QFileDialog
)
from PyQt5.QtCore import Qt, pyqtSignal, QPoint
from PyQt5.QtGui import QFont, QCursor, QColor

from .styles import Colors
from data.mock_data import get_country_info, get_visa_type_info
from utils.storage import (
    get_all_travel_plans, get_travel_plan, get_plan_document_progress,
    update_plan_document_progress, delete_travel_plan
)
from datetime import datetime, timedelta


class TravelPlanCenter(QWidget):
    plan_selected = pyqtSignal(str)
    back_requested = pyqtSignal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_plan_id = None
        self.current_plan = None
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
        
        self.stacked_widget = QStackedWidget()
        
        self.list_page = self.create_list_page()
        self.stacked_widget.addWidget(self.list_page)
        
        self.detail_page = self.create_detail_page()
        self.stacked_widget.addWidget(self.detail_page)
        
        layout.addWidget(self.stacked_widget)
        
        self.show_list()
        
    def create_list_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(48, 32, 48, 32)
        layout.setSpacing(28)
        
        header = self.create_list_header()
        layout.addWidget(header)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
            QScrollBar:vertical {{
                background-color: transparent;
                width: 8px;
                border-radius: 4px;
            }}
            QScrollBar::handle:vertical {{
                background-color: {Colors.BORDER_MEDIUM};
                border-radius: 4px;
                min-height: 40px;
            }}
            QScrollBar::handle:vertical:hover {{
                background-color: {Colors.PRIMARY};
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)
        
        self.list_container = QWidget()
        self.list_layout = QVBoxLayout(self.list_container)
        self.list_layout.setContentsMargins(0, 0, 0, 0)
        self.list_layout.setSpacing(20)
        
        scroll.setWidget(self.list_container)
        layout.addWidget(scroll, 1)
        
        return page
        
    def create_list_header(self):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_SECONDARY};
                border-radius: 0px;
                border: none;
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(4)
        
        title = QLabel("我的旅行计划")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 26px;
                font-weight: 800;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        info_layout.addWidget(title)
        
        subtitle = QLabel("管理所有签证申请，追踪材料准备进度")
        subtitle.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
            }}
        """)
        info_layout.addWidget(subtitle)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        back_btn = QPushButton("← 返回浏览签证")
        back_btn.setCursor(QCursor(Qt.PointingHandCursor))
        back_btn.setMinimumHeight(44)
        back_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BG_PRIMARY};
                color: {Colors.TEXT_SECONDARY};
                border: 1px solid {Colors.BORDER_LIGHT};
                border-radius: 10px;
                padding: 10px 20px;
                font-weight: 500;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BG_TERTIARY};
                border-color: {Colors.BORDER_MEDIUM};
            }}
        """)
        back_btn.clicked.connect(self.on_back_clicked)
        layout.addWidget(back_btn)
        
        return frame
        
    def create_detail_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        self.detail_scroll = QScrollArea()
        self.detail_scroll.setWidgetResizable(True)
        self.detail_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.detail_scroll.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: transparent;
            }}
            QScrollBar:vertical {{
                background-color: transparent;
                width: 8px;
                border-radius: 4px;
            }}
            QScrollBar::handle:vertical {{
                background-color: {Colors.BORDER_MEDIUM};
                border-radius: 4px;
                min-height: 40px;
            }}
            QScrollBar::handle:vertical:hover {{
                background-color: {Colors.PRIMARY};
            }}
        """)
        
        self.detail_content = QWidget()
        self.detail_layout = QVBoxLayout(self.detail_content)
        self.detail_layout.setContentsMargins(48, 32, 48, 32)
        self.detail_layout.setSpacing(28)
        
        self.detail_scroll.setWidget(self.detail_content)
        layout.addWidget(self.detail_scroll)
        
        return page
        
    def refresh_plan_list(self):
        while self.list_layout.count():
            item = self.list_layout.takeAt(0)
            if item.widget():
                item.widget().setParent(None)
            del item
            
        plans = get_all_travel_plans()
        
        if not plans:
            empty_frame = self.create_empty_state()
            self.list_layout.addWidget(empty_frame)
            self.list_layout.addStretch()
            return
            
        for plan in plans:
            plan_card = self.create_plan_card(plan)
            self.list_layout.addWidget(plan_card)
            
        self.list_layout.addStretch()
        
    def create_empty_state(self):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 16px;
                border: none;
            }}
        """)
        
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(80, 100, 80, 100)
        layout.setSpacing(24)
        
        icon_label = QLabel("✈️")
        icon_label.setStyleSheet(f"""
            QLabel {{
                font-size: 72px;
                background: transparent;
            }}
        """)
        icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_label)
        
        title = QLabel("开始规划您的签证申请")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 22px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        desc = QLabel("点击顶部「返回浏览签证」，选择国家和签证类型\n生成您的第一个旅行计划")
        desc.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
                line-height: 1.8;
            }}
        """)
        desc.setAlignment(Qt.AlignCenter)
        desc.setWordWrap(True)
        layout.addWidget(desc)
        
        return frame
        
    def create_plan_card(self, plan):
        country_info = get_country_info(plan["country"])
        visa_info = get_visa_type_info(plan["country"], plan["visa_type"])
        
        if not country_info or not visa_info:
            return QFrame()
        
        risks = visa_info.get("risks", [])
        high_risk = any(r.get("level") == "high" for r in risks)
        medium_risk = any(r.get("level") == "medium" for r in risks)
        
        total = plan["total_docs"]
        completed = plan["completed_docs"]
        progress_percent = int((completed / total * 100) if total > 0 else 0)
        
        frame = QFrame()
        frame.setCursor(QCursor(Qt.PointingHandCursor))
        frame.setMinimumHeight(160)
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 16px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
            QFrame:hover {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 15))
        shadow.setOffset(QPoint(0, 2))
        frame.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(20)
        
        top_row = QHBoxLayout()
        top_row.setSpacing(20)
        
        flag_label = QLabel(country_info["flag"])
        flag_label.setStyleSheet(f"""
            QLabel {{
                font-size: 48px;
                background: transparent;
            }}
        """)
        top_row.addWidget(flag_label)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(8)
        
        title_row = QHBoxLayout()
        
        country_name = QLabel(f"{country_info['name']} · {visa_info['name']}")
        country_name.setStyleSheet(f"""
            QLabel {{
                font-size: 18px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        title_row.addWidget(country_name)
        
        applicant = plan["travel_info"].get("applicant_name", "")
        if applicant:
            applicant_label = QLabel(f"👤 {applicant}")
            applicant_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 13px;
                    color: {Colors.TEXT_MUTED};
                    background: transparent;
                    padding: 4px 12px;
                    background-color: {Colors.BG_SECONDARY};
                    border-radius: 6px;
                }}
            """)
            title_row.addWidget(applicant_label)
            
        title_row.addStretch()
        info_layout.addLayout(title_row)
        
        meta_row = QHBoxLayout()
        meta_row.setSpacing(20)
        
        departure = plan["travel_info"].get("departure_date", "")
        if departure:
            date_label = QLabel(f"📅 出发: {departure}")
            date_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 14px;
                    color: {Colors.TEXT_SECONDARY};
                    background: transparent;
                }}
            """)
            meta_row.addWidget(date_label)
        
        if high_risk:
            risk_label = QLabel("🔴 高风险注意")
            risk_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 13px;
                    font-weight: 600;
                    color: {Colors.DANGER};
                    background: transparent;
                    padding: 4px 12px;
                    background-color: {Colors.DANGER}15;
                    border-radius: 6px;
                }}
            """)
            meta_row.addWidget(risk_label)
        elif medium_risk:
            risk_label = QLabel("🟡 中风险注意")
            risk_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 13px;
                    font-weight: 600;
                    color: {Colors.WARNING};
                    background: transparent;
                    padding: 4px 12px;
                    background-color: {Colors.WARNING}15;
                    border-radius: 6px;
                }}
            """)
            meta_row.addWidget(risk_label)
        
        meta_row.addStretch()
        info_layout.addLayout(meta_row)
        
        top_row.addLayout(info_layout, 1)
        layout.addLayout(top_row)
        
        progress_row = QHBoxLayout()
        progress_row.setSpacing(16)
        
        progress_label = QLabel(f"材料进度")
        progress_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        progress_row.addWidget(progress_label)
        
        progress_bar = QProgressBar()
        progress_bar.setMinimum(0)
        progress_bar.setMaximum(100)
        progress_bar.setValue(progress_percent)
        progress_bar.setTextVisible(False)
        progress_bar.setFixedHeight(10)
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
        progress_row.addWidget(progress_bar, 1)
        
        progress_text = QLabel(f"{completed}/{total} ({progress_percent}%)")
        progress_text.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 700;
                color: {Colors.PRIMARY};
                background: transparent;
            }}
        """)
        progress_row.addWidget(progress_text)
        
        layout.addLayout(progress_row)
        
        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(12)
        buttons_row.addStretch()
        
        view_btn = QPushButton("查看详情")
        view_btn.setCursor(QCursor(Qt.PointingHandCursor))
        view_btn.setMinimumHeight(40)
        view_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BG_SECONDARY};
                color: {Colors.TEXT_SECONDARY};
                border: 1px solid {Colors.BORDER_LIGHT};
                border-radius: 10px;
                padding: 10px 20px;
                font-weight: 500;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BG_TERTIARY};
                border-color: {Colors.BORDER_MEDIUM};
            }}
        """)
        view_btn.clicked.connect(lambda checked, pid=plan["plan_id"]: self.on_plan_clicked(pid))
        buttons_row.addWidget(view_btn)
        
        continue_btn = QPushButton("继续准备 →")
        continue_btn.setCursor(QCursor(Qt.PointingHandCursor))
        continue_btn.setMinimumHeight(40)
        continue_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 10px;
                padding: 10px 20px;
                font-weight: 600;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {Colors.PRIMARY_LIGHT};
            }}
        """)
        continue_btn.clicked.connect(lambda checked, pid=plan["plan_id"]: self.on_plan_clicked(pid))
        buttons_row.addWidget(continue_btn)
        
        export_btn = QPushButton("导出")
        export_btn.setCursor(QCursor(Qt.PointingHandCursor))
        export_btn.setMinimumHeight(40)
        export_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BG_SECONDARY};
                color: {Colors.TEXT_SECONDARY};
                border: 1px solid {Colors.BORDER_LIGHT};
                border-radius: 10px;
                padding: 10px 16px;
                font-weight: 500;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BG_TERTIARY};
                border-color: {Colors.BORDER_MEDIUM};
            }}
        """)
        export_btn.clicked.connect(lambda checked, pid=plan["plan_id"]: self.on_export_plan(pid))
        buttons_row.addWidget(export_btn)
        
        delete_btn = QPushButton("🗑️")
        delete_btn.setCursor(QCursor(Qt.PointingHandCursor))
        delete_btn.setFixedSize(40, 40)
        delete_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BG_SECONDARY};
                border: none;
                border-radius: 10px;
                font-size: 16px;
            }}
            QPushButton:hover {{
                background-color: {Colors.DANGER}15;
            }}
        """)
        delete_btn.clicked.connect(lambda checked, pid=plan["plan_id"]: self.on_delete_plan(pid))
        buttons_row.addWidget(delete_btn)
        
        layout.addLayout(buttons_row)
        
        return frame
        
    def show_plan_detail(self, plan_id):
        self.current_plan_id = plan_id
        plan = get_travel_plan(plan_id)
        
        if not plan:
            return
            
        self.current_plan = plan
        
        while self.detail_layout.count():
            item = self.detail_layout.takeAt(0)
            if item.widget():
                item.widget().setParent(None)
            del item
            
        header = self.create_detail_header(plan)
        self.detail_layout.addWidget(header)
        
        progress = get_plan_document_progress(plan_id)
        overview = self.create_detail_overview(plan, progress)
        self.detail_layout.addWidget(overview)
        
        action_bar = self.create_detail_action_bar()
        self.detail_layout.addWidget(action_bar)
        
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
                padding: 16px 32px;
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
        
        country_info = get_country_info(plan["country"])
        visa_info = get_visa_type_info(plan["country"], plan["visa_type"])
        
        if country_info and visa_info:
            materials_tab = self.create_materials_tab(plan, progress)
            tabs.addTab(materials_tab, "材料清单")
            
            timeline_tab = self.create_timeline_tab(visa_info, plan)
            tabs.addTab(timeline_tab, "时间线")
            
            costs_tab = self.create_costs_tab(visa_info)
            tabs.addTab(costs_tab, "费用明细")
            
            risks_tab = self.create_risks_tab(visa_info)
            tabs.addTab(risks_tab, "风险提示")
            
        self.detail_layout.addWidget(tabs)
        self.detail_layout.addStretch()
        
        self.stacked_widget.setCurrentWidget(self.detail_page)
        
    def create_detail_header(self, plan):
        country_info = get_country_info(plan["country"])
        visa_info = get_visa_type_info(plan["country"], plan["visa_type"])
        
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 16px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 15))
        shadow.setOffset(QPoint(0, 2))
        frame.setGraphicsEffect(shadow)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(20)
        
        back_btn = QPushButton("← 返回计划列表")
        back_btn.setCursor(QCursor(Qt.PointingHandCursor))
        back_btn.setMinimumHeight(44)
        back_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BG_SECONDARY};
                color: {Colors.TEXT_SECONDARY};
                border: 1px solid {Colors.BORDER_LIGHT};
                border-radius: 10px;
                padding: 10px 20px;
                font-weight: 500;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BG_TERTIARY};
                border-color: {Colors.BORDER_MEDIUM};
            }}
        """)
        back_btn.clicked.connect(self.show_list)
        layout.addWidget(back_btn)
        
        if country_info:
            flag_label = QLabel(country_info["flag"])
            flag_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 52px;
                    background: transparent;
                }}
            """)
            layout.addWidget(flag_label)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(8)
        
        if country_info and visa_info:
            title = QLabel(f"{country_info['name']} · {visa_info['name']}")
            title.setStyleSheet(f"""
                QLabel {{
                    font-size: 24px;
                    font-weight: 800;
                    color: {Colors.TEXT_PRIMARY};
                    background: transparent;
                }}
            """)
            info_layout.addWidget(title)
            
            travel_info = plan.get("travel_info", {})
            applicant = travel_info.get("applicant_name", "")
            departure = travel_info.get("departure_date", "")
            
            meta_row = QHBoxLayout()
            meta_row.setSpacing(16)
            
            if applicant:
                applicant_label = QLabel(f"👤 {applicant}")
                applicant_label.setStyleSheet(f"""
                    QLabel {{
                        font-size: 14px;
                        color: {Colors.TEXT_SECONDARY};
                        background: transparent;
                        padding: 6px 14px;
                        background-color: {Colors.BG_SECONDARY};
                        border-radius: 8px;
                    }}
                """)
                meta_row.addWidget(applicant_label)
                
            if departure:
                date_label = QLabel(f"📅 出发: {departure}")
                date_label.setStyleSheet(f"""
                    QLabel {{
                        font-size: 14px;
                        color: {Colors.TEXT_SECONDARY};
                        background: transparent;
                        padding: 6px 14px;
                        background-color: {Colors.BG_SECONDARY};
                        border-radius: 8px;
                    }}
                """)
                meta_row.addWidget(date_label)
            
            meta_row.addStretch()
            info_layout.addLayout(meta_row)
        
        layout.addLayout(info_layout, 1)
        
        return frame
        
    def create_detail_overview(self, plan, progress):
        country_info = get_country_info(plan["country"])
        visa_info = get_visa_type_info(plan["country"], plan["visa_type"])
        
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 16px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(32, 28, 32, 28)
        layout.setSpacing(40)
        
        docs = plan.get("documents", [])
        completed = 0
        for doc in docs:
            doc_id = doc["id"]
            if doc_id in progress and progress[doc_id].get("status") == "completed":
                completed += 1
                
        total = len(docs)
        
        stats = []
        
        if visa_info:
            stats.extend([
                {
                    "icon": "📄",
                    "title": "材料进度",
                    "value": f"{completed}/{total}",
                    "desc": "已完成/总数"
                },
                {
                    "icon": "⏱️",
                    "title": "办理时长",
                    "value": f"{visa_info['processing_days']} 天",
                    "desc": "使馆审核"
                },
                {
                    "icon": "📆",
                    "title": "签证有效期",
                    "value": f"{visa_info['validity_days'] // 30 if visa_info['validity_days'] >= 30 else visa_info['validity_days']} {'个月' if visa_info['validity_days'] >= 30 else '天'}",
                    "desc": "最长停留"
                },
                {
                    "icon": "🏨",
                    "title": "单次停留",
                    "value": f"{visa_info['stay_days']} 天",
                    "desc": "入境后可停留"
                }
            ])
            
        travel_info = plan.get("travel_info", {})
        traveler_count = travel_info.get("traveler_count", 1)
        
        stats.append({
            "icon": "👥",
            "title": "出行人数",
            "value": f"{traveler_count} 人",
            "desc": travel_info.get("travel_type", "个人旅游")
        })
        
        for i, stat in enumerate(stats):
            stat_frame = self.create_stat_card(stat)
            layout.addWidget(stat_frame)
            
            if i < len(stats) - 1:
                separator = QFrame()
                separator.setFrameShape(QFrame.VLine)
                separator.setStyleSheet(f"""
                    QFrame {{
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
        layout.setSpacing(10)
        
        icon_label = QLabel(stat["icon"])
        icon_label.setStyleSheet(f"""
            QLabel {{
                font-size: 28px;
                background: transparent;
            }}
        """)
        layout.addWidget(icon_label)
        
        title_label = QLabel(stat["title"])
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
            }}
        """)
        layout.addWidget(title_label)
        
        value_label = QLabel(stat["value"])
        value_label.setStyleSheet(f"""
            QLabel {{
                font-size: 20px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(value_label)
        
        desc_label = QLabel(stat["desc"])
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12px;
                color: {Colors.TEXT_MUTED};
                background: transparent;
            }}
        """)
        layout.addWidget(desc_label)
        
        return widget
        
    def create_detail_action_bar(self):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: transparent;
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addStretch()
        
        export_btn = QPushButton("📥 导出清单")
        export_btn.setCursor(QCursor(Qt.PointingHandCursor))
        export_btn.setMinimumHeight(44)
        export_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.SUCCESS};
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 10px;
                padding: 10px 24px;
                font-weight: 600;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: #059669;
            }}
        """)
        export_btn.clicked.connect(lambda: self.on_export_plan(self.current_plan_id))
        layout.addWidget(export_btn)
        
        delete_btn = QPushButton("🗑️ 删除计划")
        delete_btn.setCursor(QCursor(Qt.PointingHandCursor))
        delete_btn.setMinimumHeight(44)
        delete_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.DANGER}15;
                color: {Colors.DANGER};
                border: 1px solid {Colors.DANGER}30;
                border-radius: 10px;
                padding: 10px 24px;
                font-weight: 600;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {Colors.DANGER}25;
            }}
        """)
        delete_btn.clicked.connect(lambda: self.on_delete_plan(self.current_plan_id))
        layout.addWidget(delete_btn)
        
        return frame
        
    def create_materials_tab(self, plan, progress):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 24, 0, 0)
        layout.setSpacing(20)
        
        docs = plan.get("documents", [])
        
        completed = 0
        for doc in docs:
            doc_id = doc["id"]
            if doc_id in progress and progress[doc_id].get("status") == "completed":
                completed += 1
        
        progress_percent = int((completed / len(docs) * 100) if len(docs) > 0 else 0)
        
        progress_frame = QFrame()
        progress_layout = QVBoxLayout(progress_frame)
        progress_layout.setContentsMargins(24, 20, 24, 20)
        progress_layout.setSpacing(12)
        progress_frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 16px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        progress_header = QHBoxLayout()
        
        progress_text = QLabel(f"材料准备进度: {completed}/{len(docs)}")
        progress_text.setStyleSheet(f"""
            QLabel {{
                font-size: 16px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        progress_header.addWidget(progress_text)
        progress_header.addStretch()
        
        progress_percent_label = QLabel(f"{progress_percent}%")
        progress_percent_label.setStyleSheet(f"""
            QLabel {{
                font-size: 18px;
                font-weight: 800;
                color: {Colors.PRIMARY};
                background: transparent;
            }}
        """)
        progress_header.addWidget(progress_percent_label)
        
        progress_layout.addLayout(progress_header)
        
        progress_bar = QProgressBar()
        progress_bar.setMinimum(0)
        progress_bar.setMaximum(100)
        progress_bar.setValue(progress_percent)
        progress_bar.setTextVisible(False)
        progress_bar.setFixedHeight(12)
        progress_bar.setStyleSheet(f"""
            QProgressBar {{
                background-color: {Colors.BG_TERTIARY};
                border-radius: 6px;
                border: none;
            }}
            QProgressBar::chunk {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.PRIMARY_LIGHT});
                border-radius: 6px;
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
                    border-radius: 16px;
                    border: 1px solid {Colors.BORDER_LIGHT};
                }}
            """)
            
            category_layout = QVBoxLayout(category_frame)
            category_layout.setContentsMargins(24, 20, 24, 20)
            category_layout.setSpacing(16)
            
            category_header = QHBoxLayout()
            category_title = QLabel(category)
            category_title.setStyleSheet(f"""
                QLabel {{
                    font-size: 16px;
                    font-weight: 700;
                    color: {Colors.TEXT_PRIMARY};
                    background: transparent;
                }}
            """)
            category_header.addWidget(category_title)
            
            category_count = QLabel(f"{len(category_docs)} 项")
            category_count.setStyleSheet(f"""
                QLabel {{
                    font-size: 13px;
                    color: {Colors.TEXT_MUTED};
                    background: transparent;
                    padding: 4px 12px;
                    background-color: {Colors.BG_SECONDARY};
                    border-radius: 6px;
                }}
            """)
            category_header.addWidget(category_count)
            category_header.addStretch()
            
            category_layout.addLayout(category_header)
            
            for i, doc in enumerate(category_docs):
                doc_frame = self.create_plan_document_item(doc, progress)
                category_layout.addWidget(doc_frame)
                
                if i < len(category_docs) - 1:
                    separator = QFrame()
                    separator.setFrameShape(QFrame.HLine)
                    separator.setStyleSheet(f"""
                        QFrame {{
                            background-color: {Colors.BORDER_LIGHT};
                            height: 1px;
                        }}
                    """)
                    category_layout.addWidget(separator)
            
            layout.addWidget(category_frame)
        
        layout.addStretch()
        
        return widget
        
    def create_plan_document_item(self, doc, progress):
        doc_id = doc["id"]
        is_completed = doc_id in progress and progress[doc_id].get("status") == "completed"
        
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_SECONDARY if not is_completed else Colors.PRIMARY + "10"};
                border-radius: 12px;
                border: none;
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
                width: 24px;
                height: 24px;
                border-radius: 6px;
                border: 2px solid {Colors.BORDER_MEDIUM};
                background-color: {Colors.BG_PRIMARY};
            }}
            QCheckBox::indicator:checked {{
                background-color: {Colors.PRIMARY};
                border-color: {Colors.PRIMARY};
            }}
            QCheckBox::indicator:hover {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        checkbox.stateChanged.connect(
            lambda state, did=doc_id: self.on_plan_doc_checked(did, state == Qt.Checked)
        )
        layout.addWidget(checkbox)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(6)
        
        name_label = QLabel(doc["name"])
        name_label.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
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
                font-size: 13px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
            }}
        """)
        notes_label.setWordWrap(True)
        info_layout.addWidget(notes_label)
        
        layout.addLayout(info_layout, 1)
        
        if is_completed:
            status_label = QLabel("✓ 已完成")
            status_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 13px;
                    font-weight: 600;
                    color: {Colors.PRIMARY};
                    background: transparent;
                    padding: 6px 14px;
                    background-color: {Colors.PRIMARY}15;
                    border-radius: 8px;
                }}
            """)
            layout.addWidget(status_label)
        
        return frame
        
    def create_timeline_tab(self, visa_info, plan):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 24, 0, 0)
        layout.setSpacing(0)
        
        timeline = visa_info.get("timeline", [])
        travel_info = plan.get("travel_info", {})
        
        submit_date_str = travel_info.get("submit_date")
        try:
            if submit_date_str:
                submit_date = datetime.strptime(submit_date_str, "%Y-%m-%d")
            else:
                submit_date = datetime.now()
        except:
            submit_date = datetime.now()
        
        for i, item in enumerate(timeline):
            step_frame = self.create_timeline_step(item, i, len(timeline), submit_date)
            layout.addWidget(step_frame)
        
        layout.addStretch()
        
        return widget
        
    def create_timeline_step(self, item, index, total, submit_date):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: transparent;
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(0, 20, 0, 20)
        layout.setSpacing(24)
        
        dot_container = QVBoxLayout()
        dot_container.setSpacing(0)
        
        dot = QLabel()
        dot.setFixedSize(24, 24)
        dot.setAlignment(Qt.AlignCenter)
        
        date_offset = item.get("date_offset", 0)
        step_date = submit_date + timedelta(days=date_offset)
        
        days_since_submit = (datetime.now() - submit_date).days
        is_past = date_offset < days_since_submit - 3
        is_current = days_since_submit - 3 <= date_offset <= days_since_submit + 2
        
        if is_past:
            dot.setStyleSheet(f"""
                QLabel {{
                    background-color: {Colors.SUCCESS};
                    border-radius: 12px;
                    border: none;
                    color: {Colors.TEXT_LIGHT};
                    font-weight: 700;
                }}
            """)
            dot.setText("✓")
        elif is_current:
            dot.setStyleSheet(f"""
                QLabel {{
                    background-color: {Colors.PRIMARY};
                    border-radius: 12px;
                    border: 3px solid {Colors.PRIMARY + "30"};
                }}
            """)
        else:
            dot.setStyleSheet(f"""
                QLabel {{
                    background-color: {Colors.BG_PRIMARY};
                    border-radius: 12px;
                    border: 2px solid {Colors.BORDER_MEDIUM};
                }}
            """)
        
        dot_container.addWidget(dot)
        
        if index < total - 1:
            line = QFrame()
            line.setFrameShape(QFrame.VLine)
            line.setFixedHeight(50)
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
                border-radius: 16px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(20, 18, 20, 18)
        content_layout.setSpacing(10)
        
        header_layout = QHBoxLayout()
        
        title_label = QLabel(item["title"])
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
        
        date_str = step_date.strftime("%m月%d日")
        date_label = QLabel(date_str)
        date_label.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                font-weight: 600;
                color: {Colors.PRIMARY if is_current else Colors.TEXT_MUTED};
                background: transparent;
                padding: 6px 14px;
                background-color: {Colors.PRIMARY + "15" if is_current else Colors.BG_SECONDARY};
                border-radius: 8px;
            }}
        """)
        header_layout.addWidget(date_label)
        
        content_layout.addLayout(header_layout)
        
        desc_label = QLabel(item["description"])
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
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
        layout.setContentsMargins(0, 24, 0, 0)
        layout.setSpacing(20)
        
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
                background-color: {Colors.PRIMARY};
                border-radius: 16px;
            }}
        """)
        
        summary_layout = QHBoxLayout(summary_frame)
        summary_layout.setContentsMargins(28, 24, 28, 24)
        
        total_label = QLabel("预估总费用")
        total_label.setStyleSheet(f"""
            QLabel {{
                font-size: 18px;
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
                font-size: 36px;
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
                    border-radius: 16px;
                    border: 1px solid {Colors.BORDER_LIGHT};
                }}
            """)
            
            category_layout = QVBoxLayout(category_frame)
            category_layout.setContentsMargins(24, 20, 24, 20)
            category_layout.setSpacing(16)
            
            category_total = sum(c["amount"] for c in category_costs)
            
            header_layout = QHBoxLayout()
            category_title = QLabel(category)
            category_title.setStyleSheet(f"""
                QLabel {{
                    font-size: 16px;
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
                    font-size: 16px;
                    font-weight: 700;
                    color: {Colors.PRIMARY};
                    background: transparent;
                }}
            """)
            header_layout.addWidget(category_amount)
            
            category_layout.addLayout(header_layout)
            
            for i, cost in enumerate(category_costs):
                cost_item = self.create_cost_item(cost)
                category_layout.addWidget(cost_item)
                
                if i < len(category_costs) - 1:
                    separator = QFrame()
                    separator.setFrameShape(QFrame.HLine)
                    separator.setStyleSheet(f"""
                        QFrame {{
                            background-color: {Colors.BORDER_LIGHT};
                            height: 1px;
                        }}
                    """)
                    category_layout.addWidget(separator)
            
            layout.addWidget(category_frame)
        
        layout.addStretch()
        
        return widget
        
    def create_cost_item(self, cost):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: transparent;
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(4)
        
        name_label = QLabel(cost["name"])
        name_label.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        info_layout.addWidget(name_label)
        
        desc_label = QLabel(cost["description"])
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
            }}
        """)
        info_layout.addWidget(desc_label)
        
        layout.addLayout(info_layout, 1)
        
        amount = cost["amount"]
        
        if amount == 0:
            amount_label = QLabel("免费")
            amount_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 15px;
                    font-weight: 600;
                    color: {Colors.SUCCESS};
                    background: transparent;
                }}
            """)
        else:
            amount_label = QLabel(f"¥ {amount:,.0f}")
            amount_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 18px;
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
        layout.setContentsMargins(0, 24, 0, 0)
        layout.setSpacing(20)
        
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
                border-radius: 16px;
                border: 1px solid {config['bg_color']};
            }}
        """)
        
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(16)
        
        header_layout = QHBoxLayout()
        
        icon_label = QLabel(config["icon"])
        icon_label.setStyleSheet(f"""
            QLabel {{
                font-size: 24px;
                background: transparent;
            }}
        """)
        header_layout.addWidget(icon_label)
        
        title_label = QLabel(risk["title"])
        title_label.setStyleSheet(f"""
            QLabel {{
                font-size: 18px;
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
                font-size: 13px;
                font-weight: 700;
                color: {config['color']};
                background-color: {config['bg_color']};
                padding: 6px 16px;
                border-radius: 8px;
            }}
        """)
        header_layout.addWidget(level_label)
        
        layout.addLayout(header_layout)
        
        desc_label = QLabel(risk["description"])
        desc_label.setStyleSheet(f"""
            QLabel {{
                font-size: 15px;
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
                border-radius: 12px;
            }}
        """)
        
        mitigation_layout = QHBoxLayout(mitigation_frame)
        mitigation_layout.setContentsMargins(16, 14, 16, 14)
        mitigation_layout.setSpacing(12)
        
        bulb_label = QLabel("💡")
        bulb_label.setStyleSheet(f"""
            QLabel {{
                font-size: 20px;
                background: transparent;
            }}
        """)
        mitigation_layout.addWidget(bulb_label)
        
        mitigation_text = QLabel(f"<b>应对建议：</b>{risk['mitigation']}")
        mitigation_text.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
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
        
    def on_plan_clicked(self, plan_id):
        self.show_plan_detail(plan_id)
        
    def on_plan_doc_checked(self, doc_id, is_checked):
        if not self.current_plan_id:
            return
            
        status = "completed" if is_checked else "pending"
        update_plan_document_progress(self.current_plan_id, doc_id, status)
        
        self.show_plan_detail(self.current_plan_id)
        
    def on_delete_plan(self, plan_id):
        msg_box = QMessageBox(self)
        msg_box.setWindowTitle("确认删除")
        msg_box.setText("确定要删除这个旅行计划吗？")
        msg_box.setInformativeText("删除后无法恢复，材料进度也会一起删除。")
        msg_box.setIcon(QMessageBox.Question)
        
        delete_btn = msg_box.addButton("删除", QMessageBox.DestructiveRole)
        cancel_btn = msg_box.addButton("取消", QMessageBox.RejectRole)
        
        msg_box.setDefaultButton(cancel_btn)
        msg_box.exec_()
        
        if msg_box.clickedButton() == delete_btn:
            delete_travel_plan(plan_id)
            
            if self.current_plan_id == plan_id:
                self.current_plan_id = None
                self.show_list()
            else:
                self.refresh_plan_list()
            
    def on_export_plan(self, plan_id):
        plan = get_travel_plan(plan_id)
        if not plan:
            return
            
        country_info = get_country_info(plan["country"])
        visa_info = get_visa_type_info(plan["country"], plan["visa_type"])
        
        if not country_info or not visa_info:
            return
            
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "导出清单",
            f"{country_info['name']}_{visa_info['name']}_签证清单.txt",
            "文本文件 (*.txt);;所有文件 (*)"
        )
        
        if not file_path:
            return
            
        progress = get_plan_document_progress(plan_id)
        
        content = []
        content.append("=" * 60)
        content.append(f"{country_info['flag']} {country_info['name']} - {visa_info['name']}")
        content.append("=" * 60)
        content.append("")
        
        travel_info = plan.get("travel_info", {})
        content.append("【基本信息】")
        content.append(f"  申请人: {travel_info.get('applicant_name', '未填写')}")
        content.append(f"  出发日期: {travel_info.get('departure_date', '未填写')}")
        content.append(f"  返回日期: {travel_info.get('return_date', '未填写')}")
        content.append(f"  出行人数: {travel_info.get('traveler_count', 1)} 人")
        content.append(f"  出行类型: {travel_info.get('travel_type', '个人旅游')}")
        content.append("")
        
        docs = plan.get("documents", [])
        completed = sum(1 for d in docs if d["id"] in progress and progress[d["id"]].get("status") == "completed")
        content.append(f"【材料清单】({completed}/{len(docs)} 已完成)")
        content.append("-" * 60)
        
        categories = {}
        for doc in docs:
            cat = doc.get("category", "其他材料")
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(doc)
        
        for cat, cat_docs in categories.items():
            content.append(f"\n  ▶ {cat}")
            for doc in cat_docs:
                is_done = doc["id"] in progress and progress[doc["id"]].get("status") == "completed"
                status = "✓" if is_done else "○"
                content.append(f"    [{status}] {doc['name']}")
                content.append(f"        {doc['notes']}")
        
        content.append("\n" + "=" * 60)
        content.append("签证办理规划助手 - 自动生成")
        content.append("=" * 60)
        
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("\n".join(content))
                
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle("导出成功")
            msg_box.setText(f"清单已保存至:\n{file_path}")
            msg_box.setIcon(QMessageBox.Information)
            msg_box.exec_()
        except Exception as e:
            msg_box = QMessageBox(self)
            msg_box.setWindowTitle("导出失败")
            msg_box.setText(f"保存文件时出错: {str(e)}")
            msg_box.setIcon(QMessageBox.Warning)
            msg_box.exec_()
            
    def on_back_clicked(self):
        self.back_requested.emit()
        
    def show_list(self):
        self.current_plan_id = None
        self.refresh_plan_list()
        self.stacked_widget.setCurrentWidget(self.list_page)
