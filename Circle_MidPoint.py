import matplotlib.pyplot as plt

def midpoint_circle(xc, yc, r):
    x = 0
    y = r
    d = 1 - r
    points = []

    while x <= y:
        # 8-way symmetry
        points.extend([
            (xc + x, yc + y), (xc - x, yc + y),
            (xc + x, yc - y), (xc - x, yc - y),
            (xc + y, yc + x), (xc - y, yc + x),
            (xc + y, yc - x), (xc - y, yc - x)
        ])
        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1

    return points

# Example usage
xc, yc, r = 0, 0, 15
mid_points = midpoint_circle(xc, yc, r)

# Plot
plt.figure(figsize=(6, 6))
plt.scatter([p[0] for p in mid_points], [p[1] for p in mid_points], color='blue', s=10)
plt.gca().set_aspect('equal', adjustable='box')
plt.title("Midpoint Circle Drawing")
plt.grid(True)
plt.show()

print("Midpoint Circle Points:", mid_points)
