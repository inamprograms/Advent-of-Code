# count = 0
# position = 50 #dial
# with open("data.txt", "r") as file:
#     for line in file:

#         direction = line[0]
#         distance = int(line[1:])
        
#         if direction == 'L':
#             div, mod = divmod((-distance), -100)
#             count += div
#             if position != 0 and position + (-distance) <= 0:
#                 count += 1
#         else:
#             div, mod = divmod(distance, 100)
#             count += div
#             if position + distance >= 100:
#                 count += 1
                
#         position = (position + distance) % 100
#         if position == 0:
#             count += 1
# print(count)

instructions = [int(line.strip().replace("L", "-").replace("R", "")) for line in open("data.txt")]
dial = 50
count = 0

for turn in instructions:
    if turn < 0:
        div, mod = divmod(turn, -100)
        count += div
        if dial != 0 and dial + mod <= 0:
            count += 1
    else:
        div, mod = divmod(turn, 100)
        count += div
        if dial + mod >= 100:
            count += 1

    dial = (dial + turn) % 100

print(count)