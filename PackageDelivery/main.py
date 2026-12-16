from digital_logger import DigitalSensorLogger
from differential_drive import DifferentialDrive
from stepper_motor import StepperMotor
from tsppd import fastest_route_10, MUST_VISIT, PICKUP, DROPOFF_RED, DROPOFF_WHITE
from adjacency import adjlist
import courier as EM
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

packageSystem = EM.Courier(22, (28, 27, 26))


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
robot_angle = 90 # facing north
cur_node = 'ST'
angle_to_dir = {
    0: "right",
    90: "forward",
    180: "left",
    270: "backward"
}

i = 0
running = True
start = True
while running:
    i += 1
    time.sleep(0.25)
    print("1D: ",sensor1D.sensor.value())
    print("2D: ",sensor2D.sensor.value())
    print("4D: ",sensor4D.sensor.value())
    print("5D: ",sensor5D.sensor.value())

    delayLeftMotor = startDelay
    delayRightMotor = startDelay

    # linefollowing
    if sensor2D.sensor.value() == 1:
        delayLeftMotor /= innerSlowdownConst
    if sensor4D.sensor.value() == 1:
        delayRightMotor /= innerSlowdownConst

    # intersection handling
    if sensor5D.sensor.value() == 1 or sensor1D.sensor.value() == 1:
        print("intersection spottet")
        difDrive.stop()
        time.sleep(1)

        next_node = fastest_route_10[fastest_route_10.index(cur_node)+1]
        turn_angle = adjlist[cur_node][next_node][1]

        if cur_node != fastest_route_10[-1] or start:
            start = False
            print(f"moving from {cur_node} to {next_node}, by turning {turn_angle - robot_angle} degrees")
            if turn_angle != robot_angle:
                angle_difference = turn_angle - robot_angle

                if -135 >= angle_difference >= -180 or 180 >= angle_difference >= 135:
                    print("using turn_in_place")
                    difDrive.turn_in_place('half', abs(angle_difference), angle_difference+abs(angle_difference), 0.005)

                elif -135 < angle_difference < 0:
                    print("using turn_right")
                    difDrive.turn_right('half', abs(angle_difference), True, 0.005)
                
                elif 0 < angle_difference < 135:
                    print("using turn left")
                    difDrive.turn_left('half', abs(angle_difference), True, 0.005)
            else:
                difDrive.move_dist('half', 10, True, 0.005)
                         
            robot_angle = turn_angle
            cur_node = next_node
            print(f"robot angle is now {robot_angle}")
            
            if cur_node in MUST_VISIT:
                if cur_node in PICKUP:
                    print("Preparing for pick up")
                    for i in range(10):
                        difDrive.step_once(0, 1)
                        difDrive.step_once(1, 1)
                    if cur_node == 'WP':
                        print("Picking up a WHITE package")
                        packageSystem.pick_up('white')
                    elif cur_node == 'RP':
                        print("Picking up a RED package")
                        packageSystem.pick_up('red')

                elif cur_node in DROPOFF_WHITE or cur_node in DROPOFF_RED:
                    print("Preparing for drop off")
                    for i in range(10):
                        difDrive.step_once(0, 1)
                        difDrive.step_once(1, 1)
                    if cur_node in DROPOFF_WHITE:
                        print("Dropping off a WHITE package")
                        packageSystem.drop_off('white')
                    elif cur_node in DROPOFF_RED:
                        print("Dropping off a RED package")
                        packageSystem.drop_off('red')

                else: # cur_node must be 'ST'
                    for i in range(20):
                        difDrive.step_once(0, 1)
                        difDrive.step_once(1, 1)
                    difDrive.turn_in_place('half', 720*3, True, 0.005) # victory circles!

            print("moving along the line again")
            
        time.sleep(0.25)

    # stepping
    now = time.ticks_ms()
    if abs(time.ticks_diff(now, Time_right_step)) >= delayRightMotor*1000:
        difDrive.step_once(0,1)
        Time_right_step = now

    if abs(time.ticks_diff(now, Time_left_step)) >= delayLeftMotor*1000:
        difDrive.step_once(1,1)
        Time_left_step = now
    gc.collect()
    print(f"- {i} iterations done")
