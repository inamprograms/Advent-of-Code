# L68
# L30
# R48
# L5
# R60
# L55
# L1
# L99
# R14
# L82

# count = 0
# start = 50
# position = start
# with open("data.txt", "r") as file:
#     for line in file:
#         # print(line.strip()) 

#         direction = line[0]
#         distance = int(line[1:])
        
#         # 0 - start - 99
#         if direction == 'L':
#             print("Yes")
#         #    0 <- 50         51
#             position -= distance
#             if position < 0:
#                 position = 100 + position
#             if position == 0:
#                 count += 1
#         else:
#             # 50 -> 60       10
#             position += distance
#             if position > 99:
#                 position = position - 100
#             if position == 0:
#                 count += 1
# print(count)


count = 0
start = 50
position = start
with open("data.txt", "r") as file:
    for line in file:

        direction = line[0]
        distance = int(line[1:])
        
        if direction == 'L':
            position = (position - distance) % 100
            if position == 0:
                count += 1
        else:
            position = (position + distance) % 100
            if position == 0:
                count += 1
print(count)

# Use a simple data structure such as an array or a stack to keep track of the dial's position after each rotation.
# Iterate through the sequence of rotations and apply each rotation to the dial's position.
# Count the number of times the dial points at 0 and return the result as the password.