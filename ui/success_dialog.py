from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QScrollArea, QWidget, QGridLayout
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QCursor

from .styles import Colors


class SuccessDialog(QDialog):
    def __init__(self, country_name, visa_type_name, travel_info, checklist, parent=None):
        super().__init__(parent)
        self.country_name = country_name
        self.visa_type_name = visa_type_name
        self.travel_info = travel_info
        self.checklist = checklist
        
        self.setWindowTitle("旅行清单生成成功")
        self.setMinimumSize(650, 700)
        self.setModal(True)
        
        self.setup_ui()
        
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
        
        summary_frame = self.create_summary_frame()
        content_layout.addWidget(summary_frame)
        
        details_frame = self.create_details_frame()
        content_layout.addWidget(details_frame)
        
        content_layout.addStretch()
        
        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)
        
        footer = self.create_footer()
        main_layout.addWidget(footer)
        
    def create_header(self):
        frame = QFrame()
        frame.setFixedHeight(120)
        frame.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.SUCCESS}, stop:1 #059669);
            }}
        """)
        
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(30, 10, 30, 10)
        layout.setSpacing(8)
        
        close_layout = QHBoxLayout()
        close_layout.addStretch()
        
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
        close_btn.clicked.connect(self.accept)
        close_layout.addWidget(close_btn)
        
        layout.addLayout(close_layout)
        
        icon_label = QLabel("✨")
        icon_label.setStyleSheet(f"""
            QLabel {{
                font-size: 36px;
                background: transparent;
            }}
        """)
        icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_label)
        
        title = QLabel("旅行清单生成成功！")
        title.setStyleSheet(f"""
            QLabel {{
                font-size: 20px;
                font-weight: 800;
                color: {Colors.TEXT_LIGHT};
                background: transparent;
            }}
        """)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        subtitle = QLabel(f"{self.country_name} - {self.visa_type_name}")
        subtitle.setStyleSheet(f"""
            QLabel {{
                font-size: 14px;
                color: rgba(255, 255, 255, 0.9);
                background: transparent;
            }}
        """)
        subtitle.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle)
        
        return frame
        
    def create_summary_frame(self):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 12px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)
        
        header = QLabel("📋 行程摘要")
        header.setStyleSheet(f"""
            QLabel {{
                font-size: 16px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(header)
        
        grid = QGridLayout()
        grid.setSpacing(16)
        
        info_items = [
            ("👤 申请人", self.travel_info.get("applicant_name", "未填写")),
            ("📅 出发日期", self.travel_info.get("departure_date", "-")),
            ("📅 返回日期", self.travel_info.get("return_date", "-")),
            ("📝 提交日期", self.travel_info.get("submit_date", "-")),
            ("👥 出行人数", f"{self.travel_info.get('traveler_count', 1)} 人"),
            ("🎯 出行类型", self.travel_info.get("travel_type", "个人旅游")),
        ]
        
        for i, (label, value) in enumerate(info_items):
            row = i // 2
            col = i % 2
            
            item_frame = QFrame()
            item_layout = QVBoxLayout(item_frame)
            item_layout.setContentsMargins(0, 0, 0, 0)
            item_layout.setSpacing(4)
            
            label_widget = QLabel(label)
            label_widget.setStyleSheet(f"""
                QLabel {{
                    font-size: 12px;
                    color: {Colors.TEXT_MUTED};
                    background: transparent;
                }}
            """)
            item_layout.addWidget(label_widget)
            
            value_widget = QLabel(str(value))
            value_widget.setStyleSheet(f"""
                QLabel {{
                    font-size: 14px;
                    font-weight: 600;
                    color: {Colors.TEXT_PRIMARY};
                    background: transparent;
                }}
            """)
            item_layout.addWidget(value_widget)
            
            grid.addWidget(item_frame, row, col)
        
        layout.addLayout(grid)
        
        docs = self.checklist.get("documents", []) if self.checklist else []
        if docs:
            progress_label = QLabel(f"📄 共需准备 {len(docs)} 项材料")
            progress_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 13px;
                    color: {Colors.TEXT_SECONDARY};
                    background: transparent;
                    padding: 10px;
                    background-color: {Colors.BG_SECONDARY};
                    border-radius: 8px;
                }}
            """)
            layout.addWidget(progress_label)
        
        return frame
        
    def create_details_frame(self):
        frame = QFrame()
        frame.setStyleSheet(f"""
            QFrame {{
                background-color: {Colors.BG_PRIMARY};
                border-radius: 12px;
                border: 1px solid {Colors.BORDER_LIGHT};
            }}
        """)
        
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)
        
        header = QLabel("💡 重要提示")
        header.setStyleSheet(f"""
            QLabel {{
                font-size: 16px;
                font-weight: 700;
                color: {Colors.TEXT_PRIMARY};
                background: transparent;
            }}
        """)
        layout.addWidget(header)
        
        tips = [
            "✓ 清单已自动保存，您可以随时返回查看",
            "✓ 勾选材料后进度会自动保存",
            "✓ 点击收藏按钮可以将此签证方案加入收藏",
            "✓ 在左侧「我的收藏」中可以快速切换不同国家",
        ]
        
        for tip in tips:
            tip_label = QLabel(tip)
            tip_label.setStyleSheet(f"""
                QLabel {{
                    font-size: 14px;
                    color: {Colors.TEXT_SECONDARY};
                    background: transparent;
                    padding: 8px 12px;
                }}
            """)
            layout.addWidget(tip_label)
        
        return frame
        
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
        
        close_btn = QPushButton("确定")
        close_btn.setCursor(QCursor(Qt.PointingHandCursor))
        close_btn.setMinimumHeight(48)
        close_btn.setMinimumWidth(140)
        close_btn.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {Colors.SUCCESS}, stop:1 #059669);
                color: {Colors.TEXT_LIGHT};
                border: none;
                border-radius: 10px;
                padding: 12px 24px;
                font-weight: 700;
                font-size: 15px;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #059669, stop:1 {Colors.SUCCESS});
            }}
        """)
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)
        
        return frame