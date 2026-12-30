import time
from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

PORT = "/dev/tty.usbmodem5C931506581"
ARM_ID = "charlie"

config = SO101FollowerConfig(port=PORT, id=ARM_ID, max_relative_target=5.0)
arm = SO101Follower(config)
arm.connect()
arm.bus.disable_torque() # Disables torque for all motors

try:
    print(f"Printing Angles")

    while (KeyboardInterrupt):

        # get_oberservation() gets a dictionary of the the current joint positions
        shoulder_pan = arm.get_observation()["shoulder_pan.pos"]
        shoulder_lift = arm.get_observation()["shoulder_lift.pos"]
        elbow_flex = arm.get_observation()["elbow_flex.pos"]
        wrist_flex = arm.get_observation()["wrist_flex.pos"]
        wrist_roll = arm.get_observation()["wrist_roll.pos"]

        print(f"s_pan: {shoulder_pan:.1f}, s_lift: {shoulder_lift:.1f}, e_flex: {elbow_flex:.1f}, w_flex: {wrist_flex:.1f}, w_roll: {wrist_roll:.1f}", end="\r")  
        time.sleep(0.5)

finally:
    arm.disconnect() 