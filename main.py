import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFontDatabase, QFont
from ui.main_window import MainWindow
from data.mock_data import initialize_data
from utils.storage import load_all_data

def load_fonts():
    font_paths = [
        "fonts/Inter-Regular.ttf",
        "fonts/Inter-Medium.ttf",
        "fonts/Inter-SemiBold.ttf",
        "fonts/Inter-Bold.ttf"
    ]
    
    for font_path in font_paths:
        try:
            QFontDatabase.addApplicationFont(font_path)
        except:
            pass

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    load_fonts()
    
    font = QFont("Inter", 9)
    app.setFont(font)
    
    initialize_data()
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()