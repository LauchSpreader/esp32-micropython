from machine import Pin, I2C, ADC
from time import sleep
from ssd1306 import SSD1306_I2C
import os

I2C_SCL = 22
I2C_SDA = 21

joyX = ADC(34)
joyY = ADC(35)
potiL = ADC(39)
potiR = ADC(36)

PINS = [32, 33, 25, 26, 27, 14, 12, 13]
LED = [Pin(i, Pin.OUT) for i in PINS]

S2 = Pin(2, Pin.OUT)

WIDTH = 128
HEIGHT = 64

try:
    dis = I2C(scl=Pin(I2C_SCL), sda=Pin(I2C_SDA))
    oled = SSD1306_I2C(WIDTH, HEIGHT, dis)
except OSError:
    print("OLED not found")
    oled = None

MOVEMENT_SPEED = 8
JOYSTICK_CENTER = 45
DEADZONE = 5

UPDATE_TIME = 0.05

x = WIDTH / 2
y = HEIGHT / 2

def read_joysticks():
    jx = int((joyX.read_u16() / 65535) * 100) - JOYSTICK_CENTER
    jy = JOYSTICK_CENTER - int((joyY.read_u16() / 65535) * 100)
    
    return jx, jy

def read_poti():
    pl = int((potiL.read_u16() / 65535) * 8)
    pr = 11 - int((potiR.read_u16() / 65535) * 8) + 1
    
    return pl, pr

def control_pixel(jx, jy, px, py):
    if abs(jx) > DEADZONE or abs(jy) > DEADZONE:
        px += jx // MOVEMENT_SPEED
        py += jy // MOVEMENT_SPEED
    
    px %= WIDTH
    py %= HEIGHT
    
    return px, py

def led_control(potiValue):
    for n, led in enumerate(LED):
        led.value(n < potiValue)

def speed_control(potiValue):
    speed = potiValue
    
    return speed

""" #iwrd noch von led_control geblockt bzw die leds werden dauerhaft von led_control deaktiviert
def count_in_binary():
    for count in range(256):
        for bit in range(8):
            bit_value = (count >> bit) & 1
            led.value(bit_value)
        sleep(0.5)
"""

def draw(jx, jy, x_pos, y_pos, pl, mvs):
    if oled is None:
        return
    
    oled.fill(0)
    oled.text("x: " + str(jx), 0, 0)
    oled.text("y: " + str(jy), 0, 10)
    oled.text("PotiL: " + str(pl), 0, 20)
    oled.text("Teiler: " + str(mvs), 0, 54)
    oled.pixel(int(x_pos), int(y_pos), 1)
    oled.show()
    
    oled.invert(1 if S2.value() == 1 else 0)

while True:
    potiLValue, potiRValue = read_poti()
    joyXValue, joyYValue = read_joysticks()
    MOVEMENT_SPEED = speed_control(potiRValue)
    x, y = control_pixel(joyXValue, joyYValue, x, y)
    
    led_control(potiLValue)    
    draw(joyXValue,
         joyYValue,
         x,
         y,
         potiLValue,
         MOVEMENT_SPEED)
    
    sleep(UPDATE_TIME)