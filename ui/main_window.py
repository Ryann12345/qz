from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, 
    QSplitter, QStatusBar, QLabel, QFrame, QStackedWidget,
    QPushButton
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QCursor

from .styles import Colors, get_main_stylesheet
from .left_panel import LeftPanel
from .right_panel import RightPanel
from .travel_plan_center import TravelPlanCenter
from .travel_plan_dialog import TravelPlanDialog
from .success_dialog import SuccessDialog
from data.mock_data import COUNTRIES, get_country_info, get_visa_type_info
from utils.storage import (
    load_all_data, is_favorite, add_favorite, remove_favorite,
    get_document_progress, update_document_progress, generate_checklist
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("签证办理规划助手")
        self.setMinimumSize(1400, 900)
        self.resize(1600, 1000)
        
        self.current_country = None
        self.current_visa_type = None
        self.user_data = load_all_data()
        self.current_view = "browse"
        
        self.setup_ui()
        self.setup_connections()
        
    def setup_ui(self):
        self.setStyleSheet(get_main_stylesheet())
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        header = self.create_header()
        main_layout.addWidget(header)
        
        content_splitter = QSplitter(Qt.Horizontal)
        content_splitter.setChildrenCollapsible(False)
        
        self.left_panel = LeftPanel()
        content_splitter.addWidget(self.left_panel)
        
        self.right_stack = QStackedWidget()
        
        self.right_panel = RightPanel()
        self.right_stack.addWidget(self.right_panel)
        
        self.plan_center = TravelPlanCenter()
        self.right_stack.addWidget(self.plan_center)
        
        content_splitter.addWidget(self.right_stack)
        
        content_splitter.setSizes([420, 980])
        
        main_layout.addWidget(content_splitter)
        
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("就绪 - 选择国家和签证类型开始规划")
        
    def create_header(self):
        header = QFrame()
        header.setFixedHeight(70)
        header.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-bottom: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        layout = QHBoxLayout(header)
        layout.setContentsMargins(30, 0, 30, 0)
        
        title_layout = QVBoxLayout()
        
        title = QLabel("✈️ 签证办理规划助手")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 22px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        
        subtitle = QLabel("智能规划您的签证申请流程")
        subtitle.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                color: {Colors.TEXT_SECONDARY};
                background: transparent;
            }}
        """)
        
        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        
        layout.addLayout(title_layout)
        layout.addStretch()
        
        self.view_buttons_layout = QHBoxLayout()
        self.view_buttons_layout.setSpacing(8)
        
        self.browse_btn = QPushButton("🔍 浏览签证")
        self.browse_btn.setCursor(Qt.PointingHandCursor)
        self.browse_btn.setMinimumHeight(40)
        self.browse_btn.setCheckable(True)
        self.browse_btn.setChecked(True)
        
        self.plans_btn = QPushButton("📋 我的计划")
        self.plans_btn.setCursor(Qt.PointingHandCursor)
        self.plans_btn.setMinimumHeight(40)
        self.plans_btn.setCheckable(True)
        
        self.update_view_buttons_style()
        
        self.browse_btn.clicked.connect(self.switch_to_browse_view)
        self.plans_btn.clicked.connect(self.switch_to_plans_view)
        
        self.view_buttons_layout.addWidget(self.browse_btn)
        self.view_buttons_layout.addWidget(self.plans_btn)
        
        layout.addLayout(self.view_buttons_layout)
        
        return header
        
    def update_view_buttons_style(self):
        active_style = f"""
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
        """
        
        inactive_style = f"""
            QPushButton {{
                background-color: {Colors.BG_SECONDARY};
                color: {Colors.TEXT_SECONDARY};
                border: none;
                border-radius: 10px;
                padding: 10px 20px;
                font-weight: 500;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BG_TERTIARY};
            }}
        """
        
        if self.current_view == "browse":
            self.browse_btn.setStyleSheet(active_style)
            self.plans_btn.setStyleSheet(inactive_style)
        else:
            self.browse_btn.setStyleSheet(inactive_style)
            self.plans_btn.setStyleSheet(active_style)
        
    def setup_connections(self):
        self.left_panel.country_selected.connect(self.on_country_selected)
        self.left_panel.visa_type_selected.connect(self.on_visa_type_selected)
        self.left_panel.favorite_selected.connect(self.on_favorite_selected)
        self.left_panel.create_plan_requested.connect(self.on_create_plan)
        
        self.right_panel.document_checked.connect(self.on_document_checked)
        self.right_panel.favorite_toggled.connect(self.on_favorite_toggled)
        
        self.plan_center.back_requested.connect(self.on_plan_center_back)
        
    def on_country_selected(self, country_code):
        self.current_country = country_code
        self.current_visa_type = None
        self.update_right_panel()
        
    def on_visa_type_selected(self, country_code, visa_type_code):
        self.current_country = country_code
        self.current_visa_type = visa_type_code
        self.update_right_panel()
        self.update_status_bar()
        
    def on_favorite_selected(self, country_code, visa_type_code):
        self.current_country = country_code
        self.current_visa_type = visa_type_code
        self.left_panel.select_country(country_code)
        self.update_right_panel()
        self.update_status_bar()
        
    def on_create_plan(self):
        if not self.current_country or not self.current_visa_type:
            self.status_bar.showMessage("请先选择国家和签证类型")
            return
            
        country_info = get_country_info(self.current_country)
        visa_info = get_visa_type_info(self.current_country, self.current_visa_type)
        
        dialog = TravelPlanDialog(
            self.current_country, self.current_visa_type,
            country_info, visa_info, self
        )
        
        if dialog.exec_():
            travel_info = dialog.get_travel_info()
            plan_id = f"{self.current_country}_{self.current_visa_type}_{travel_info['departure_date'].replace('-', '')}"
            
            checklist = generate_checklist(
                plan_id, self.current_country, self.current_visa_type, travel_info
            )
            
            if checklist:
                self.status_bar.showMessage(f"已生成旅行计划: {plan_id}")
                self.update_right_panel()
                
                success_dialog = SuccessDialog(
                    country_info["name"],
                    visa_info["name"],
                    travel_info,
                    checklist,
                    self
                )
                success_dialog.exec_()
                
    def update_right_panel(self):
        if self.current_country and self.current_visa_type:
            country_info = get_country_info(self.current_country)
            visa_info = get_visa_type_info(self.current_country, self.current_visa_type)
            
            if country_info and visa_info:
                doc_progress = get_document_progress(self.current_country, self.current_visa_type)
                is_fav = is_favorite(self.current_country, self.current_visa_type)
                
                self.right_panel.update_content(
                    self.current_country, self.current_visa_type,
                    country_info, visa_info, doc_progress, is_fav
                )
        else:
            self.right_panel.show_placeholder()
            
    def on_document_checked(self, doc_id, is_checked):
        if self.current_country and self.current_visa_type:
            status = "completed" if is_checked else "pending"
            update_document_progress(self.current_country, self.current_visa_type, doc_id, status)
            self.update_status_bar()
            self.update_right_panel()
            
    def on_favorite_toggled(self, country_code, visa_type_code, is_favorite_flag):
        if is_favorite_flag:
            add_favorite(country_code, visa_type_code)
            self.status_bar.showMessage("已添加到收藏")
        else:
            remove_favorite(country_code, visa_type_code)
            self.status_bar.showMessage("已从收藏移除")
        
        self.left_panel.refresh_favorites()
        
    def update_status_bar(self):
        if self.current_view == "plans":
            self.status_bar.showMessage("旅行计划中心 - 管理您的所有签证申请计划")
            return
            
        if self.current_country and self.current_visa_type:
            country_info = get_country_info(self.current_country)
            visa_info = get_visa_type_info(self.current_country, self.current_visa_type)
            
            if country_info and visa_info:
                docs = visa_info.get("required_documents", [])
                doc_progress = get_document_progress(self.current_country, self.current_visa_type)
                
                completed = 0
                for doc in docs:
                    doc_id = doc["id"]
                    if doc_id in doc_progress and doc_progress[doc_id]["status"] == "completed":
                        completed += 1
                
                msg = f"当前: {country_info['name']} - {visa_info['name']} | 材料进度: {completed}/{len(docs)}"
                self.status_bar.showMessage(msg)
                
    def switch_to_browse_view(self):
        self.current_view = "browse"
        self.update_view_buttons_style()
        self.right_stack.setCurrentWidget(self.right_panel)
        self.update_right_panel()
        self.update_status_bar()
        
    def switch_to_plans_view(self):
        self.current_view = "plans"
        self.update_view_buttons_style()
        self.right_stack.setCurrentWidget(self.plan_center)
        self.plan_center.refresh_plan_list()
        self.update_status_bar()
        
    def on_plan_center_back(self):
        self.switch_to_browse_view()