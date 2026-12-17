from machine import Pin, PWM
from time import sleep_ms
import time

class Courier():
    def __init__(self, magnet_switch_pin, servo_pins):
        self.magnet = Pin(magnet_switch_pin, Pin.OUT)
        self.top_servo = PWM(servo_pins[0], freq=50)
        self.left_servo = PWM(servo_pins[1], freq=50)
        self.right_servo = PWM(servo_pins[2], freq=50)

        self.dutys = {
            "top_center" : 4915,
            "top_left" : 1800,
            "top_right" : 7630,
            "left_out" : 1400,
            "left_in" : 8000,
            "right_out" : 8000,
            "right_in" : 1400,}

    def pick_up(self, package_color):
        """ picks up a package and stores it in a magazine based on the chosen color
        Args:
            package_color (_String_): _'red' or 'white', although anything other than 'red' is read as 'white'_
        """
        sleep_ms(25)
        self.top_servo.duty_u16(self.dutys["top_center"])
        sleep_ms(100)
        self.magnet(1)
        sleep_ms(2000)
        if package_color.lower() == "red":
            for i in reversed(range(self.dutys["top_left"], self.dutys["top_center"])):
                time.sleep_us(80)
                self.top_servo.duty_u16(i)
        else:
            self.top_servo.duty_u16(self.dutys["top_right"])
        sleep_ms(1000)
        self.magnet(0)
        sleep_ms(1000)
        self.top_servo.duty_u16(self.dutys["top_center"])
        sleep_ms(100)
        print("Back on the road!")

    def drop_off(self, package_color):
        """ pushes out a package from the magazines based on the chosen color
        Args:
            package_color (_String_): _'red' or 'white', although anything other than 'red' is read as 'white'_
        """
        self.left_servo.duty_u16(self.dutys["left_in"])
        sleep_ms(25)
        if package_color.lower() == "red":
            self.left_servo.duty_u16(self.dutys["left_out"])    # 1. pull out the rack letting a new package fall down to the opening.
            sleep_ms(1000)                                       # 2. push the rack back in, pushing the package out in the process 
            self.left_servo.duty_u16(self.dutys["left_in"])     #    and stopping more packages from falling down.
        else:                                 
            self.right_servo.duty_u16(self.dutys["right_out"])
            sleep_ms(1000)
            self.right_servo.duty_u16(self.dutys["right_in"])
        print("Back on the road!")


# TEST

#mailman = Courier(22, (28, 27, 26))

#for i in range(5):
#    mailman.pick_up("red")
#    time.sleep(0.5)
#for i in range(5):
#    mailman.drop_off("red")

#servo = PWM(10, freq=50)

#mailman.drop_off("red")

# limitest = list(range(1000,7000, 100))
# servo.duty_u16(1500)
# sleep_ms(1000)
# servo.duty_u16(7500)

# while True:
#     try:
#         for i in limitest:
#             servo.duty_u16(i)
#             sleep_ms(100)
        
#     except: KeyboardInterrupt()
    