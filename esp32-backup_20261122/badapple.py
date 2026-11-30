# frames.bin wird im selben verzeichnes der py datei gebraucht!
import time
import framebuf
from machine import Pin, I2C

SDA_PIN = 21
SCL_PIN = 22
I2C_ADDR = 0x3C
WIDTH = 128
HEIGHT = 64
FRAME_DELAY_MS = 67
NUM_FRAMES = 385
FRAME_SIZE = WIDTH * HEIGHT // 8 # 1024 bytes
FILE = "frames.bin"


class SSD1306_I2C(framebuf.FrameBuffer):
    def __init__(self, width, height, i2c, addr=0x3C):
        self.width = width
        self.height = height
        self.i2c = i2c
        self.addr = addr
        self.pages = height // 8
        self.buffer = bytearray(self.pages * width)
        super().__init__(self.buffer, width, height, framebuf.MONO_VLSB)
        for cmd in (
            0xAE, 0x20, 0x00, 0x40, 0xA1, 0xA8, height - 1, 0xC8, 0xD3, 0x00,
            0xDA, 0x12 if height == 64 else 0x02, 0xD5, 0x80, 0xD9, 0xF1,
            0xDB, 0x30, 0x81, 0xFF, 0xA4, 0xA6, 0x8D, 0x14, 0xAF,
        ):
            self.write_cmd(cmd)

    def write_cmd(self, cmd):
        self.i2c.writeto(self.addr, bytes([0x80, cmd]))

    def show(self):
        self.write_cmd(0x21)
        self.write_cmd(0)
        self.write_cmd(self.width - 1)
        self.write_cmd(0x22)
        self.write_cmd(0)
        self.write_cmd(self.pages - 1)
        self.i2c.writeto(self.addr, b"\x40" + self.buffer)


i2c = I2C(0, scl=Pin(SCL_PIN), sda=Pin(SDA_PIN), freq=400000)
oled = SSD1306_I2C(WIDTH, HEIGHT, i2c, I2C_ADDR)

# einzelner frame wird jeweils aus dem flash gelesen, um RAM zu sparen
buf = bytearray(FRAME_SIZE)
frame = framebuf.FrameBuffer(buf, WIDTH, HEIGHT, framebuf.MONO_HLSB)

with open(FILE, "rb") as f:
    while True:
        f.seek(0)
        for _ in range(NUM_FRAMES):
            t0 = time.ticks_ms()
            f.readinto(buf)
            oled.blit(frame, 0, 0)
            oled.show()
            wait = FRAME_DELAY_MS - time.ticks_diff(time.ticks_ms(), t0)
            if wait > 0:
                time.sleep_ms(wait)
