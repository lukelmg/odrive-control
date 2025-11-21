import odrive
import time
import math
from odrive.enums import *

M_PER_TURN = math.pi * 0.0382

axis = odrive.find_any().axis0

axis.controller.config.pos_gain = 20
axis.controller.config.vel_gain = 0.5
axis.controller.config.vel_integrator_gain = 0.2

#axis.requested_state = AXIS_STATE_FULL_CALIBRATION_SEQUENCE
#while axis.current_state != AXIS_STATE_IDLE:
#    time.sleep(0.1)

axis.requested_state = AXIS_STATE_CLOSED_LOOP_CONTROL


axis.controller.config.input_mode = INPUT_MODE_TRAP_TRAJ
axis.trap_traj.config.vel_limit = 30.65 / M_PER_TURN       # turns/s

#3.65 is roughly 4m/s


print(f"Pos gain: {axis.controller.config.pos_gain}")
print(f"Vel gain: {axis.controller.config.vel_gain}")
print(f"Vel integrator gain: {axis.controller.config.vel_integrator_gain}")

print("--------------------------------")

print(f"Vel limit: {axis.trap_traj.config.vel_limit:.3f} turns/s")
print(f"Vel limit: {axis.trap_traj.config.vel_limit * M_PER_TURN:.3f} m/s")

#max ~400
accel = 250

axis.trap_traj.config.accel_limit = accel     # turns/s^2
axis.trap_traj.config.decel_limit = accel


target = -6.0

time.sleep(2)


axis.controller.input_pos = target


max_speed = 0.0
while abs(axis.pos_estimate - target) > 0.1:
    v = axis.vel_estimate * M_PER_TURN  * -1
    vturns = axis.vel_estimate
    if v > max_speed:
        max_speed = v
        max_speed_turns = vturns

print(f"Max speed: {max_speed_turns:.3f} turns/s")
print(f"Max speed: {max_speed:.3f} m/s")
time.sleep(1)


axis.controller.input_pos = 0.0
