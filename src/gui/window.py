''' Import source dependencies '''
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget
from PyQt6.QtCore import Qt
''' Import source dependencies '''



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Blank PyQt6 Window")
        self.setGeometry(100, 100, 800, 600)
        
        # Create a central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
