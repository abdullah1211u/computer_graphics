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
translation_matrix = np.array([ [1, 0, 3],
                                [0, 1, 2],
                                [0, 0, 1] ])
translated = (translation_matrix @ shape_h.T).T[:, :2]
plot_shape(axs[0], shape, "Original", 'b-')
plot_shape(axs[0], translated, "Translated", 'r-')
axs[0].set_title("Translation")
axs[0].legend()
axs[0].grid(True)

# 2. Scaling
scaling_matrix = np.array([ [2, 0, 0],
                            [0, 1.5, 0],
                            [0, 0, 1] ])
scaled = (scaling_matrix @ shape_h.T).T[:, :2]
plot_shape(axs[1], shape, "Original", 'b-')
plot_shape(axs[1], scaled, "Scaled", 'g-')
axs[1].set_title("Scaling")
axs[1].legend()
axs[1].grid(True)

# 3. Shearing
shearing_matrix = np.array([ [1, 0.5, 0],
                             [0.2, 1, 0],
                             [0, 0, 1] ])
sheared = (shearing_matrix @ shape_h.T).T[:, :2]
plot_shape(axs[2], shape, "Original", 'b-')
plot_shape(axs[2], sheared, "Sheared", 'm-')
axs[2].set_title("Shearing")
axs[2].legend()
axs[2].grid(True)

# 4. Rotation (Counterclockwise 45°)
theta = np.radians(45)
rotation_matrix = np.array([ [np.cos(theta), -np.sin(theta), 0],
                             [np.sin(theta),  np.cos(theta), 0],
                             [0, 0, 1] ])
rotated = (rotation_matrix @ shape_h.T).T[:, :2]
plot_shape(axs[3], shape, "Original", 'b-')
plot_shape(axs[3], rotated, "Rotated", 'c-')
axs[3].set_title("Rotation (45°)")
axs[3].legend()
axs[3].grid(True)

# 5. Reflection (Original + X-axis & Y-axis)
# Reflection across X-axis
reflection_matrix_x = np.array([ [1, 0, 0],
                                 [0, -1, 0],
                                 [0, 0, 1] ])
reflected_x = (reflection_matrix_x @ shape_h.T).T[:, :2]

# Reflection across Y-axis
reflection_matrix_y = np.array([ [-1, 0, 0],
                                 [0, 1, 0],
                                 [0, 0, 1] ])
reflected_y = (reflection_matrix_y @ shape_h.T).T[:, :2]

# Plot Original + Reflections in one subplot
plot_shape(axs[4], shape, "Original", 'b-')
plot_shape(axs[4], reflected_x, "Reflected (X-axis)", 'y-')
plot_shape(axs[4], reflected_y, "Reflected (Y-axis)", 'r-')
axs[4].set_title("Reflection Across X-axis & Y-axis")
axs[4].legend()
axs[4].grid(True)
axs[4].axis('equal')  # Equal scale for X and Y

# Hide the last empty subplot
axs[5].axis('off')
plt.tight_layout()
plt.show()

