import matplotlib.pyplot as plt 
def midpoint_line(x1, y1, x2, y2): 
    points = [] 
    dx = x2 - x1 
    dy = y2 - y1 
    d = dy - (dx / 2)    
    x, y = x1, y1 
    points.append((float(f"{x:.2f}"), float(f"{y:.2f}"))) 
    while x < x2: 
        x += 1 
        if d < 0: 
            d = d + dy 
        else: 
            d = d + (dy - dx) 
            y += 1 
        points.append((float(f"{x:.2f}"), float(f"{y:.2f}"))) 
    return points 
x1, y1 = 6, 12 
x2, y2 = 15, 21 
points = midpoint_line(x1, y1, x2, y2) 
print("Calculated Points (Mid-Point Line Drawing):") 
for p in points: 
    print(p)   
plt.figure(figsize=(6,6)) 
x_vals = [p[0] for p in points] 
y_vals = [p[1] for p in points] 
plt.plot(x_vals, y_vals, marker='o', color='red') 
for i, (x, y) in enumerate(points): 
    label = f"P{i}({x},{y})"    
    plt.text(x + 0.05, y + 0.05, label, fontsize=9) 
plt.title("Mid-Point Line Drawing Algorithm") 
plt.xlabel("X-axis") 
plt.ylabel("Y-axis") 
plt.grid(True) 
plt.axis('equal') 
plt.show()    
