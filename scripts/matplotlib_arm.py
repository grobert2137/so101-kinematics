import matplotlib.pyplot as plt
import numpy as np
import matplotlib.animation as animation

fig, ax = plt.subplots()


# Physics Constants
g = -9.81
v0 = -12


# Create Time array
t = np.linspace(0, 2, 40)

# Time function
z = g * t**2 / 2 + v0 * t

scatter = ax.scatter(t[0], z[0])
line = ax.plot(t[0], z[0])

ax.set(xlim = (0, 4), ylim = (-4, 10))

x = np.array([2, 4])
y = np.array([2, 4])
plt.plot(x, y)
plt.show()

def update(frame):
    
    return (scatter, line)

ani = animation.FuncAnimation(fig=fig, func=update, frames=40, interval=3)
plt.show()

