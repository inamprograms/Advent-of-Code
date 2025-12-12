red_points = []
for line in open("data.txt"):
    red_points += [list(map(int, line.split(',')))]

largest_area = -1
for i, (x1, y1) in enumerate(red_points):
    for x2, y2 in red_points[:i]:
        area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
        largest_area = max(area, largest_area)

print(largest_area)