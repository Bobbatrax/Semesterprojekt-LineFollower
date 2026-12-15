from digital_logger import DigitalSensorLogger
from differential_drive import DifferentialDrive
from stepper_motor import StepperMotor
import time
import gc
from machine import Timer, Pin


pwm = 0.1
startDelay = 0.005
outerSlowdownConst = 0.25
innerSlowdownConst = 0.1

left_motor = StepperMotor([0, 1, 2, 3], pwm, 18000)
right_motor = StepperMotor([4, 5, 6, 7], pwm, 18000)
difDrive = DifferentialDrive(left_motor, right_motor, 0.2, 18000)


sensor1D = DigitalSensorLogger("GP8","digital_Reading1.csv")
sensor2D = DigitalSensorLogger("GP9","digital_Reading2.csv")
sensor3D = DigitalSensorLogger("GP10","digital_Reading3.csv")
sensor4D = DigitalSensorLogger("GP11","digital_Reading4.csv")
sensor5D = DigitalSensorLogger("GP12","digital_Reading5.csv")


# def timerInterrupt(timer):

#     # sensor1D.RAM_storing(timer)
#     # sensor2D.RAM_storing(timer)
#     # sensor3D.RAM_storing(timer)
#     # sensor4D.RAM_storing(timer)
#     # sensor5D.RAM_storing(timer)

# #Timer interrupts to take a sensor reading
# sensor_timer = Timer()
# sensor_timer.init(freq=20, mode=Timer.PERIODIC, callback=timerInterrupt)



Time_right_step = time.ticks_ms()
Time_left_step = time.ticks_ms()

running = True
while running:

    # print(sensor1D.sensor.value())
    # print(sensor2D.sensor.value())
    # print(sensor3D.sensor.value())
    # print(sensor4D.sensor.value())
    # print(sensor5D.sensor.value())


    delayLeftMotor = startDelay
    delayRightMotor = startDelay

    if sensor2D.sensor.value() == 1:
        delayLeftMotor /= innerSlowdownConst

    if sensor4D.sensor.value() == 1:
        delayRightMotor /= innerSlowdownConst

    # if sensor5D.sensor.value() == 1:
    #     #print("Left intersection detected")
    #     difDrive.move_dist("half", 50, True, 0.005)
    #     difDrive.turn_in_place("half", 180, True, 0.005)

    # if sensor1D.sensor.value() == 1:
    #     #print("Right intersection detected")
    #     difDrive.move_dist("half", 50, True, 0.005)
    #     difDrive.turn_in_place("half", 180, False, 0.005)

    now = time.ticks_ms()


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

#difDrive.turn_in_place(sequence="half", angle=180, turn_cw=False, delay=0.005)

sensor_timer.deinit() #Stops the timer
sensor1A.log_reading() #Writes all the data from the RAM onto a csv-file (should only be done once the robot is done)
sensor2D.log_reading()
#sensor1A.log_reading()