from machine import Pin, I2C
from time import sleep
from ssd1306 import SSD1306_I2C

DIS = I2C(scl=Pin(22), sda=Pin(21))
OLED = SSD1306_I2C(128, 64, DIS)

BTN_PINS = [17, 4, 16, 5]


def draw():
    OLED.fill(0)
    OLED.text("urmom", 30, 30)
    OLED.show()


while True:
    draw()