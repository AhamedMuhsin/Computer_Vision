# 3D Transformation: Translation, Scaling, and Rotation
import matplotlib.pyplot as plt
import numpy as np

def translation(tx,ty,tz):
    return np.array([
        [1,0,0,tx],
        [0,1,0,ty],
        [0,0,1,tz],
        [0,0,0,1],
    ],dtype=float)

def scaling(sx,sy,sz):
    return np.array([
        [sx,0,0,0],
        [0,sy,0,0],
        [0,0,sz,0],
        [0,0,0,1],
    ],dtype=float)

def rotation_x(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([
        [1, 0, 0, 0],
        [0, c, -s, 0],
        [0, s, c, 0],
        [0, 0, 0, 1],
    ], dtype=float)

def rotation_y(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([
        [c, 0, s, 0],
        [0, 1, 0, 0],
        [-s, 0, c, 0],
        [0, 0, 0, 1],
    ], dtype=float)

def rotation_z(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([
        [c, -s, 0, 0],
        [s, c, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ], dtype=float)

initial_points = np.array([
    [2],
    [1],
    [1],
    [1],
],dtype=float)

t = translation(2,3,4)
s = scaling(2,2,2)

theta = np.pi /4
rx = rotation_x(theta)
ry = rotation_y(theta)
rz = rotation_z(theta)

tranlated_points = t @ initial_points
scaled_points = s @ initial_points
rotated_points_x = rx @ initial_points
rotated_points_y = ry @ initial_points
rotated_points_z = rz @ initial_points

x1, y1, z1 = initial_points[0,0], initial_points[1,0], initial_points[2,0]
x2, y2, z2 = tranlated_points[0,0], tranlated_points[1,0], tranlated_points[2,0]
x3, y3, z3 = scaled_points[0,0], scaled_points[1,0], scaled_points[2,0]
x4, y4, z4 = rotated_points_x[0,0], rotated_points_x[1,0], rotated_points_x[2,0]
x5, y5, z5 = rotated_points_y[0,0], rotated_points_y[1,0], rotated_points_y[2,0]
x6, y6, z6 = rotated_points_z[0,0], rotated_points_z[1,0], rotated_points_z[2,0]

fig = plt.figure(figsize=(8, 7))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(x1, y1, z1, color='red', label='Initial Point')
ax.scatter(x2, y2, z2, color='blue', label='Translated Point')
ax.scatter(x3, y3, z3, color='green', label='Scaled Point')
ax.scatter(x4, y4, z4, color='orange', label='Rotated Point (X-axis)')
ax.scatter(x5, y5, z5, color='purple', label='Rotated Point (Y-axis)')
ax.scatter(x6, y6, z6, color='cyan', label='Rotated Point (Z-axis)')

ax.plot3D([x1, x2], [y1, y2], [z1, z2], 'b--', label='Translation')
ax.plot3D([x1, x3], [y1, y3], [z1, z3], 'g--', label='Scaling')
ax.plot3D([x1, x4], [y1, y4], [z1, z4], 'orange', linestyle='--', label='Rotation X')
ax.plot3D([x1, x5], [y1, y5], [z1, z5], 'purple', linestyle='--', label='Rotation Y')
ax.plot3D([x1, x6], [y1, y6], [z1, z6], 'cyan', linestyle='--', label='Rotation Z')

ax.set_xlabel('X-axis')
ax.set_ylabel('Y-axis')
ax.set_zlabel('Z-axis')

ax.set_title('3D Transformation: Translation, Scaling, and Rotation')
ax.legend()
plt.show()