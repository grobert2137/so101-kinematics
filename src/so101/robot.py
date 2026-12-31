import time
import numpy as np
from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

class Arm:
    JOINTS = ["shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll"]

    def dh_from_q(q):
        return [
            [-q[0],         116.6,  30.4, 90],
            [76.0 - q[1],     0,   116.0,  0],
            [-73.8 - q[2],    0,   135.0,  0],
            [87.8 - q[3],     0,     0,   90],
            [-q[4],         159.2,   0,    0],
        ]

    def __init__(self, port, arm_id):
        config = SO101FollowerConfig(port=port, id=arm_id, max_relative_target=15.0, position_p_coefficient=32)
        self.robot = SO101Follower(config)

    def connect(self):
        self.robot.connect()

    def disconnect(self):
        if self.robot.is_connected:
            self.robot.disconnect()

    def get_q(self):
        obs = self.robot.get_observation()
        return np.array([obs[f"{j}.pos"] for j in self.JOINTS])

    def send_q(self, q):
        self.robot.send_action({f"{j}.pos": float(a) for j, a in zip(self.JOINTS, q)})

    def move_to(self, q_goal, seconds=5.0, rate=50):
        q_start = self.get_q()
        q_goal = np.array(q_goal, dtype=float)
        steps = int(seconds * rate)
        for i in range(1, steps + 1):
            self.send_q(q_start + (i / steps) * (q_goal - q_start))
            time.sleep(1 / rate)