from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import QPainter, QPen, QColor, QPainterPath
from PyQt5.QtCore import Qt, QRectF
import math


class LightWidget(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)
        self.is_on = False

    def set_state(self, state):
        self.is_on = state
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        # Can chinh kich thuoc
        scale = min(self.width() / 240, self.height() / 220)
        p.translate(self.width() / 2, self.height() / 2)
        p.scale(scale, scale)
        p.translate(-120, -110)

        # Mau sac theo trang thai
        if self.is_on:
            color = QColor("#FDE047")
            border = QColor("#CA8A04")
        else:
            color = QColor("#CBD5E1")
            border = QColor("#64748B")

        # Ve tia sang khi bat den
        if self.is_on:
            p.setPen(QPen(QColor("#EAB308"), 4))

            for angle in [-90, -45, 0, 45, 135, 180, 225]:
                a = math.radians(angle)
                p.drawLine(
                    int(120 + 70 * math.cos(a)),
                    int(85 + 70 * math.sin(a)),
                    int(120 + 84 * math.cos(a)),
                    int(85 + 84 * math.sin(a))
                )

        # Ve than bong den
        path = QPainterPath()
        path.moveTo(96, 146)

        path.cubicTo(96, 130, 65, 116, 65, 81)
        path.cubicTo(65, 8, 175, 8, 175, 81)
        path.cubicTo(175, 116, 144, 130, 144, 146)

        path.closeSubpath()

        p.setPen(QPen(border, 3))
        p.setBrush(color)
        p.drawPath(path)

        # Ve phan duoi bong den
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#64748B"))

        for y in [151, 163, 175]:
            p.drawRoundedRect(QRectF(97, y, 46, 9), 4, 4)