import sys
from PySide6.QtWidgets import QApplication
from gui import WinMain   

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = WinMain()
    win.show()
    sys.exit(app.exec()) #главный цикл событий (event loop) Qt
