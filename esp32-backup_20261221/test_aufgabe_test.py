from machine import Pin
from time import sleep

pins = [13, 12, 14, 27, 26, 25, 33, 32]
led = [Pin(i, Pin.OUT) for i in pins]

pattern_left = [1, 1, 1, 1, 0, 0, 0, 0]
pattern_right = [0, 0, 0, 0, 1 ,1, 1, 1]

for j in range(len(led)):
    led[j].value(0)


def blink_left():
    for i in range(3):
        for k in range(len(led)):
            led[k].value(pattern_left[k])
        sleep(0.5)
            
        for n in range(len(led)):
            led[n].value(0)
        sleep(0.5)

def blink_right():
    for i in range(5):
        for k in range(len(led)):
            led[k].value(pattern_right[k])
        sleep(0.5)
        
        for n in range(len(led)):
            led[n].value(o)
        sleep(0.5)



while True:
    blink_left()
    blink_right()
    
    
    for i in range(11, 23):
        sleep(0.5)
        print(i)
    
    for i in range(11, 23):
        sleep(0.5)
        print(i)