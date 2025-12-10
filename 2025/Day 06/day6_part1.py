with open("D:/Git Hub Repos/Advent of Code/2025/data.txt", "r" ) as file:
    problems = file.read().strip().splitlines()
    
    numbers = [ list(map(int, nums.split())) for nums in problems[:len(problems) - 1]]
    ops = problems[-1].split()
    
    total = 0
    for c in range(0, len(numbers[0])):
        op =  ops[c]
        if op == '+':
            res = 0
        else:
            res = 1
        for r in range(0, len(numbers)):
            if op == "+":
                res += numbers[r][c]
            else:
                res *= numbers[r][c]
        total += res
    
print(total)