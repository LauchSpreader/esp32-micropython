from machine import Pin
from time import sleep
class AllIn:
    def __init__(self, pins: list[int]):
        self.pins = pins
        self.leds = [Pin(i, Pin.OUT) for i in self.pins]
        
        for led in self.leds:
            led.value(0)
        
    def all_on(self):
        for led in self.leds:
            led.value(1)
            
    def all_off(self):
        for led in self.leds:
            led.value(0)
            
    def count_in_binary(self):
        while True:
            for count in range(256):
                for bit in range(8):
                    bit_value = (count >> bit) & 1
                    self.leds[bit].value(bit_value)
                sleep(0.5)