import time
from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

config = SO101FollowerConfig(
    port="/dev/ttyACM0",
    id="my_follower",          # must match the id you calibrated with
    max_relative_target=10.0,  # safety: limit per-step movement
)
robot = SO101Follower(config)
robot.connect()

try:
    obs = robot.get_observation()
    print(obs)  # current joint positions

    target = {
        "shoulder_pan.pos": 0.0,
        "shoulder_lift.pos": -45.0,
        "elbow_flex.pos": 90.0,
        "wrist_flex.pos": 0.0,
        "wrist_roll.pos": 0.0,
        "gripper.pos": 50.0,
    }
    for _ in range(100):           # send repeatedly; max_relative_target steps toward it
        robot.send_action(target)
        time.sleep(1 / 30)
finally:
    robot.disconnect()             # releases the port (and torque) cleanly