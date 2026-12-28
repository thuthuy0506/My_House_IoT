import sys
import random

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout
)

from PyQt5.QtCore import QTimer

from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg

from iot_lamp_control import Ui_MainWindow

import image_rc


class MyHouse(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Trang thai thiet bi
        self.lamp_state = False
        self.air_state = False

        # Gia tri ban dau
        self.temperature = 30.0
        self.light = 100.0
        self.time = 0

        # Mang luu du lieu do thi
        self.time_data = [0]
        self.temp_data = [self.temperature]
        self.light_data = [self.light]

        # Ket noi nut dieu khien den
        self.ui.btn_on_lamp.clicked.connect(self.lamp_on)
        self.ui.btn_off_lamp.clicked.connect(self.lamp_off)

        # Ket noi nut dieu khien quat
        self.ui.btn_on_fan.clicked.connect(self.fan_on)
        self.ui.btn_off_fan.clicked.connect(self.fan_off)

        # Ket noi nut dieu khien dieu hoa
        self.ui.btn_on_air.clicked.connect(self.air_on)
        self.ui.btn_off_air.clicked.connect(self.air_off)

        # Ket noi nut dieu khien tivi
        self.ui.btn_on_tv.clicked.connect(self.tv_on)
        self.ui.btn_off_tv.clicked.connect(self.tv_off)

        # Tao hai do thi
        self.create_charts()

        # Tu dong cap nhat moi giay
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_charts)
        self.timer.start(1000)

    
    # DIEU KHIEN DEN
    def lamp_on(self):

        self.lamp_state = True

        self.ui.label_lamp.setStyleSheet(
            "image: url(:/myimage/images/lamp_on.png);"
        )

    def lamp_off(self):

        self.lamp_state = False

        self.ui.label_lamp.setStyleSheet(
            "image: url(:/myimage/images/lamp_off.png);"
        )

    
    # DIEU KHIEN QUAT
    def fan_on(self):

        self.ui.label_fan.setStyleSheet(
            "image: url(:/myimage/images/fan_on.png);"
        )

    def fan_off(self):

        self.ui.label_fan.setStyleSheet(
            "image: url(:/myimage/images/fan_off.png);"
        )

    
    # DIEU KHIEN DIEU HOA
    def air_on(self):

        self.air_state = True

        self.ui.label_air.setStyleSheet(
            "image: url(:/myimage/images/air_on.png);"
        )

    def air_off(self):

        self.air_state = False

        self.ui.label_air.setStyleSheet(
            "image: url(:/myimage/images/air_off.png);"
        )

   
    # DIEU KHIEN TIVI
    def tv_on(self):

        self.ui.label_tv.setStyleSheet(
            "image: url(:/myimage/images/tv_on.png);"
        )

    def tv_off(self):

        self.ui.label_tv.setStyleSheet(
            "image: url(:/myimage/images/tv_off.png);"
        )

    
    # TAO HAI DO THI
    def create_charts(self):

        # Do thi nhiet do
        self.fig_temp = Figure(
            figsize=(4, 2),
            tight_layout=True
        )

        self.canvas_temp = FigureCanvasQTAgg(
            self.fig_temp
        )

        self.ax_temp = self.fig_temp.add_subplot(111)

        layout_temp = QVBoxLayout(self.ui.group_temp)
        layout_temp.addWidget(self.canvas_temp)

        # Do thi anh sang
        self.fig_light = Figure(
            figsize=(4, 2),
            tight_layout=True
        )

        self.canvas_light = FigureCanvasQTAgg(
            self.fig_light
        )

        self.ax_light = self.fig_light.add_subplot(111)

        layout_light = QVBoxLayout(self.ui.group_light)
        layout_light.addWidget(self.canvas_light)

        self.draw_charts()

   
    # MO PHONG DU LIEU
    def update_charts(self):

        self.time += 1

        # Nhiet do muc tieu
        if self.air_state:
            target_temp = 24.0
        else:
            target_temp = 30.0

        # Nhiet do thay doi dan dan
        self.temperature += (
            target_temp - self.temperature
        ) * 0.1

        self.temperature += random.uniform(-0.05, 0.05)

        # Cuong do anh sang
        if self.lamp_state:
            self.light = random.uniform(480, 520)
        else:
            self.light = random.uniform(80, 120)

        # Luu du lieu moi
        self.time_data.append(self.time)
        self.temp_data.append(self.temperature)
        self.light_data.append(self.light)

        # Chi giu 60 mau gan nhat
        self.time_data = self.time_data[-60:]
        self.temp_data = self.temp_data[-60:]
        self.light_data = self.light_data[-60:]

        self.draw_charts()

   
    # VE VA CAP NHAT DO THI
    def draw_charts(self):

        # Do thi nhiet do
        self.ax_temp.clear()

        self.ax_temp.plot(
            self.time_data,
            self.temp_data,
            color="red"
        )

        self.ax_temp.set_title(
            f"Temperature: {self.temperature:.1f} °C",
            fontsize=10
        )

        self.ax_temp.set_xlabel("Time (s)")
        self.ax_temp.set_ylabel("°C")
        self.ax_temp.set_ylim(20, 35)
        self.ax_temp.grid(True, alpha=0.3)

        self.canvas_temp.draw_idle()

        # Do thi anh sang
        self.ax_light.clear()

        self.ax_light.plot(
            self.time_data,
            self.light_data,
            color="orange"
        )

        self.ax_light.set_title(
            f"Light: {self.light:.0f} lux",
            fontsize=10
        )

        self.ax_light.set_xlabel("Time (s)")
        self.ax_light.set_ylabel("lux")
        self.ax_light.set_ylim(0, 600)
        self.ax_light.grid(True, alpha=0.3)

        self.canvas_light.draw_idle()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MyHouse()
    window.show()

    sys.exit(app.exec_())