from machine import Pin, I2C, ADC
from time import sleep
from ssd1306 import SSD1306_I2C

I2C_SCL = 22
I2C_SDA = 21

joyX = ADC(34)
joyY = ADC(35)
potiL = ADC(39)
potiR = ADC(36)

PINS = [32, 33, 25, 26, 27, 14, 12, 13]
LED = [Pin(i, Pin.OUT) for i in PINS]

WIDTH = 128
HEIGHT = 64

try:
    lue = I2C(scl=Pin(I2C_SCL), sda=Pin(I2C_SDA))
    oled = SSD1306_I2C(WIDTH, HEIGHT, lue)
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

while True:
    potiLValue, potiRValue = read_poti()
    joyXValue, joyYValue = read_joysticks()
    MOVEMENT_SPEED = potiRValue
    x, y = control_pixel(joyXValue, joyYValue, x, y)
    
    led_control(potiLValue)    
    draw(joyXValue,
         joyYValue,
         x,
         y,
         potiLValue,
         MOVEMENT_SPEED)
    
    sleep(UPDATE_TIME)