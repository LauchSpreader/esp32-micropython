from machine import I2C, Pin
from time import sleep
from allin import AllIn
from ssd1306 import SSD1306_I2C

dis = I2C(scl=Pin(22), sda=Pin(21))
oled = SSD1306_I2C(128, 64, dis)

oled.fill(0)

allin = AllIn([32, 33, 25, 26, 27, 14, 12, 13])


allin.count_in_binary()

def show_count():
    

def update():
    

while True:



# program wont work because of emtpy loops and functions
