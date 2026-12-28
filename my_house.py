import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from iot_lamp_control import Ui_MainWindow
import image_rc


class MyHouse(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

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

    # Dieu khien den
    def lamp_on(self):
        self.ui.label_lamp.setStyleSheet(
            "image: url(:/myimage/images/lamp_on.png);"
        )

    def lamp_off(self):
        self.ui.label_lamp.setStyleSheet(
            "image: url(:/myimage/images/lamp_off.png);"
        )

    # Dieu khien quat
    def fan_on(self):
        self.ui.label_fan.setStyleSheet(
            "image: url(:/myimage/images/fan_on.png);"
        )

    def fan_off(self):
        self.ui.label_fan.setStyleSheet(
            "image: url(:/myimage/images/fan_off.png);"
        )

    # Dieu khien dieu hoa
    def air_on(self):
        self.ui.label_air.setStyleSheet(
            "image: url(:/myimage/images/air_on.png);"
        )

    def air_off(self):
        self.ui.label_air.setStyleSheet(
            "image: url(:/myimage/images/air_off.png);"
        )

    # Dieu khien tivi
    def tv_on(self):
        self.ui.label_tv.setStyleSheet(
            "image: url(:/myimage/images/tv_on.png);"
        )

    def tv_off(self):
        self.ui.label_tv.setStyleSheet(
            "image: url(:/myimage/images/tv_off.png);"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MyHouse()
    window.show()

    sys.exit(app.exec_())