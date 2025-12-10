from collections import deque 

grid = []
with open("D:/Git Hub Repos/Advent of Code/2025/data.txt", "r") as file:
    for line in file:
        grid += [list(line.strip())]

# print(grid)
start = ()
for r in range(0, len(grid)):
    for c in range(0, len(grid[0])):
        if grid[r][c] == "S":
            start = (r, c)
            break
# print(start)

beams = deque([start])
seen = {start}

def add(r, c):
    if (r, c) in seen: return
    seen.add((r, c))
    beams.append((r, c))
       
count = 0 
while len(beams) > 0:
    r, c = beams.popleft()
    if grid[r][c] == '.' or grid[r][c] == 'S':
        if r == len(grid) - 1: continue
        add(r + 1, c)
        # if (r + 1, c) not in seen:
        #     beams.append((r + 1, c))
        #     seen.add((r + 1, c))
    elif grid[r][c] == '^':
        count += 1
        add(r, c - 1)
        add(r, c + 1)
        # beams.append((r, c - 1))
        # beams.append((r, c + 1))
    
print(count)
