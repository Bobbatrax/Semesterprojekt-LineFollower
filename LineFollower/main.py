from digital_logger import DigitalSensorLogger
from analog_logger import AnalogSensorLogger
from differential_drive import DifferentialDrive
from stepper_motor import StepperMotor
import time
from machine import Timer, Pin

startDelayLeftMotor = 0.005
startDelayRightMotor = 0.005
slowdownConst = 0.5

left_motor = StepperMotor([0, 1, 2, 3], 0.2, 18000)
right_motor = StepperMotor([4, 5, 6, 7], 0.2, 18000)
difDrive = DifferentialDrive(left_motor, right_motor, 0.2, 18000)

sensor1D = DigitalSensorLogger("GP8","digital_Reading1.csv")
sensor2D = DigitalSensorLogger("GP9","digital_Reading2.csv")


def timerInterrupt(timer):

    print(sensor2D.sensor.value())
    print(sensor1D.sensor.value())
    sensor1D.RAM_storing(timer)
    sensor2D.RAM_storing(timer)

    #sensor1A.RAM_storing(timer)

#Timer interrupts to take a sensor reading
sensor_timer = Timer()
sensor_timer.init(freq=20, mode=Timer.PERIODIC, callback=timerInterrupt)


### Pins for different things on the board

# motors
##motor1 = [0,  3,  2,  1 ]
#motor2 = [4,  5,  6,  7 ]

#leftMotor = StepperMotor(motor2, 0.2, 18_000)

Time_right_step = time.ticks_ms()
Time_left_step = time.ticks_ms()

while True:
    if sensor1D.sensor.value() == 0:
        delayLeftMotor = startDelayLeftMotor
    else:
        delayLeftMotor = startDelayLeftMotor / slowdownConst

    if sensor2D.sensor.value() == 0:
        delayRightMotor = startDelayRightMotor
    else:
        delayRightMotor = startDelayRightMotor / slowdownConst


    now = time.ticks_ms()
    if abs(time.ticks_diff(now, Time_right_step)) >= delayLeftMotor*10**3:
        difDrive.step_once(1,1)
        Time_right_step = now

    if abs(time.ticks_diff(now, Time_left_step)) >= delayRightMotor*10**3:
        difDrive.step_once(0,1)
        Time_left_step = now


#leftMotor.move_c("FULL", True, lambda:delayLeftMotor, duration=30)

#leftMotor.move(20,"FULL",True,0.02)
#difDrive.turn_in_place(sequence="half", angle=280, turn_cw=True, delay=0.005)

#difDrive.turn_in_place(sequence="half", angle=180, turn_cw=False, delay=0.005)

sensor_timer.deinit() #Stops the timer
sensor1D.log_reading() #Writes all the data from the RAM onto a csv-file (should only be done once the robot is done)
sensor2D.log_reading()
#sensor1A.log_reading()