ranges = []
ids = []
ranges_apart = set()
with open("D:/Git Hub Repos/Advent of Code/2025/data.txt", "r" ) as file:
    ranges = file.read()

ranges = [list(map(int, range_.split('-'))) for range_ in ranges.splitlines()]
ranges.sort()
count = 0
prev = None
for low, high in ranges:
    if prev is None:
        prev = (low, high)
    elif prev[1] < low:
        count += prev[1] - prev[0] + 1
        prev = (low, high)
    else:
        prev = (prev[0], max(prev[1], high))
count +=  prev[1] - prev[0] + 1

print(count)

