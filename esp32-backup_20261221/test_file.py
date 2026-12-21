from machine import I2C, Pin
from time import sleep
from RESET import RESET
from ssd1306 import SSD1306_I2C

reset = RESET([32, 33, 25, 26, 27, 14, 12, 13], 22, 21, 128, 64)

# all functions for RESET.py
reset.set_leds(1)
sleep(1)
reset.reset_leds()
reset.reset_oled()
reset.reset_all()