ratings = []
with open("data.txt", "r") as file:
    for line in file:
        line = line.strip()
        bank = []
        for i in range(0, len(line)):
            bank.append(int(line[i]))
        ratings.append(bank)

total = 0

for bank in ratings:
    largest_jol = -1
    for b1 in range(0, len(bank) - 1):
        for b2 in range(b1+1, len(bank)):
            jol= bank[b1] * 10 + bank[b2]
            
            if jol > largest_jol:
                largest_jol = jol
    total += largest_jol
    
print(total)


# total = 0

# for line in open(0):
#     bank = list(map(int, line.strip()))
#     tens = max(bank[:-1])
#     ones = max(bank[bank.index(tens) + 1:])
#     total += tens * 10 + ones

# print(total)