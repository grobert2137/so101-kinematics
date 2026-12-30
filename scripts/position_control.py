import time
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from so101.robot import Arm
from so101.draw import setup_axes, draw_arm
from so101.transforms import FK

PORT = "/dev/tty.usbmodem5C931506581"
ARM_ID = "charlie"

ZERO = np.zeros(5)

def dh_from_q(q):
    return [
        [-q[0],         116.6,  30.4, 90],
        [76.0 - q[1],     0,   116.0,  0],
        [-73.8 - q[2],    0,   135.0,  0],
        [87.8 - q[3],     0,     0,   90],
        [-q[4],         159.2,   0,    0],
    ]

def update(q_target):
    arm.send_q(q_target)          # one small step
    q = arm.get_q()               # where it really is

    ax.cla()
    setup_axes(ax)
    _, frames = FK.get_frames(dh_from_q(q), convention="standard")
    draw_arm(ax, frames)

arm = Arm(PORT, ARM_ID)
try:
    arm.connect()
    rest = arm.get_q()
    goal = ZERO

    path = np.vstack([
        np.linspace(rest, goal, 200),     # go there
        np.tile(goal, (40, 1)),           # hold about 2 s
        np.linspace(goal, rest, 200),     # come back
    ])

    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(111, projection="3d")
    ax.view_init(elev=20, azim=45)

    anim = FuncAnimation(fig, update, frames=path, interval=50, repeat=False, cache_frame_data=False)
    plt.show()                            # the arm moves while this is open

    arm.move_to(rest, seconds=8)          # in case you closed it early
finally:
    arm.disconnect()