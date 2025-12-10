grid = []
with open("../data.txt", "r") as file:
    for line in file:
        grid.append(list(line.strip()))
      
def check(grid, r, c):
    n = 0
    rows = len(grid)
    cols = len(grid[0])
    
    if c < cols-1 and grid[r][c+1] == "@": n +=  1 # right
    if c > 0 and grid[r][c-1] == "@": n +=  1 # left
    if r > 0 and grid[r-1][c] == "@": n +=  1 # top
    if r < rows-1 and grid[r+1][c] == "@": n +=  1 # down
    if r > 0 and c > 0 and grid[r-1][c-1] == "@": n += 1 # Top-Left
    if r > 0 and c < cols-1 and grid[r-1][c+1] == "@": n += 1 # Top-Right
    if r < rows-1 and c > 0 and grid[r+1][c-1] == "@": n += 1 # Bottom-Left
    if r < rows-1 and c < cols-1 and grid[r+1][c+1] == "@": n += 1 # Bottom-Right

    return n

count = 0
for r in range(0, len(grid)):
    for c in range(0, len(grid[0])):
        if grid[r][c] == ".": continue
        if check(grid, r, c) < 4:
            count += 1
            
print(count)
        