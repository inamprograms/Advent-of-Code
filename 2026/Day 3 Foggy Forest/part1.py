with open("./input.txt", 'r') as f:
    contents = f.read().splitlines()

grid = []
for line in contents:
    grid.append(list(line))
    
rows, cols = len(grid), len(grid[0])
count = 0
for r in range(0, rows):
    for c in range(0, cols):
        top_left = grid[r][c]
        if top_left == '#':
            d = 1
           
            while (r + d < rows) and (c + d < cols):
                top_right = grid[r][c + d]
                buttom_left = grid[r + d][c]
                buttom_right = grid[r + d][c + d]
                
                if top_right == '#' and buttom_left == '#' and buttom_right == '#':
                    count += 1
                d += 1
            
print(count)