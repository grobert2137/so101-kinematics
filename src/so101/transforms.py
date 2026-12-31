import numpy as np



class Rotation:
    @staticmethod
    def rz(psi):
            # Z-Y-X Euler Rotation
            c = np.cos(np.deg2rad(psi))
            s = np.sin(np.deg2rad(psi))
    
            r = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
            return r

    @staticmethod
    def ry(theta):
        # Z-Y-X Euler Rotation
        c = np.cos(np.deg2rad(theta))
        s = np.sin(np.deg2rad(theta))

        r = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
        return r

    @staticmethod
    def rx(phi):
        # Z-Y-X Euler Rotation
        c = np.cos(np.deg2rad(phi))
        s = np.sin(np.deg2rad(phi))
        
        r = np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
        return r

class RollPitchYaw:
    @staticmethod
    def get_R_xyz(m, phi, theta, psi):
        '''Rotate about base frame axis (fixed axis)'''

        # NOTE: I'm not sure about the validitity of this
        T = Rotation.rz(psi) @ Rotation.ry(theta) @ Rotation.rx(phi) @ m
        return T

class EulerAngles:
    @staticmethod
    def get_R_zyx(m, phi, theta, psi):
        '''Rotate about M's own axis (moving axis)'''

        # NOTE: I'm not sure about the validitity of this
        T = m @ Rotation.rz(psi) @ Rotation.ry(theta) @ Rotation.rx(phi)
        return T

class FK:
    @staticmethod
    def _compute_A_std(theta_i, d_i, a_i, alpha_i):
        '''Make A matricies from Standard DH parameters'''

        ct = np.cos(np.deg2rad(theta_i))
        ca = np.cos(np.deg2rad(alpha_i))
        st = np.sin(np.deg2rad(theta_i))
        sa = np.sin(np.deg2rad(alpha_i))

        arr = np.array([[ct, -st*ca, st*sa, a_i*ct], [st, ct*ca, -ct*sa, a_i*st], [0, sa, ca, d_i], [0, 0, 0, 1]])
        return arr

    @staticmethod
    def _compute_A_mod(alpha_i_minus_1, a_i_minus_1, d_i, theta_i):
        '''Make A matricies from Modified DH parameters'''

        ct = np.cos(np.deg2rad(theta_i))
        ca = np.cos(np.deg2rad(alpha_i_minus_1))
        st = np.sin(np.deg2rad(theta_i))
        sa = np.sin(np.deg2rad(alpha_i_minus_1))

        arr = np.array([[ct, -st, 0, a_i_minus_1], [st*ca, ct*ca, -sa, -sa*d_i], [st*sa, ct*sa, ca, ca*d_i], [0, 0, 0, 1]])
        return arr

    @staticmethod
    def get_frames(dh, convention = "standard"):
        if convention == "standard":
            compute_A = FK._compute_A_std
        elif convention == "modified":
            compute_A = FK._compute_A_mod
        else:
            raise ValueError(f"Convention must be 'standard' of 'modified', got {convention}.")

        T = np.identity(4)

        frames = [T]
        for row in dh:
            T = T @ compute_A(*row)
            frames.append(T)
        return T, frames

class Jacobian:
    def T_to_RP(frames):
        R = []
        P = []
        for frame in frames:
            R.append(frame[:3, :3])
            P.append(frame[:3, 3])
        return R, P

    def compute_J_ugly_method(frames):
        R, P = Jacobian.T_to_RP(frames)

        tool = P[-1]

        Z = [matrix[:, 2] for matrix in R]
    
        J = np.vstack([np.column_stack([np.cross(Z[0], (P[-1]-P[0])), np.cross(Z[1],(P[-1]-P[1])), np.cross(Z[2],(P[-1]-P[2])), np.cross(Z[3],(P[-1]-P[3])), np.cross(Z[4],(P[-1]-P[4]))]),
                      np.column_stack([Z[0],    Z[1],   Z[2],   Z[3],   Z[4]])])

        return J

class IK:
    None
