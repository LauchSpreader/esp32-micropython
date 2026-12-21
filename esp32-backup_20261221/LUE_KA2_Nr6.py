from machine import Pin
from time import sleep

leds = [Pin(i, Pin.OUT) for i in [32, 33, 25, 26, 27, 14, 12, 13]]

pattern = [0, 0, 0, 1, 1, 0, 0, 0]

sleep_time = 0.5

for m in range(len(leds)):
    leds[m].value(0)

def blink():
    for step in range(4):
        for j in range(len(leds)):
            leds[j].value(pattern[j])
        sleep(sleep_time)
        for k in range(len(leds)):
            leds[k].value(0)
        sleep(sleep_time)
        
    count_while_loop()

def count_while_loop():
    print("## While Loop ##")
    num1 = 10
    while num1 <= 50:
        print(num1)
        num1 += 5
        sleep(sleep_time)
    
    sleep(sleep_time)
    print()
    count_for_loop()

def count_for_loop():
    print("## For Loop ##")
    for n in range(49, -7, -7):
        print(n)
        sleep(sleep_time)
    
    sleep(sleep_time)
    print()
    run()

def run():
    blink()


if __name__ == "__main__":
    run()