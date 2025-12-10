# with open("D:/Git Hub Repos/Advent of Code/2025/data.txt", "r" ) as file:
#     problems = file.read().strip().splitlines()
    
#     numbers = [list(nums.split()) for nums in problems[:len(problems) - 1]]
#     for nums in problems[:len(problems) - 1]: print(nums.split()) 
#     # print(numbers)
#     for c in range(len(numbers[0])- 1, -1, -1):
#         arr = []
#         for r in range(0, len(numbers)):
#             arr += [list(numbers[r][c])]
#             # print(list(numbers[r][c]))
#             print(arr)
#         break
#     ops = problems[-1].split()
    
# # 64 = [6, 4]
# # 23 = [2, 3]
# # 314 = [3, 1, 4]
# # print(total)


grid = [line.strip("\n") for line in open("D:/Git Hub Repos/Advent of Code/2025/data.txt")]
cols = list(zip(*grid))

groups = []
group = []

for col in cols:
    if set(col) == {" "}:
        groups.append(group)
        group = []
    else:
        group.append(col)

groups.append(group)

total = 0

for group in groups:
    total += eval(group[0][-1].join("".join(line[:-1]) for line in group))

print(total)