import numpy as np
import matplotlib.pyplot as plt

def plot_shape(ax, points, label, color):
    """Helper to plot a closed polygon."""
    x = np.append(points[:, 0], points[0, 0])
    y = np.append(points[:, 1], points[0, 1])
    ax.plot(x, y, color, label=label)

# Original Shape (Triangle)
shape = np.array([
    [0, 0],
    [2, 0],
    [1, 2]
])
shape_h = np.hstack((shape, np.ones((shape.shape[0], 1))))

fig, axs = plt.subplots(3, 2, figsize=(10, 12))
axs = axs.flatten()

# 1. Translation
translation_matrix1 = np.array([ [1, 0, 3],
                                 [0, 1, 2],
                                 [0, 0, 1] ])
translated1 = (translation_matrix1 @ shape_h.T).T[:, :2]

translation_matrix2 = np.array([ [1, 0, -2],
                                 [0, 1, 1],
                                 [0, 0, 1] ])  # NEW example
translated2 = (translation_matrix2 @ shape_h.T).T[:, :2]

plot_shape(axs[0], shape, "Original", 'b-')
plot_shape(axs[0], translated1, "Translated (3,2)", 'r-')
plot_shape(axs[0], translated2, "Translated (-2,1)", 'g-')
axs[0].set_title("Translation")
axs[0].legend()
axs[0].grid(True)

# 2. Scaling
scaling_matrix1 = np.array([ [2, 0, 0],
                             [0, 1.5, 0],
                             [0, 0, 1] ])
scaled1 = (scaling_matrix1 @ shape_h.T).T[:, :2]

scaling_matrix2 = np.array([ [0.5, 0, 0],
                             [0, 2, 0],
                             [0, 0, 1] ])  # NEW example
scaled2 = (scaling_matrix2 @ shape_h.T).T[:, :2]

plot_shape(axs[1], shape, "Original", 'b-')
plot_shape(axs[1], scaled1, "Scaled (x2, y1.5)", 'g-')
plot_shape(axs[1], scaled2, "Scaled (x0.5, y2)", 'm-')
axs[1].set_title("Scaling")
axs[1].legend()
axs[1].grid(True)

# 3. Shearing
shearing_matrix1 = np.array([ [1, 0.5, 0],
                              [0.2, 1, 0],
                              [0, 0, 1] ])
sheared1 = (shearing_matrix1 @ shape_h.T).T[:, :2]

shearing_matrix2 = np.array([ [1, -0.3, 0],
                              [0.4, 1, 0],
                              [0, 0, 1] ])  # NEW example
sheared2 = (shearing_matrix2 @ shape_h.T).T[:, :2]

plot_shape(axs[2], shape, "Original", 'b-')
plot_shape(axs[2], sheared1, "Sheared (x+0.5, y+0.2)", 'm-')
plot_shape(axs[2], sheared2, "Sheared (x-0.3, y+0.4)", 'r-')
axs[2].set_title("Shearing")
axs[2].legend()
axs[2].grid(True)

# 4. Rotation
theta1 = np.radians(45)
rotation_matrix1 = np.array([ [np.cos(theta1), -np.sin(theta1), 0],
                              [np.sin(theta1),  np.cos(theta1), 0],
                              [0, 0, 1] ])
rotated1 = (rotation_matrix1 @ shape_h.T).T[:, :2]

theta2 = np.radians(90)  # NEW example
rotation_matrix2 = np.array([ [np.cos(theta2), -np.sin(theta2), 0],
                              [np.sin(theta2),  np.cos(theta2), 0],
                              [0, 0, 1] ])
rotated2 = (rotation_matrix2 @ shape_h.T).T[:, :2]

plot_shape(axs[3], shape, "Original", 'b-')
plot_shape(axs[3], rotated1, "Rotated 45°", 'c-')
plot_shape(axs[3], rotated2, "Rotated 90°", 'y-')
axs[3].set_title("Rotation")
axs[3].legend()
axs[3].grid(True)

# 5. Reflection
reflection_matrix_x = np.array([ [1, 0, 0],
                                 [0, -1, 0],
                                 [0, 0, 1] ])
reflected_x = (reflection_matrix_x @ shape_h.T).T[:, :2]

reflection_matrix_y = np.array([ [-1, 0, 0],
                                 [0, 1, 0],
                                 [0, 0, 1] ])
reflected_y = (reflection_matrix_y @ shape_h.T).T[:, :2]

reflection_matrix_xy = np.array([ [-1, 0, 0],
                                  [0, -1, 0],
                                  [0, 0, 1] ])  # NEW example (across both axes)
reflected_xy = (reflection_matrix_xy @ shape_h.T).T[:, :2]

plot_shape(axs[4], shape, "Original", 'b-')
plot_shape(axs[4], reflected_x, "Reflected X-axis", 'y-')
plot_shape(axs[4], reflected_y, "Reflected Y-axis", 'r-')
plot_shape(axs[4], reflected_xy, "Reflected XY-axis", 'g-')
axs[4].set_title("Reflection")
axs[4].legend()
axs[4].grid(True)
axs[4].axis('equal')

# Hide last empty subplot
axs[5].axis('off')

plt.tight_layout()
plt.show()
