import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

# Grant Custom Functions
from so101.transforms import FK
from so101.draw import setup_axes, draw_arm

PORT = "/dev/tty.usbmodem5C931506581"
ARM_ID = "charlie"

def update(_):
    obs = arm.get_observation()

    dh = [
            [-obs["shoulder_pan.pos"], 116.6, 30.4, 90],
            [76.0 - obs["shoulder_lift.pos"], 0, 116.0, 0],
            [-73.8 - obs["elbow_flex.pos"], 0, 135.0, 0],
            [87.8 - obs["wrist_flex.pos"], 0, 0, 90],
            [-obs["wrist_roll.pos"], 159.2, 0, 0]
        ]

    ax.cla()
    setup_axes(ax)
    _, frames = FK.get_frames(dh, convention="standard")
    draw_arm(ax, frames)

if __name__ == "__main__":
    config = SO101FollowerConfig(port=PORT, id=ARM_ID, max_relative_target=5.0)
    arm = SO101Follower(config)

    try:
        arm.connect()
        arm.bus.disable_torque() # Disables torque for all servos, keeps encoders enabled

        fig = plt.figure(figsize=(8,8))
        ax = fig.add_subplot(111, projection='3d')
        ax.view_init(elev=20., azim=45) # Set viewing angle

        anim = FuncAnimation(fig, update, interval = 50, cache_frame_data=False)
        plt.show()

    finally:
        if arm.is_connected:
            arm.disconnect()
