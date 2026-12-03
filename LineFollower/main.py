from digital_logger import DigitalSensorLogger
from analog_logger import AnalogSensorLogger
from differential_drive import DifferentialDrive
from stepper_motor import StepperMotor
import time
import gc
from machine import Timer, Pin


startDelay = 0.1
outerSlowdownConst = 0.05
innerSlowdownConst = outerSlowdownConst * 2

left_motor = StepperMotor([0, 1, 2, 3], 0.2, 18000)
right_motor = StepperMotor([4, 5, 6, 7], 0.2, 18000)
difDrive = DifferentialDrive(left_motor, right_motor, 0.2, 18000)

sensor1D = DigitalSensorLogger("GP8","digital_Reading1.csv")
sensor2D = DigitalSensorLogger("GP9","digital_Reading2.csv")
sensor3D = DigitalSensorLogger("GP10","digital_Reading3.csv")
sensor4D = DigitalSensorLogger("GP11","digital_Reading4.csv")
sensor1A = AnalogSensorLogger(0,"analog_Reading1.csv")


# def timerInterrupt(timer):

#     #print(sensor2D.sensor.value())
#     print(sensor1A.sensor.read_u16())
#     sensor1D.RAM_storing(timer)
#     sensor2D.RAM_storing(timer)
#     sensor3D.RAM_storing(timer)
#     sensor4D.RAM_storing(timer)

# #Timer interrupts to take a sensor reading
# sensor_timer = Timer()
# sensor_timer.init(freq=20, mode=Timer.PERIODIC, callback=timerInterrupt)


### Pins for different things on the board

# motors
##motor1 = [0,  3,  2,  1 ]
#motor2 = [4,  5,  6,  7 ]

#leftMotor = StepperMotor(motor2, 0.2, 18_000)

Time_right_step = time.ticks_ms()
Time_left_step = time.ticks_ms()

while True:

    # if sensor1D.sensor.value() == 0:
    #     delayLeftMotor = startDelay
    # else:
    #     delayLeftMotor = startDelay / outerSlowdownConst

    # if sensor2D.sensor.value() == 0:
    #     delayRightMotor = startDelay
    # else:
    #     delayRightMotor = startDelay / innerSlowdownConst


    now = time.ticks_ms()

    print(time.ticks_diff(now, Time_right_step))
    if abs(time.ticks_diff(now, Time_right_step)) >= startDelay*1000:
        difDrive.step_once(0,1)
        Time_right_step = now
        print("Right step")

    if abs(time.ticks_diff(now, Time_left_step)) >= startDelay*1000:
        difDrive.step_once(1,1)
        Time_left_step = now
        print("Left step")
    gc.collect()

time.sleep(15)
#leftMotor.move_c("FULL", True, lambda:delayLeftMotor, duration=30)

#leftMotor.move(20,"FULL",True,0.02)
#difDrive.turn_in_place(sequence="half", angle=280, turn_cw=True, delay=0.005)

#difDrive.turn_in_place(sequence="half", angle=180, turn_cw=False, delay=0.005)

sensor_timer.deinit() #Stops the timer
sensor1D.log_reading() #Writes all the data from the RAM onto a csv-file (should only be done once the robot is done)
sensor2D.log_reading()
#sensor1A.log_reading()