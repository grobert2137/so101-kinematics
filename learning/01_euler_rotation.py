import numpy as np
import matplotlib.pyplot as plt

# This script introduces the concept of Euler Rotation
#
# I not only shows what simple functions to compute rotation matricies look like, 
# but also how the order of rotations is applied.
#
# This is also where I first made my `plot_cf()` function, which takes a rotation matrix R, and plots it's frame 
# in a 3D MatPlotLib plot. It can also take a translation argument, where a list T can translate the coordinate frame
# from the origin to someother place on the plot. 

# Setup NumPy options
np.set_printoptions(precision=2, suppress=True)

def rz(psi):
        # Z-Y-X Euler Rotation
        c = np.cos(np.deg2rad(psi))
        s = np.sin(np.deg2rad(psi))

        r = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
        return r

def ry(theta):
    # Z-Y-X Euler Rotation
    c = np.cos(np.deg2rad(theta))
    s = np.sin(np.deg2rad(theta))

    r = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return r

def rx(phi):
    # Z-Y-X Euler Rotation
    c = np.cos(np.deg2rad(phi))
    s = np.sin(np.deg2rad(phi))
    
    r = np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    return r

def plot_cf(ax, M, T = [0, 0, 0]):
    '''Plot coordiante frame for rotation and translation matrix'''

    ax.plot([T[0], M[0, 0] + T[0]], [T[1], M[1, 0] + T[1]], [T[2], M[2, 0] + T[2]], 'r-', lw=3)
    ax.plot([T[0], M[0, 1] + T[0]], [T[1], M[1, 1] + T[1]], [T[2], M[2, 1] + T[2]], 'g-', lw=3)
    ax.plot([T[0], M[0, 2] + T[0]], [T[1], M[1, 2] + T[1]], [T[2], M[2, 2] + T[2]], 'b-', lw=3)

def plot_origin(ax, M, T = [0, 0, 0]):
    '''Plot coordiante frame for rotation and translation matrix'''

    ax.plot([T[0], M[0, 0] + T[0]], [T[1], M[1, 0] + T[1]], [T[2], M[2, 0] + T[2]], 'r--', lw=2)
    ax.plot([T[0], M[0, 1] + T[0]], [T[1], M[1, 1] + T[1]], [T[2], M[2, 1] + T[2]], 'g--', lw=2)
    ax.plot([T[0], M[0, 2] + T[0]], [T[1], M[1, 2] + T[1]], [T[2], M[2, 2] + T[2]], 'b--', lw=2)

def plot_link(ax, p0, p1):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], [p0[2], p1[2]], 'k-', lw=3)

def main():
    # Initial frame A
    A = np.identity(3)
    print("\nFrame A")
    print(A)

    # Apply Z rotation 
    B = A@rz(20)
    print("\nFrame B - Z Rotation")
    print(B)

    # Apply Y Rotation
    B = B@ry(30)
    print("\nFrame B - Y Rotation")
    print(B)

    # Apply X Rotation
    B = B@rx(10)
    print("\nFrame B - X Rotation")
    print(B)

    # Setup Plot
    fig = plt.figure(figsize=(8,8))
    ax = fig.add_subplot(111, projection='3d')

    # Plot the A frame
    plot_origin(ax, A)

    # Plot the Euler Rotated B frame
    plot_cf(ax, B)

    # Plot Naming Stuff
    ax.set_xlabel('X Axis'); 
    ax.set_ylabel('Y Axis'); 
    ax.set_zlabel('Z Axis')
    ax.set_title('ZYX Euler Rotation Example ')
    ax.set_xlim([-2, 2]); 
    ax.set_ylim([-2, 2]); 
    ax.set_zlim([0, 3])
    ax.view_init(elev=20., azim=45.) # Set a nice viewing angle
    plt.show()
    
if __name__ == "__main__":
    main()