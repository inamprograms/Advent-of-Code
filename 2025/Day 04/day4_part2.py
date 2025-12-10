grid = []
with open("D:/Git Hub Repos/Advent of Code/2025/data.txt", "r") as file:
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

def rem(rolls_removed):
    for (r, c) in rolls_removed:
        grid[r][c] = '.'
    
count = 0

while True:
    rolls_removed = set()
    for r in range(0, len(grid)):
        for c in range(0, len(grid[0])):
            if grid[r][c] == ".": continue
            rolls_n = check(grid, r, c)
            # print("rolls: ",rolls_n)
            if rolls_n < 4:
                count += 1
                rolls_removed.add((r, c))         
            # if rolls_n > 0: 
            #     flag = True
            #     # print("aya")
            #     break
        
    rem(rolls_removed)
    print(count)
    # if count == 43 : break
# print(rolls_removed)
# print(grid)
# print(count)
        