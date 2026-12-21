###### gravity engine prototype ######

from machine import Pin, I2C, ADC
from time import sleep
from ssd1306 import SSD1306_I2C

WIDTH = 128
HEIGHT = 64

try:        
    dis = I2C(scl=Pin(22), sda=Pin(21))
    oled = SSD1306_I2C(WIDTH, HEIGHT, dis)
except OSError:
    print("no oled")
    oled = None

joy_x = ADC(34)

jmp_btn = Pin(4, Pin.OUT)

joystick_center = 46
movement_speed_x = 10

ball_x = WIDTH // 2
ball_y = HEIGHT // 2

is_grounded = False

dy = 2


print("###### gravity engine prototype ######")

def get_joyX_val() -> int:
    return round((joy_x.read() / 4095) * 100) - joystick_center

def update_ball(joy_x) -> None:
    global dy, ball_x, ball_y
    
    ball_x += joy_x // movement_speed_x
    ball_x %= WIDTH
    
    if ball_y > HEIGHT:
        dy = -dy
    else:
        dy += 1
    
    ball_y += dy
    
    draw_ball()

def draw_ball() -> None:
    oled.pixel(ball_x, ball_y, 1)

def draw(jx) -> None:
    if oled == None:
        return
    
    oled.text(f"jx: {jx}", 0, 30)
    oled.text(f"{ball_y}", 0, 40)
    oled.show()
    oled.fill(0)

def run() -> None:
    jx = get_joyX_val()
    draw(jx)
    
    update_ball(jx)

if __name__ == "__main__":
    while True:
        run()