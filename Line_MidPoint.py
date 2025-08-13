import matplotlib.pyplot as plt

def midpoint_line(x1, y1, x2, y2):
    points = []

    dx = x2 - x1
    dy = y2 - y1

    # Initial decision parameter
    d = dy - (dx / 2)
    x = x1
    y = y1

    points.append((x, y))

    # Loop until x reaches x2
    while x < x2:
        x += 1

        if d < 0:
            d = d + dy
        else:
            d = d + (dy - dx)
            y += 1

        points.append((x, y))

    return points


# Example usage
x1, y1 = 2, 3
x2, y2 = 12, 8

points = midpoint_line(x1, y1, x2, y2)

# Plotting the line
plt.figure(figsize=(6, 6))
plt.plot([p[0] for p in points], [p[1] for p in points], 'ro')  # red points
plt.plot([x1, x2], [y1, y2], 'b--', label='Ideal Line')  # ideal line
plt.title('Midpoint Line Drawing Algorithm')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.grid(True)
plt.legend()
plt.show()

# Print generated points
print("Generated Points:", points)
