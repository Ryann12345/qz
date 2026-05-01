class Colors:
    PRIMARY = "#2563EB"
    PRIMARY_LIGHT = "#3B82F6"
    PRIMARY_DARK = "#1D4ED8"
    SECONDARY = "#64748B"
    SUCCESS = "#10B981"
    WARNING = "#F59E0B"
    DANGER = "#EF4444"
    INFO = "#3B82F6"
    
    BG_PRIMARY = "#FFFFFF"
    BG_SECONDARY = "#F8FAFC"
    BG_TERTIARY = "#F1F5F9"
    BG_CARD = "#FFFFFF"
    
    TEXT_PRIMARY = "#1E293B"
    TEXT_SECONDARY = "#475569"
    TEXT_MUTED = "#94A3B8"
    TEXT_LIGHT = "#FFFFFF"
    
    BORDER_LIGHT = "#E2E8F0"
    BORDER_MEDIUM = "#CBD5E1"
    BORDER_DARK = "#94A3B8"
    
    SHADOW = "rgba(0, 0, 0, 0.08)"
    SHADOW_HOVER = "rgba(0, 0, 0, 0.12)"


def get_main_stylesheet():
    return f"""
    QMainWindow {{
        background-color: {Colors.BG_SECONDARY};
    }}
    
    QWidget {{
        font-family: "Inter", "Microsoft YaHei UI", "Segoe UI", sans-serif;
        font-size: 13px;
        color: {Colors.TEXT_PRIMARY};
    }}
    
    QScrollBar:vertical {{
        background-color: {Colors.BG_SECONDARY};
        width: 10px;
        border-radius: 5px;
        margin: 0px;
        padding: 2px;
    }}
    
    QScrollBar::handle:vertical {{
        background-color: {Colors.BORDER_MEDIUM};
        border-radius: 5px;
        min-height: 40px;
        margin: 2px;
    }}
    
    QScrollBar::handle:vertical:hover {{
        background-color: {Colors.PRIMARY};
    }}
    
    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
    }}
    
    QScrollBar:horizontal {{
        background-color: {Colors.BG_SECONDARY};
        height: 8px;
        border-radius: 4px;
        margin: 0px;
    }}
    
    QScrollBar::handle:horizontal {{
        background-color: {Colors.BORDER_MEDIUM};
        border-radius: 4px;
        min-width: 30px;
        margin: 2px;
    }}
    
    QScrollBar::handle:horizontal:hover {{
        background-color: {Colors.BORDER_DARK};
    }}
    
    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
        width: 0px;
    }}
    
    QPushButton {{
        background-color: {Colors.PRIMARY};
        color: {Colors.TEXT_LIGHT};
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        font-size: 14px;
    }}
    
    QPushButton:hover {{
        background-color: {Colors.PRIMARY_LIGHT};
    }}
    
    QPushButton:pressed {{
        background-color: {Colors.PRIMARY_DARK};
    }}
    
    QPushButton:disabled {{
        background-color: {Colors.BG_TERTIARY};
        color: {Colors.TEXT_MUTED};
    }}
    
    QLineEdit {{
        background-color: {Colors.BG_PRIMARY};
        border: 2px solid {Colors.BORDER_LIGHT};
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 14px;
    }}
    
    QLineEdit:focus {{
        border-color: {Colors.PRIMARY};
    }}
    
    QLineEdit:hover {{
        border-color: {Colors.BORDER_MEDIUM};
    }}
    
    QComboBox {{
        background-color: {Colors.BG_PRIMARY};
        border: 2px solid {Colors.BORDER_LIGHT};
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 14px;
        min-width: 120px;
    }}
    
    QComboBox:focus {{
        border-color: {Colors.PRIMARY};
    }}
    
    QComboBox:hover {{
        border-color: {Colors.BORDER_MEDIUM};
    }}
    
    QComboBox::drop-down {{
        border: none;
        padding-right: 10px;
    }}
    
    QComboBox QAbstractItemView {{
        background-color: {Colors.BG_PRIMARY};
        border: 1px solid {Colors.BORDER_LIGHT};
        border-radius: 8px;
        selection-background-color: {Colors.BG_TERTIARY};
        selection-color: {Colors.TEXT_PRIMARY};
        padding: 5px;
    }}
    
    QTabWidget::pane {{
        border: none;
        background-color: transparent;
    }}
    
    QTabBar::tab {{
        background-color: transparent;
        color: {Colors.TEXT_SECONDARY};
        border: none;
        padding: 12px 24px;
        font-weight: 500;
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
    
    QCheckBox {{
        spacing: 10px;
    }}
    
    QCheckBox::indicator {{
        width: 20px;
        height: 20px;
        border-radius: 4px;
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
    
    QDateEdit {{
        background-color: {Colors.BG_PRIMARY};
        border: 2px solid {Colors.BORDER_LIGHT};
        border-radius: 8px;
        padding: 10px 14px;
        font-size: 14px;
        min-width: 150px;
    }}
    
    QDateEdit:focus {{
        border-color: {Colors.PRIMARY};
    }}
    
    QSpinBox, QDoubleSpinBox {{
        background-color: {Colors.BG_PRIMARY};
        border: 2px solid {Colors.BORDER_LIGHT};
        border-radius: 8px;
        padding: 8px 12px;
        font-size: 14px;
    }}
    
    QSpinBox:focus, QDoubleSpinBox:focus {{
        border-color: {Colors.PRIMARY};
    }}
    
    QGroupBox {{
        font-weight: 600;
        font-size: 14px;
        color: {Colors.TEXT_PRIMARY};
        border: 2px solid {Colors.BORDER_LIGHT};
        border-radius: 12px;
        padding: 15px;
        padding-top: 25px;
        margin-top: 10px;
    }}
    
    QGroupBox::title {{
        subcontrol-origin: margin;
        left: 15px;
        top: 8px;
        padding: 0 8px;
        background-color: {Colors.BG_SECONDARY};
    }}
    """


def get_card_stylesheet():
    return f"""
    QWidget {{
        background-color: {Colors.BG_CARD};
        border-radius: 12px;
        border: 1px solid {Colors.BORDER_LIGHT};
    }}
    """


def get_secondary_button_stylesheet():
    return f"""
    QPushButton {{
        background-color: {Colors.BG_TERTIARY};
        color: {Colors.TEXT_PRIMARY};
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 500;
        font-size: 14px;
    }}
    
    QPushButton:hover {{
        background-color: {Colors.BORDER_LIGHT};
    }}
    
    QPushButton:pressed {{
        background-color: {Colors.BORDER_MEDIUM};
    }}
    """


def get_success_button_stylesheet():
    return f"""
    QPushButton {{
        background-color: {Colors.SUCCESS};
        color: {Colors.TEXT_LIGHT};
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        font-size: 14px;
    }}
    
    QPushButton:hover {{
        background-color: #059669;
    }}
    """


def get_danger_button_stylesheet():
    return f"""
    QPushButton {{
        background-color: {Colors.DANGER};
        color: {Colors.TEXT_LIGHT};
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        font-size: 14px;
    }}
    
    QPushButton:hover {{
        background-color: #DC2626;
    }}
    """


def get_tag_stylesheet(color="primary"):
    color_map = {
        "primary": (Colors.PRIMARY, "#DBEAFE"),
        "success": (Colors.SUCCESS, "#D1FAE5"),
        "warning": (Colors.WARNING, "#FEF3C7"),
        "danger": (Colors.DANGER, "#FEE2E2"),
        "info": (Colors.INFO, "#DBEAFE"),
    }
    
    text_color, bg_color = color_map.get(color, color_map["primary"])
    
    return f"""
    QLabel {{
        background-color: {bg_color};
        color: {text_color};
        border-radius: 4px;
        padding: 4px 10px;
        font-size: 12px;
        font-weight: 600;
    }}
    """