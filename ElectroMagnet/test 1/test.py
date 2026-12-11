from machine import Pin
from utime import sleep

# pick any regular digital pin on the pico
GP8 = Pin(8, Pin.OUT)


# turn on electromagnet on and off
for i in range(2):
    print("on")
    GP8(1)
    sleep(2)
    print("off")
    GP8(0)
    sleep(2)

# after testing it, it works
