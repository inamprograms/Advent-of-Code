with open("./input.txt", "r") as file:
    program = file.read().strip()

waypoints = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5 
}
curr = 'r'
dist = 0

for dest in program:
    dist += ((waypoints[dest] - waypoints[curr]) % 6) or 6        
    curr = dest
    
print(dist)