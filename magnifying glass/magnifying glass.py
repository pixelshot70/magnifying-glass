import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt6.QtCore import QTimer, Qt
from PyQt6.QtGui import QImage, QPixmap, QCursor
from PIL import ImageGrab

class UltimateMagnifier(QMainWindow):
    def __init__(self):
        super().__init__()
        self.zoom_factor = 3.0
        self.setWindowTitle("magnifying glass")
        self.setGeometry(100, 100, 400, 400)
        
        # Окно поверх всех остальных
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)
        
        # Оформление
        self.label = QLabel("Наведи мышь на текст", self)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setStyleSheet("background-color: #1a1a1a; color: white;")
        self.setCentralWidget(self.label)

        self.timer = QTimer()
        self.timer.timeout.connect(self.update_canvas)
        self.timer.start(30) 

    def update_canvas(self):
        try:
            # ПОЛУЧАЕМ КООРДИНАТЫ МЫШИ (Исправленный метод)
            pos = QCursor.pos()
            mx, my = pos.x(), pos.y()

            # Размер области захвата
            side = int(200 / self.zoom_factor) 
            bbox = (mx - side, my - side, mx + side, my + side)

            # Делаем скриншот
            img = ImageGrab.grab(bbox=bbox, all_screens=True)
            
            # Конвертируем для отображения
            img = img.convert("RGBA")
            data = img.tobytes("raw", "RGBA")
            qimg = QImage(data, img.size[0], img.size[1], QImage.Format.Format_RGBA8888)
            
            # Обновляем картинку в окне
            pixmap = QPixmap.fromImage(qimg)
            self.label.setPixmap(pixmap.scaled(self.width(), self.height(), Qt.AspectRatioMode.KeepAspectRatio))
            
        except Exception as e:
            self.label.setText(f"Ошибка: {e}")

    # Добавил управление зумом (колесико мыши)
    def wheelEvent(self, event):
        if event.angleDelta().y() > 0:
            self.zoom_factor = min(10.0, self.zoom_factor + 0.5)
        else:
            self.zoom_factor = max(1.5, self.zoom_factor - 0.5)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UltimateMagnifier()
    window.show()
    sys.exit(app.exec())