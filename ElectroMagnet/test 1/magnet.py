from machine import Pin, PWM
from time import sleep_ms

# pick any regular digital pin on the pico
GP8 = Pin(8, Pin.OUT)

# servo
print("Starting...")
sg90 = PWM(Pin(9))
sg90.freq(50)
sleep_ms(25)

# dutycycles
center = 4915 # range 1638-8192 but the servo can't work the extremes
left = center-2500 
right = center+2500

def pick_up(package_color):
    #print("readying")
    sg90.duty_u16(center)
    sleep_ms(100)
    #print("magnet on")
    GP8(1)
    sleep_ms(1500)
    if package_color == "Red":
    #    print("going left")
        sg90.duty_u16(left)
    else:
    #    print("going right")
        sg90.duty_u16(right)
    sleep_ms(1000)
    #print("magnet off")
    GP8(0)
    sleep_ms(1000)
    #print("returning to center")
    sg90.duty_u16(center)
    sleep_ms(100)


pick_up("red")