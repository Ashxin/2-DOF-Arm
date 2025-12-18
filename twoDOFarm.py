import numpy as np
import matplotlib.pyplot as plt

L1 = 1.0
L2 = 0.7

angles = [0, 30, 60]

plt.figure()
for theta1 in angles:
    for theta2 in angles:
        t1 = np.deg2rad(theta1)
        t2 = np.deg2rad(theta2)
        
        x1 = L1 * np.cos(t1)
        y1 = L1 * np.sin(t1)
        
        x2 = x1 + L2 * np.cos(t1 + t2)
        y2 = y1 + L2 * np.sin(t1 + t2)
        
        plt.plot([0, x1, x2], [0, y1, y2], '-o')

plt.axis('equal')
plt.grid()
plt.title("2‑DOF Robot Arm Forward Kinematics")
plt.show()