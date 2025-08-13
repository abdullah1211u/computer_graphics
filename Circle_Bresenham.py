import matplotlib.pyplot as plt

def bresenham_circle(xc, yc, r):
    x = 0
    y = r
    d = 3 - 2 * r
    points = []

    while y >= x:
        # 8-way symmetry
        points.extend([
            (xc + x, yc + y), (xc - x, yc + y),
            (xc + x, yc - y), (xc - x, yc - y),
            (xc + y, yc + x), (xc - y, yc + x),
            (xc + y, yc - x), (xc - y, yc - x)
        ])
        if d < 0:
            d += 4 * x + 6
        else:
            d += 4 * (x - y) + 10
            y -= 1
        x += 1

    return points

# Example usage
xc, yc, r = 0, 0, 15
bres_points = bresenham_circle(xc, yc, r)

# Plot
plt.figure(figsize=(6, 6))
plt.scatter([p[0] for p in bres_points], [p[1] for p in bres_points], color='red', s=10)
plt.gca().set_aspect('equal', adjustable='box')
plt.title("Bresenham's Circle Drawing")
plt.grid(True)
plt.show()

print("Bresenham's Circle Points:", bres_points)
