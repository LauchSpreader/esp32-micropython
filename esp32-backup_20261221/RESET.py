from machine import Pin, I2C
from time import sleep
from ssd1306 import SSD1306_I2C

class RESET:
    def __init__(self, pins: list[int], scl: int, sda: int, sw: int, sh: int) -> None:
        if not isinstance(pins, list):
            raise TypeError(f"Expected a list of Pins, got {type(pins).__name__}")
        
        if not all(isinstance(pin, int) for pin in pins):
            raise TypeError("All items in the list must be Pin instances")
        
        self.pins = pins
        self.leds = [Pin(i, Pin.OUT) for i in pins]
        self.scl = scl
        self.sda = sda
        self.sw = sw
        self.sh = sh

    def set_leds(self, status) -> None:
        for j in range(len(self.leds)):
            self.leds[j].value(status)
    
    def reset_leds(self) -> None:
        for j in range(len(self.leds)):
            self.leds[j].value(0)
    
    def reset_oled(self) -> None:
        dis = I2C(scl=Pin(self.scl), sda=Pin(self.sda))
        oled = SSD1306_I2C(self.sw, self.sh, dis)
        
        oled.fill(0)
        oled.show()
    
    def reset_all(self) -> None:
        self.reset_leds()
        self.reset_oled()