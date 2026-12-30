import time
from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

PORT = "/dev/tty.usbmodem5C931506581"
ARM_ID = "charlie"

config = SO101FollowerConfig(port=PORT, id=ARM_ID, max_relative_target=5.0)
arm = SO101Follower(config)
arm.connect()

try:
    start = arm.get_observation()["shoulder_pan.pos"]
    print(f"start: {start:.1f} deg")

    for step in range(1, 21):
        arm.send_action({"shoulder_pan.pos": start + 0.5 * step})
        time.sleep(0.05)

    time.sleep(0.5)
    end = arm.get_observation()["shoulder_pan.pos"]
    print(f"end:   {end:.1f} deg")
finally:
    arm.disconnect() 