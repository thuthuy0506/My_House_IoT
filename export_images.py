import sys
import os

from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtGui import QImage, QPainter, QRegion
from PyQt5.QtCore import Qt, QPoint

from light_widget import LightWidget
from device_widgets import DeviceWidget

app = QApplication(sys.argv)

# Thu muc luu hinh anh
folder = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "images"
)

os.makedirs(folder, exist_ok=True)


# Ham xuat widget thanh anh PNG
def save_image(widget, filename, state):

    widget.resize(320, 260)
    widget.set_state(state)

    # Dung chuyen dong quat khi chup anh
    if hasattr(widget, "timer"):
        widget.timer.stop()

    image = QImage(
        320, 260, QImage.Format_ARGB32
    )

    # Nen trong suot
    image.fill(Qt.transparent)

    painter = QPainter(image)

    widget.render(
        painter,
        QPoint(),
        QRegion(),
        QWidget.DrawChildren
    )

    painter.end()

    path = os.path.join(folder, filename)

    if image.save(path):
        print("Da tao:", filename)
    else:
        print("Loi khi luu:", filename)


# Bong den
lamp = LightWidget()

save_image(lamp, "lamp_off.png", False)
save_image(lamp, "lamp_on.png", True)

# Quat dien
fan = DeviceWidget("fan")

save_image(fan, "fan_off.png", False)
fan.angle = 30
save_image(fan, "fan_on.png", True)

# Dieu hoa
air = DeviceWidget("air")

save_image(air, "air_off.png", False)
save_image(air, "air_on.png", True)

# Tivi
tv = DeviceWidget("tv")

save_image(tv, "tv_off.png", False)
save_image(tv, "tv_on.png", True)

print("Hoan thanh!")