from digital_logger import DigitalSensorLogger
from analog_logger import AnalogSensorLogger
from differential_drive import DifferentialDrive
from stepper_motor import StepperMotor
import time
import gc
from machine import Timer, Pin


pwm = 0.3
startDelay = 0.004
outerSlowdownConst = 0.25
innerSlowdownConst = 0.75

left_motor = StepperMotor([0, 1, 2, 3], pwm, 18000)
right_motor = StepperMotor([4, 5, 6, 7], pwm, 18000)
difDrive = DifferentialDrive(left_motor, right_motor, 0.2, 18000)


sensor1D = DigitalSensorLogger("GP8","digital_Reading1.csv")
sensor2D = DigitalSensorLogger("GP9","digital_Reading2.csv")
sensor3D = DigitalSensorLogger("GP10","digital_Reading3.csv")
sensor4D = DigitalSensorLogger("GP11","digital_Reading4.csv")
sensor5D = DigitalSensorLogger("GP12","digital_Reading5.csv")








Time_right_step = time.ticks_ms()
Time_left_step = time.ticks_ms()
global time_last_gc
time_last_gc = time.ticks_ms()
emergencyCounter = 0

while True:

    # print(sensor1D.sensor.value())
    # print(sensor2D.sensor.value())
    # print(sensor3D.sensor.value())
    # print(sensor4D.sensor.value())
    # print(sensor5D.sensor.value())


    delayLeftMotor = startDelay
    delayRightMotor = startDelay

    if sensor4D.sensor.value() == 1:
        delayRightMotor /= innerSlowdownConst

    if sensor5D.sensor.value() == 1:
        delayRightMotor /= outerSlowdownConst

    if sensor2D.sensor.value() == 1:
        delayLeftMotor /= innerSlowdownConst

    if sensor1D.sensor.value() == 1:
        delayLeftMotor /= outerSlowdownConst

    if sensor3D.sensor.value() == 0:
        emergencyCounter += 1
        if emergencyCounter >= 500:
            break;
    else:
        emergencyCounter = 0

    now = time.ticks_ms()

    #print(time.ticks_diff(now, Time_right_step))
    if abs(time.ticks_diff(now, Time_right_step)) >= delayRightMotor*1000:
        difDrive.step_once(0,1)
        Time_right_step = now

    if abs(time.ticks_diff(now, Time_left_step)) >= delayLeftMotor*1000:
        difDrive.step_once(1,1)
        Time_left_step = now
    gc.collect()

time.sleep(100)
#leftMotor.move_c("FULL", True, lambda:delayLeftMotor, duration=30)

#leftMotor.move(20,"FULL",True,0.02)
#difDrive.turn_in_place(sequence="half", angle=280, turn_cw=True, delay=0.005)

