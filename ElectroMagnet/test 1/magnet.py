from machine import Pin, PWM
from time import sleep_ms


# gate threshold for the mosfet switch for electromagnet ()
# pick any regular digital pin on the pico, gate threshold for 
magnet = Pin(8, Pin.OUT)

# servos
top_servo = PWM(Pin(9)) # for picking up packages and placing them in the magazine
top_servo.freq(50)

# dutycycles for top_servo
top_middle_duty = 4915 # range 1638-8192 but the servo can't work the extremes
top_left_duty = top_middle_duty-2500 
top_right_duty = top_middle_duty+2500


left_servo = PWM(Pin(10)) # for pushing out red packages
left_servo.freq(50)

# dutycycles for left_servo
left_out_duty = 1250
left_in_duty = 4915

right_servo = PWM(Pin(11)) # for pushing out white packages
right_servo.freq(50)

# dutycycles for right_servo
right_out_duty = 4915
right_in_duty = 1250

def pick_up(package_color):
    """ picks up a package and stores it in a magazine based on the chosen color
    Args:
        package_color (_String_): _'red' or 'white', although anything other than 'red' is read as 'white'_
    """
    sleep_ms(25)
    top_servo.duty_u16(top_middle_duty)
    sleep_ms(100)
    magnet(1)
    sleep_ms(1500)
    if package_color.lower() == "red":
        top_servo.duty_u16(top_left_duty)
    else:
        top_servo.duty_u16(top_right_duty)
    sleep_ms(1000)
    magnet(0)
    sleep_ms(1000)
    top_servo.duty_u16(top_middle_duty)
    sleep_ms(100)

def drop_off(package_color):
    """ pushes out a package from the magazines based on the chosen color
    Args:
        package_color (_String_): _'red' or 'white', although anything other than 'red' is read as 'white'_
    """
    left_servo.duty_u16(left_in_duty)
    sleep_ms(25)
    if package_color.lower() == "red":
        left_servo.duty_u16(left_out_duty) # 1. pull out the rack letting a new package fall down to the opening.
        sleep_ms(100)                      # 2. push the rack back in, pushing the package out in the process 
        left_servo.duty_u16(left_in_duty)  #    and stopping more packages from falling down.
    else:                                 
        right_servo.duty_u16(right_out_duty)
        sleep_ms(100)
        right_servo.duty_u16(right_in_duty)


pick_up("red")