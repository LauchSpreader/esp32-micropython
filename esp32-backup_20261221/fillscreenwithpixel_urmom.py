from machine import Pin, I2C
from time import sleep
from ssd1306 import SSD1306_I2C

dis = I2C(scl=Pin(22), sda=Pin(21))
oled = SSD1306_I2C(128, 64, dis)

for y in range(128):
    for x in range(64):
        oled.pixel(x, y, 1)
        oled.show()
        sleep(0.05)