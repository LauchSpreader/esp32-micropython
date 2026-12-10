from machine import Pin, I2C
from time import sleep
from ssd1306 import SSD1306_I2C

dis = I2C(scl=Pin(22), sda=Pin(21))
oled = SSD1306_I2C(128, 64, dis)

oled.fill(0)

leds = [Pin(i, Pin.OUT) for i in [32, 33, 25, 26, 27, 14, 12, 13]]

for j in range(len(leds)):
    leds[j].value(0)


def count_in_binary():
    while True:
        for count in range(256):
            for bit in range(8):
                count_val = (count >> bit) & 1
                leds[bit].value(count_val)
            oled.text(f"Count: {count}", 30, 30)
            draw()
            sleep(0.5)

def draw():
    oled.show()
    oled.fill(0)

def run():
    count_in_binary()

if __name__ == "__main__":
    run()