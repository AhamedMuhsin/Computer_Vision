# 2D Transformation: Translation and Scaling
import matplotlib.pyplot as plt
import numpy as np

def translation(tx,ty):
    return np.array([
        [1,0,tx],
        [0,1,ty],
        [0,0,1],
    ],dtype=float)

def scaling(sx,sy):
    return np.array([
        [sx,0,0],
        [0,sy,0],
        [0,0,1],
    ],dtype=float)

initial_points = np.array([
    [2],
    [1],
    [1],
],dtype=float)

t = translation(2,3)
s = scaling(2,3)

translated_points = t @ initial_points
scaled_points = s @ translated_points

x1, y1 = initial_points[0,0], initial_points[1,0]
x2, y2 = translated_points[0,0], translated_points[1,0]
x3, y3 = scaled_points[0,0], scaled_points[1,0]

plt.figure(figsize=(6, 6))
plt.scatter(x1, y1, color='red', label='Initial Point')
plt.scatter(x2, y2, color='blue', label='Translated Point')
plt.scatter(x3, y3, color='green', label='Scaled Point')

plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.axvline(x=0, color='black')
plt.axhline(y=0, color='black')
plt.grid(True,alpha=0.5, linestyle='--')
plt.axis('equal')
plt.legend()
plt.title('2D Transformation: Translation and Scaling')
plt.show()