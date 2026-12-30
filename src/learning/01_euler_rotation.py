import numpy as np
import matplotlib.pyplot as plt

# Setup NumPy options
np.set_printoptions(precision=3, suppress=True)

def plot_cf(ax, M, T = [0, 0, 0]):
    '''Plot coordiante frame for rotation and translation matrix'''

    ax.plot([T[0], M[0, 0] + T[0]], [T[1], M[1, 0] + T[1]], [T[2], M[2, 0] + T[2]], 'r-', lw=3)
    ax.plot([T[0], M[0, 1] + T[0]], [T[1], M[1, 1] + T[1]], [T[2], M[2, 1] + T[2]], 'g-', lw=3)
    ax.plot([T[0], M[0, 2] + T[0]], [T[1], M[1, 2] + T[1]], [T[2], M[2, 2] + T[2]], 'b-', lw=3)

def plot_link(ax, p0, p1):
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], [p0[2], p1[2]], 'k-', lw=3)

def main():
    # Initial frame A
    A = np.identity(3)
    print("\nFrame A")
    print(A)

    # Apply Z rotation 
    B = rz(A, 20)
    print("\nFrame B - Z Rotation")
    print(B)

    # Apply Y Rotation
    B = ry(B, 30)
    print("\nFrame B - Y Rotation")
    print(B)

    # Apply X Rotation
    B = rx(B, 10)
    print("\nFrame B - X Rotation")
    print(B)

    # Setup Plot
    fig = plt.figure(figsize=(8,8))
    ax = fig.add_subplot(111, projection='3d')

    # Plot the A frame
    plot_cf(ax, A)

    #  # Plot the Translated A frame 
    plot_cf(ax, A, [0, 0, 3])

    plot_link(ax, [0, 0, 0], [0, 0, 3])

    # Plot Naming Stuff
    ax.set_xlabel('X Axis'); 
    ax.set_ylabel('Y Axis'); 
    ax.set_zlabel('Z Axis')
    ax.set_title('Title')
    ax.set_xlim([-3, 3]); 
    ax.set_ylim([-3, 3]); 
    ax.set_zlim([0, 4])
    ax.view_init(elev=20., azim=45.) # Set a nice viewing angle
    plt.show()
    
if __name__ == "__main__":
    main()