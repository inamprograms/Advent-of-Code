with open("./input.txt", 'r') as f:
    contents = f.read().splitlines()

grid = []
for line in contents:
    grid.append(list(line))
    
rows, cols = len(grid), len(grid[0])
count = 0
coordinates = []
seen = set()

for r in range(0, rows):
    for c in range(0, cols):
        if grid[r][c] == '#':
            coordinates.append((r, c))
            
for a in range(0, len(coordinates)):
    for b in range(a + 1, len(coordinates)):
        # Two candidate corners
        A = coordinates[a]
        B = coordinates[b]
        # Calculate the displacement vector
        dr = B[0] - A[0]
        dc = B[1] - A[1]
        vector = (dr, dc) # Displacement form A to B
        # Calculate perpendicular vectors
        p1 = (-dc, dr) # perpendicular vector in one direction
        p2 = (dc, -dr) # perpendicular vector in the opposite direction
        # Calculate the other two corners
        # C1 & D1 on one side of AB, while C2 & D2 on opposite side of AB
        C1 = (A[0] + p1[0], A[1] + p1[1])
        D1 = (B[0] + p1[0], B[1] + p1[1])
        C2 = (A[0] + p2[0], A[1] + p2[1])
        D2 = (B[0] + p2[0], B[1] + p2[1])
        
        if (0 <= A[0] < rows and 0 <= B[0] < rows and 0 <= C1[0] < rows and 0 <= D1[0] < rows) and 0 <= A[1] < cols and 0 <= B[1] < cols and 0 <= C1[1] < cols and 0 <= D1[1] < cols:
            if grid[A[0]][A[1]] == '#' and grid[B[0]][B[1]] == '#' and grid[C1[0]][C1[1]] == '#' and grid[D1[0]][D1[1]] == '#':
                square = tuple(sorted([A, B, C1, D1]))
                if square not in seen:
                    seen.add(square)
                    count += 1
        if (0 <= A[0] < rows and 0 <= B[0] < rows and 0 <= C2[0] < rows and 0 <= D2[0] < rows) and 0 <= A[1] < cols and 0 <= B[1] < cols and 0 <= C2[1] < cols and 0 <= D2[1] < cols:
            if grid[A[0]][A[1]] == '#' and grid[B[0]][B[1]] == '#' and grid[C2[0]][C2[1]] == '#' and grid[D2[0]][D2[1]] == '#':
                square = tuple(sorted([A, B, C2, D2]))
                if square not in seen:
                    seen.add(square)
                    count += 1
                    
print(count)