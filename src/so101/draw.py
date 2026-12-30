import numpy as np

def _plot_cf(ax, T, l):
    '''Plot coordianate frame from transformation matrix'''

    ax.plot([T[0, 3], T[0, 3] + l*T[0, 0]], [T[1, 3], T[1, 3] + l*T[1, 0]], [T[2, 3], T[2, 3] + l*T[2, 0]], 'r-', lw=2)
    ax.plot([T[0, 3], T[0, 3] + l*T[0, 1]], [T[1, 3], T[1, 3] + l*T[1, 1]], [T[2, 3], T[2, 3] + l*T[2, 1]], 'g-', lw=2)
    ax.plot([T[0, 3], T[0, 3] + l*T[0, 2]], [T[1, 3], T[1, 3] + l*T[1, 2]], [T[2, 3], T[2, 3] + l*T[2, 2]], 'b-', lw=2)

def _plot_link(ax, M1, M2, w):
    '''Plot link from Frame M1 to Frame M2'''

    ax.plot([M1[0, 3], M2[0, 3]], [M1[1, 3], M2[1, 3]], [M1[2, 3], M2[2, 3]], 'k-', lw=w)

def setup_axes(ax):
    '''Setup Axes to view robot'''

    ax.set_xlabel('X Axis (mm)'); 
    ax.set_ylabel('Y Axis (mm)'); 
    ax.set_zlabel('Z Axis (mm)')
    ax.set_title('6-DOF Robotic Arm Forward Kinematics')
    ax.set_xlim([-500, 500]); 
    ax.set_ylim([-500, 500]); 
    ax.set_zlim([0, 750])

def draw_arm(ax, frames):
    for T in frames:
        _plot_cf(ax, T, 50)

    for T_prev, T_next in zip(frames, frames[1:]):
        _plot_link(ax, T_prev, T_next, 3)

def make_cylinder(fig, ax, radius, height, ):
    theta = np.linspace(0, 2 * np.pi, 50)
    z = np.linspace(0, height, 20)
    theta, z = np.meshgrid(theta, z)

    x = radius * np.cos(theta)
    y = radius * np.sin(theta)

    ax.plot_surface(x, y, z, color='steelblue', alpha=0.7)

    # Top and bottom caps
    r = np.linspace(0, radius, 2)
    t = np.linspace(0, 2 * np.pi, 50)
    r, t = np.meshgrid(r, t)
    for h in (0, height):
        ax.plot_surface(r * np.cos(t), r * np.sin(t), np.full_like(r, h),
                        color='steelblue', alpha=0.7)

    # How to rotate it
    R = np.array([[1, 0,  0],
                [0, 0, -1],
                [0, 1,  0]])       # 90° about x
    p = np.array([1, 0, 0])

    pts = np.stack([x.ravel(), y.ravel(), z.ravel()])   # 3 × N
    X, Y, Z = (R @ pts + p.reshape(3, 1)).reshape(3, *x.shape)

    ax.plot_surface(X, Y, Z, color='orange', alpha=0.7)
