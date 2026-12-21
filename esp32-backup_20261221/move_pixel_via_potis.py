from machine import Pin, I2C, ADC
from time import sleep
from ssd1306 import SSD1306_I2C

leds = [Pin(i, Pin.OUT) for i in [32, 33, 25, 26, 27, 14, 12, 13]]

potiL = ADC(39)
potiR = ADC(36)

try:
    dis = I2C(scl=Pin(22), sda=Pin(21))
    oled = SSD1306_I2C(128, 64, dis)
except OSError:
    print("OLED not found, damaged or the wrong pins were given!")
    oled = None

def read_potis(plp, prp) -> int:
    pl_val = round((plp.read() / 4095) * 127)
    pr_val = round((prp.read() / 4095) * 63)
    
    return pl_val, pr_val

def draw(pl, pr):
    if oled is None:
        return
    
    oled.fill(0)
    oled.rect(0, 0, pl, pr, 1)
    oled.show()

def run():
    pl, pr  = read_potis(potiL, potiR)
    
    draw(pl,
         pr
        )

if __name__ == "__main__":
    while True:
        run()
        sleep(0.05)