from machine import Pin, I2C
from ssd1306 import SSD1306_I2C

dis = I2C(scl=Pin(22), sda=Pin(21))
oled = SSD1306_I2C(128, 64, dis)


oled.fill(0)


for i in range(30):
    oled.line(64-i, 10+i, 64+i, 10+i, True)
    oled.invert(1)

oled.show()

#drawing a simple triangle. 
