from machine import Pin, I2C
from time import sleep
from ssd1306 import SSD1306_I2C

btn_pins = [17, 4, 16, 5]
pins = [Pin(i, Pin.IN) for i in btn_pins]

dis = I2C(scl=Pin(22), sda=Pin(21))
oled = SSD1306_I2C(128, 64, dis)

direction = {
    btn_pins[0]: "up",
    btn_pins[1]: "left",
    btn_pins[2]: "down",
    btn_pins[3]: "right"
}


def draw():
    oled.show()
    oled.fill(0)

"""
def btn_pressed() -> bool:
    for pin_num, pin_val in direction.items():
        if pin_num[pin_num].value != 0:
            run = true
        else:
            run = false
    
    return run

while True:
    print(btn_pressed())
   """

while True:
    for i in pins:
        #oled.text("pressed" if i.value() != 0 else "released", 30, 30)
        oled.text(str(), 30, 30)
        draw()