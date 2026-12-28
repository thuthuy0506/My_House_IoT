from PyQt5.QtWidgets import QWidget
from PyQt5.QtGui import (
    QPainter, QPen, QColor, QPainterPath, QFont
)
from PyQt5.QtCore import Qt, QRectF, QTimer


class DeviceWidget(QWidget):

    def __init__(self, device, parent=None):
        super().__init__(parent)

        self.device = device
        self.is_on = False
        self.angle = 0

        self.setMinimumSize(180, 150)

        # Timer tao chuyen dong cho quat
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.rotate_fan)

    def set_state(self, state):

        self.is_on = state

        if self.device == "fan":
            if state:
                self.timer.start(30)
            else:
                self.timer.stop()

        self.update()

    def rotate_fan(self):

        self.angle = (self.angle + 12) % 360
        self.update()

    def paintEvent(self, event):

        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        # Tu dong can chinh kich thuoc
        scale = min(self.width() / 240, self.height() / 180)

        p.translate(self.width() / 2, self.height() / 2)
        p.scale(scale, scale)
        p.translate(-120, -90)

        if self.device == "fan":
            self.draw_fan(p)

        elif self.device == "air":
            self.draw_air(p)

        elif self.device == "tv":
            self.draw_tv(p)

    # ====================================
    # VE QUAT DIEN
    # ====================================

    def draw_fan(self, p):

        color = QColor("#38BDF8") if self.is_on else QColor("#94A3B8")

        # Than va chan de
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#64748B"))

        p.drawRoundedRect(QRectF(114, 115, 12, 45), 4, 4)
        p.drawRoundedRect(QRectF(82, 155, 76, 10), 5, 5)

        # Khung tron bao ve
        p.setPen(QPen(QColor("#475569"), 4))
        p.setBrush(QColor("#F1F5F9"))
        p.drawEllipse(QRectF(60, 12, 120, 120))

        # Ba canh quat
        p.save()
        p.translate(120, 72)
        p.rotate(self.angle)

        p.setPen(Qt.NoPen)
        p.setBrush(color)

        for i in range(3):

            path = QPainterPath()
            path.moveTo(0, 0)
            path.cubicTo(-12, -25, 7, -52, 25, -42)
            path.cubicTo(43, -27, 24, -7, 0, 0)

            p.drawPath(path)
            p.rotate(120)

        p.restore()

        # Tam quat
        p.setBrush(QColor("#334155"))
        p.drawEllipse(QRectF(110, 62, 20, 20))

    # ====================================
    # VE DIEU HOA
    # ====================================

    def draw_air(self, p):

        p.setPen(QPen(QColor("#64748B"), 2))
        p.setBrush(QColor("#E2E8F0"))

        p.drawRoundedRect(QRectF(20, 35, 200, 75), 12, 12)

        # Khe thoat gio
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#334155"))

        p.drawRoundedRect(QRectF(35, 83, 170, 12), 4, 4)

        # Den bao trang thai
        if self.is_on:
            p.setBrush(QColor("#22C55E"))
        else:
            p.setBrush(QColor("#94A3B8"))

        p.drawEllipse(QRectF(190, 48, 9, 9))

        # Hien thi nhiet do va luong gio
        if self.is_on:

            p.setPen(QColor("#0284C7"))
            p.setFont(QFont("Arial", 12, QFont.Bold))

            p.drawText(
                QRectF(70, 43, 100, 25),
                Qt.AlignCenter,
                "24 C"
            )

            p.setPen(QPen(QColor("#38BDF8"), 3))

            for x in [70, 120, 170]:

                path = QPainterPath()
                path.moveTo(x, 115)
                path.cubicTo(
                    x - 15, 128,
                    x + 15, 140,
                    x, 155
                )

                p.drawPath(path)

    # ====================================
    # VE TIVI
    # ====================================

    def draw_tv(self, p):

        # Khung tivi
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#334155"))

        p.drawRoundedRect(QRectF(25, 20, 190, 120), 10, 10)

        # Man hinh
        if self.is_on:
            p.setBrush(QColor("#0EA5E9"))
        else:
            p.setBrush(QColor("#0F172A"))

        p.drawRoundedRect(QRectF(33, 28, 174, 104), 5, 5)

        # Noi dung man hinh khi bat
        if self.is_on:

            p.setPen(QColor("white"))
            p.setFont(QFont("Arial", 16, QFont.Bold))

            p.drawText(
                QRectF(33, 28, 174, 104),
                Qt.AlignCenter,
                "SMART TV"
            )

        # Chan de
        p.setPen(Qt.NoPen)
        p.setBrush(QColor("#64748B"))

        p.drawRect(QRectF(114, 140, 12, 18))
        p.drawRoundedRect(QRectF(80, 158, 80, 8), 3, 3)