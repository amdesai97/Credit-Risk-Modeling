''' Import source dependencies '''
import sys
from gui import window
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget
from PyQt6.QtCore import Qt
''' Import source dependencies '''

''' '''

if __name__ == '__main__':
    
    app = QApplication(sys.argv)
    window = window.MainWindow()
    window.show()
    sys.exit(app.exec())