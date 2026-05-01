from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QDateEdit, QSpinBox, QComboBox, QFrame,
    QScrollArea, QWidget, QCheckBox, QGroupBox, QTextEdit,
    QButtonGroup, QRadioButton, QGridLayout, QMessageBox
)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont, QCursor, QIntValidator

from .styles import Colors


class TravelPlanDialog(QDialog):
    def __init__(self, country_code, visa_type_code, country_info, visa_info, parent=None):
        super().__init__(parent)
        self.country_code = country_code
        self.visa_type_code = visa_type_code
        self.country_info = country_info
        self.visa_info = visa_info
        
        self.setWindowTitle("创建旅行计划")
        self.setMinimumSize(600, 750)
        self.setModal(True)
        
        self.setup_ui()
        self.setup_connections()
        
    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        header = self.create_header()
        main_layout.addWidget(header)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setStyleSheet(f"""
            QScrollArea {{
                border: none;
                background-color: {Colors.BG_SECONDARY};
            }}
            QScrollBar:vertical {{
                background-color: {Colors.BG_SECONDARY};
                width: 8px;
                border-radius: 4px;
            }}
            QScrollBar::handle:vertical {{
                background-color: {Colors.BORDER_MEDIUM};
                border-radius: 4px;
                min-height: 30px;
                margin: 2px;
            }}
            QScrollBar::handle:vertical:hover {{
                background-color: {Colors.BORDER_DARK};
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
        """)
        
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(30, 20, 30, 20)
        content_layout.setSpacing(20)
        
        basic_info_group = self.create_basic_info_group()
        content_layout.addWidget(basic_info_group)
        
        travel_dates_group = self.create_travel_dates_group()
        content_layout.addWidget(travel_dates_group)
        
        travelers_group = self.create_travelers_group()
        content_layout.addWidget(travelers_group)
        
        notes_group = self.create_notes_group()
        content_layout.addWidget(notes_group)
        
        self.error_label = QLabel("")
        self.error_label.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                color: {Colors.DANGER};
                background-color: {Colors.DANGER}15;
                padding: 10px 14px;
                border-radius: 8px;
                border: 1px solid {Colors.DANGER}40;
            }}
        """)
        self.error_label.setVisible(False)
        self.error_label.setWordWrap(True)
        content_layout.addWidget(self.error_label)
        
        content_layout.addStretch()
        
        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)
        
        footer = self.create_footer()
        main_layout.addWidget(footer)
        
    def setup_connections(self):
        self.departure_date.dateChanged.connect(self.on_departure_date_changed)
        
    def create_header(self):
        frame = QFrame()
        frame.setFixedHeight(80)
        frame.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.PRIMARY_LIGHT});
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(16)
        
        flag_label = QLabel(self.country_info["flag"])
        flag_label.setStyleSheet(f"""
            QLabel {{
                font-size: 36px;
                background: transparent;
            }}
        """)
        layout.addWidget(flag_label)
        
        info_layout = QVBoxLayout()
        info_layout.setSpacing(4)
        
        title = QLabel(f"{self.country_info['name']} - {self.visa_info['name']}")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 18px;
                font-weight: 700;
                color: {Colors.TEXT_LIGHT};
                background: transparent;
            }}
        """)
        info_layout.addWidget(title)
        
        subtitle = QLabel("填写您的旅行信息，生成专属申请清单")
        subtitle.setStyleSheet(f"""
            QLabel {{
                font-size: 13px;
                color: rgba(255, 255, 255, 0.85);
                background: transparent;
            }}
        """)
        info_layout.addWidget(subtitle)
        
        layout.addLayout(info_layout)
        layout.addStretch()
        
        close_btn = QPushButton("✕")
        close_btn.setCursor(QCursor(Qt.PointingHandCursor))
        close_btn.setFixedSize(36, 36)
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: rgba(255, 255, 255, 0.15);
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 18px;
                font-size: 16px;
                font-weight: 700;
            }}
            QPushButton:hover {{
                background-color: rgba(255, 255, 255, 0.25);
            }}
        """)
        close_btn.clicked.connect(self.reject)
        layout.addWidget(close_btn)
        
        return frame
        
    def create_basic_info_group(self):
        group = QGroupBox("📋 基本信息")
        group.setStyleSheet(f"""
            QGroupBox {{
                font-weight: 700;
                font-size: 15px;
                color: {Colors.TEXT_PRIMARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 12px;
                padding: 20px;
                padding-top: 30px;
                margin-top: 10px;
                background-color: {Colors.BG_PRIMARY};
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 15px;
                top: 8px;
                padding: 0 10px;
                background-color: {Colors.BG_PRIMARY};
            }}
        """)
        
        layout = QGridLayout(group)
        layout.setSpacing(20)
        layout.setContentsMargins(10, 10, 10, 10)
        
        row = 0
        
        applicant_label = QLabel("申请人姓名:")
        applicant_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(applicant_label, row, 0)
        
        self.applicant_name_edit = QLineEdit()
        self.applicant_name_edit.setPlaceholderText("请输入申请人姓名")
        self.applicant_name_edit.setMinimumHeight(44)
        self.applicant_name_edit.setStyleSheet(f"""
            QLineEdit {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        layout.addWidget(self.applicant_name_edit, row, 1)
        
        row += 1
        
        passport_label = QLabel("护照号码:")
        passport_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(passport_label, row, 0)
        
        self.passport_edit = QLineEdit()
        self.passport_edit.setPlaceholderText("如: E12345678（可选）")
        self.passport_edit.setMinimumHeight(44)
        self.passport_edit.setStyleSheet(f"""
            QLineEdit {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        layout.addWidget(self.passport_edit, row, 1)
        
        row += 1
        
        contact_label = QLabel("联系电话:")
        contact_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(contact_label, row, 0)
        
        self.contact_edit = QLineEdit()
        self.contact_edit.setPlaceholderText("请输入联系电话（可选）")
        self.contact_edit.setValidator(QIntValidator())
        self.contact_edit.setMinimumHeight(44)
        self.contact_edit.setStyleSheet(f"""
            QLineEdit {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
            }}
            QLineEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        layout.addWidget(self.contact_edit, row, 1)
        
        return group
        
    def create_travel_dates_group(self):
        group = QGroupBox("📅 旅行日期")
        group.setStyleSheet(f"""
            QGroupBox {{
                font-weight: 700;
                font-size: 15px;
                color: {Colors.TEXT_PRIMARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 12px;
                padding: 20px;
                padding-top: 30px;
                margin-top: 10px;
                background-color: {Colors.BG_PRIMARY};
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 15px;
                top: 8px;
                padding: 0 10px;
                background-color: {Colors.BG_PRIMARY};
            }}
        """)
        
        layout = QGridLayout(group)
        layout.setSpacing(20)
        layout.setContentsMargins(10, 10, 10, 10)
        
        today = QDate.currentDate()
        
        departure_label = QLabel("计划出发日期:")
        departure_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(departure_label, 0, 0)
        
        self.departure_date = QDateEdit()
        self.departure_date.setCalendarPopup(True)
        self.departure_date.setDate(today.addDays(30))
        self.departure_date.setMinimumDate(today.addDays(1))
        self.departure_date.setDisplayFormat("yyyy-MM-dd")
        self.departure_date.setMinimumHeight(44)
        self.departure_date.setStyleSheet(f"""
            QDateEdit {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
            }}
            QDateEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
            QCalendarWidget QWidget {{
                background-color: {Colors.BG_PRIMARY};
                color: {Colors.TEXT_PRIMARY};
            }}
            QCalendarWidget QToolButton {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 4px;
                padding: 5px;
                font-weight: 600;
            }}
            QCalendarWidget QToolButton:hover {{
                background-color: {Colors.PRIMARY_LIGHT};
            }}
            QCalendarWidget QMenu {{
                background-color: {Colors.BG_PRIMARY};
                color: {Colors.TEXT_PRIMARY};
            }}
            QCalendarWidget QTableView {{
                selection-background-color: {Colors.PRIMARY};
                selection-color: {Colors.TEXT_LIGHT};
                gridline-color: {Colors.BORDER_LIGHT};
            }}
        """)
        layout.addWidget(self.departure_date, 0, 1)
        
        return_label = QLabel("计划返回日期:")
        return_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(return_label, 1, 0)
        
        self.return_date = QDateEdit()
        self.return_date.setCalendarPopup(True)
        self.return_date.setDate(today.addDays(45))
        self.return_date.setMinimumDate(today.addDays(2))
        self.return_date.setDisplayFormat("yyyy-MM-dd")
        self.return_date.setMinimumHeight(44)
        self.return_date.setStyleSheet(f"""
            QDateEdit {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
            }}
            QDateEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
            QCalendarWidget QWidget {{
                background-color: {Colors.BG_PRIMARY};
                color: {Colors.TEXT_PRIMARY};
            }}
            QCalendarWidget QToolButton {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 4px;
                padding: 5px;
                font-weight: 600;
            }}
            QCalendarWidget QToolButton:hover {{
                background-color: {Colors.PRIMARY_LIGHT};
            }}
            QCalendarWidget QMenu {{
                background-color: {Colors.BG_PRIMARY};
                color: {Colors.TEXT_PRIMARY};
            }}
            QCalendarWidget QTableView {{
                selection-background-color: {Colors.PRIMARY};
                selection-color: {Colors.TEXT_LIGHT};
                gridline-color: {Colors.BORDER_LIGHT};
            }}
        """)
        layout.addWidget(self.return_date, 1, 1)
        
        submit_label = QLabel("期望提交申请日期:")
        submit_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(submit_label, 2, 0)
        
        self.submit_date = QDateEdit()
        self.submit_date.setCalendarPopup(True)
        self.submit_date.setDate(today.addDays(7))
        self.submit_date.setMinimumDate(today)
        self.submit_date.setDisplayFormat("yyyy-MM-dd")
        self.submit_date.setMinimumHeight(44)
        self.submit_date.setStyleSheet(f"""
            QDateEdit {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
            }}
            QDateEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
            QCalendarWidget QWidget {{
                background-color: {Colors.BG_PRIMARY};
                color: {Colors.TEXT_PRIMARY};
            }}
            QCalendarWidget QToolButton {{
                background-color: {Colors.PRIMARY};
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 4px;
                padding: 5px;
                font-weight: 600;
            }}
            QCalendarWidget QToolButton:hover {{
                background-color: {Colors.PRIMARY_LIGHT};
            }}
            QCalendarWidget QMenu {{
                background-color: {Colors.BG_PRIMARY};
                color: {Colors.TEXT_PRIMARY};
            }}
            QCalendarWidget QTableView {{
                selection-background-color: {Colors.PRIMARY};
                selection-color: {Colors.TEXT_LIGHT};
                gridline-color: {Colors.BORDER_LIGHT};
            }}
        """)
        layout.addWidget(self.submit_date, 2, 1)
        
        return group
        
    def create_travelers_group(self):
        group = QGroupBox("👥 出行人员")
        group.setStyleSheet(f"""
            QGroupBox {{
                font-weight: 700;
                font-size: 15px;
                color: {Colors.TEXT_PRIMARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 12px;
                padding: 20px;
                padding-top: 30px;
                margin-top: 10px;
                background-color: {Colors.BG_PRIMARY};
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 15px;
                top: 8px;
                padding: 0 10px;
                background-color: {Colors.BG_PRIMARY};
            }}
        """)
        
        layout = QVBoxLayout(group)
        layout.setSpacing(15)
        
        count_layout = QHBoxLayout()
        
        count_label = QLabel("出行人数:")
        count_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        count_layout.addWidget(count_label)
        
        self.traveler_count = QSpinBox()
        self.traveler_count.setMinimum(1)
        self.traveler_count.setMaximum(20)
        self.traveler_count.setValue(1)
        self.traveler_count.setMinimumHeight(44)
        self.traveler_count.setMinimumWidth(100)
        self.traveler_count.setStyleSheet(f"""
            QSpinBox {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
            }}
            QSpinBox:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        count_layout.addWidget(self.traveler_count)
        count_layout.addStretch()
        
        layout.addLayout(count_layout)
        
        type_layout = QHBoxLayout()
        
        type_label = QLabel("出行类型:")
        type_label.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                font-weight: 600;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        type_layout.addWidget(type_label)
        
        self.travel_type_group = QButtonGroup(self)
        
        personal_radio = QRadioButton("个人旅游")
        personal_radio.setChecked(True)
        personal_radio.setCursor(QCursor(Qt.PointingHandCursor))
        personal_radio.setStyleSheet(f"""
            QRadioButton {{
                font-size: 14px;
                color: {Colors.TEXT_PRIMARY};
                spacing: 8px;
            }}
            QRadioButton::indicator {{
                width: 18px;
                height: 18px;
                border-radius: 9px;
                border: 2px solid {Colors.BORDER_MEDIUM};
            }}
            QRadioButton::indicator:checked {{
                background-color: {Colors.PRIMARY};
                border-color: {Colors.PRIMARY};
            }}
        """)
        self.travel_type_group.addButton(personal_radio)
        type_layout.addWidget(personal_radio)
        
        family_radio = QRadioButton("家庭出游")
        family_radio.setCursor(QCursor(Qt.PointingHandCursor))
        family_radio.setStyleSheet(f"""
            QRadioButton {{
                font-size: 14px;
                color: {Colors.TEXT_PRIMARY};
                spacing: 8px;
            }}
            QRadioButton::indicator {{
                width: 18px;
                height: 18px;
                border-radius: 9px;
                border: 2px solid {Colors.BORDER_MEDIUM};
            }}
            QRadioButton::indicator:checked {{
                background-color: {Colors.PRIMARY};
                border-color: {Colors.PRIMARY};
            }}
        """)
        self.travel_type_group.addButton(family_radio)
        type_layout.addWidget(family_radio)
        
        business_radio = QRadioButton("商务出行")
        business_radio.setCursor(QCursor(Qt.PointingHandCursor))
        business_radio.setStyleSheet(f"""
            QRadioButton {{
                font-size: 14px;
                color: {Colors.TEXT_PRIMARY};
                spacing: 8px;
            }}
            QRadioButton::indicator {{
                width: 18px;
                height: 18px;
                border-radius: 9px;
                border: 2px solid {Colors.BORDER_MEDIUM};
            }}
            QRadioButton::indicator:checked {{
                background-color: {Colors.PRIMARY};
                border-color: {Colors.PRIMARY};
            }}
        """)
        self.travel_type_group.addButton(business_radio)
        type_layout.addWidget(business_radio)
        
        type_layout.addStretch()
        
        layout.addLayout(type_layout)
        
        return group
        
    def create_notes_group(self):
        group = QGroupBox("📝 备注信息")
        group.setStyleSheet(f"""
            QGroupBox {{
                font-weight: 700;
                font-size: 15px;
                color: {Colors.TEXT_PRIMARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 12px;
                padding: 20px;
                padding-top: 30px;
                margin-top: 10px;
                background-color: {Colors.BG_PRIMARY};
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: 15px;
                top: 8px;
                padding: 0 10px;
                background-color: {Colors.BG_PRIMARY};
            }}
        """)
        
        layout = QVBoxLayout(group)
        layout.setSpacing(10)
        
        hint_label = QLabel("添加特殊要求或备注信息（可选）")
        hint_label.setStyleSheet(f"""
            QLabel {{
                font-size: 12px;
                color: {Colors.TEXT_MUTED};
                background: transparent;
            }}
        """)
        layout.addWidget(hint_label)
        
        self.notes_edit = QTextEdit()
        self.notes_edit.setPlaceholderText("例如：有过拒签记录、需要加急办理、同行人信息等...")
        self.notes_edit.setMinimumHeight(100)
        self.notes_edit.setStyleSheet(f"""
            QTextEdit {{
                background-color: {Colors.BG_SECONDARY};
                border: 2px solid {Colors.BORDER_LIGHT};
                border-radius: 8px;
                padding: 12px;
                font-size: 14px;
                color: {Colors.TEXT_PRIMARY};
            }}
            QTextEdit:focus {{
                border-color: {Colors.PRIMARY};
            }}
        """)
        layout.addWidget(self.notes_edit)
        
        return group
        
    def create_footer(self):
        frame = QFrame()
        frame.setFixedHeight(80)
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-top: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(30, 0, 30, 0)
        layout.setSpacing(15)
        
        layout.addStretch()
        
        cancel_btn = QPushButton("取消")
        cancel_btn.setCursor(QCursor(Qt.PointingHandCursor))
        cancel_btn.setMinimumHeight(48)
        cancel_btn.setMinimumWidth(120)
        cancel_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {Colors.BG_SECONDARY};
                color: {Colors.TEXT_PRIMARY};
                border: none;
                border-radius: 10px;
                padding: 12px 24px;
                font-weight: 600;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background-color: {Colors.BG_TERTIARY};
            }}
        """)
        cancel_btn.clicked.connect(self.reject)
        layout.addWidget(cancel_btn)
        
        confirm_btn = QPushButton("生成旅行清单 ✨")
        confirm_btn.setCursor(QCursor(Qt.PointingHandCursor))
        confirm_btn.setMinimumHeight(48)
        confirm_btn.setMinimumWidth(160)
        confirm_btn.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY}, stop:1 {Colors.PRIMARY_LIGHT});
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 10px;
                padding: 12px 24px;
                font-weight: 700;
                font-size: 14px;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.PRIMARY_LIGHT}, stop:1 {Colors.PRIMARY});
            }}
        """)
        confirm_btn.clicked.connect(self.on_confirm)
        layout.addWidget(confirm_btn)
        
        return frame
        
    def on_departure_date_changed(self, new_date):
        min_return_date = new_date.addDays(1)
        current_return = self.return_date.date()
        if current_return < min_return_date:
            self.return_date.setDate(min_return_date)
        self.return_date.setMinimumDate(min_return_date)
        
    def show_error(self, message):
        self.error_label.setText(message)
        self.error_label.setVisible(True)
        
    def hide_error(self):
        self.error_label.setVisible(False)
        
    def validate_dates(self):
        departure = self.departure_date.date()
        return_date = self.return_date.date()
        
        if return_date <= departure:
            self.show_error("❌ 返回日期必须晚于出发日期")
            return False
            
        submit = self.submit_date.date()
        if submit >= departure:
            self.show_error("❌ 提交申请日期必须早于出发日期")
            return False
            
        return True
        
    def get_travel_info(self):
        checked_button = self.travel_type_group.checkedButton()
        travel_type = checked_button.text() if checked_button else "个人旅游"
        
        return {
            "applicant_name": self.applicant_name_edit.text().strip(),
            "passport_number": self.passport_edit.text().strip(),
            "contact_phone": self.contact_edit.text().strip(),
            "departure_date": self.departure_date.date().toString("yyyy-MM-dd"),
            "return_date": self.return_date.date().toString("yyyy-MM-dd"),
            "submit_date": self.submit_date.date().toString("yyyy-MM-dd"),
            "traveler_count": self.traveler_count.value(),
            "travel_type": travel_type,
            "notes": self.notes_edit.toPlainText().strip()
        }
        
    def on_confirm(self):
        self.hide_error()
        
        applicant_name = self.applicant_name_edit.text().strip()
        if not applicant_name:
            self.show_error("❌ 请输入申请人姓名")
            self.applicant_name_edit.setFocus()
            return
            
        if not self.validate_dates():
            return
            
        self.accept()