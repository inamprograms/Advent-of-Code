from functools import cache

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

@cache
def solve(r, c):
    if r >= len(grid): return 1
    
    if grid[r][c] == '.' or grid[r][c] == 'S':
        return solve(r + 1, c)
    elif grid[r][c] == '^':
        return solve(r, c - 1) + solve(r, c + 1)

print(solve(*start))


