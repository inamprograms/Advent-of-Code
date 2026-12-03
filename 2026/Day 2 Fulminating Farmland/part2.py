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

program = list(program)
curr = 'r'
res = 0

while len(program) > 0:
    max_dist = -1
    next_ins = ''
    for ins in program:
        distance = ((waypoints[ins] - waypoints[curr]) % 6) or 6
        if max_dist < distance:
            max_dist = distance
            next_ins = ins

    program.remove(next_ins)
    curr = next_ins
    res += max_dist

print(res)