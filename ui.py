# Jarvis with the glowing window. Needs PyQt5:  pip install PyQt5     Esc closes it.
import sys
import threading
from pathlib import Path
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QMovie
from PyQt5.QtWidgets import QApplication, QGraphicsDropShadowEffect, QLabel, QVBoxLayout, QWidget
from jarvis import main

ORB = Path(__file__).resolve().parent / "cbe227_fb70e39e9dd94e30bbe30c48b2367dd8~mv2.gif"


class JarvisUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Jarvis UI")
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlag(Qt.FramelessWindowHint)
        orb = QLabel(self)
        self.movie = QMovie(str(ORB))
        orb.setMovie(self.movie)
        orb.setFixedSize(720, 220)
        orb.setAlignment(Qt.AlignCenter)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        orb.setGraphicsEffect(shadow)
        self.movie.start()
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.addWidget(orb, alignment=Qt.AlignCenter)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = JarvisUI()
    window.showFullScreen()
    threading.Thread(target=main, daemon=True).start()      # the window must stay in the first thread
    sys.exit(app.exec_())
