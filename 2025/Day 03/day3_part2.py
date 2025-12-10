# # I did brute force for part 1, and dynamic programming for part 2. The idea for the dynamic programming is that you can write a recursive brute force where you keep track of which digit you are considering and how many digits you've turned on so far. Then if you memoize that you get an efficient solution.

# # I had a couple issues today; wrong answer on part 1 (I misread and thought the digits had to be adjacent), and spent some time debugging on part 2 (initially I forgot to force it to use all 12 digits).

# import sys
# from collections import defaultdict, Counter

# DP = {}
# def F(line, i, used):
#     if i==len(line) and used==12:
#         return 0
#     if i==len(line):
#         return -10**20
#     key = (i,used)
#     if key in DP:
#         return DP[key]
#     ans = F(line, i+1, used)
#     if used < 12:
#         ans = max(ans, 10**(11-used)*int(line[i])+F(line, i+1, used+1))
#     DP[key] = ans
#     return ans


# D = sys.stdin.read()
# p1 = 0
# p2 = 0
# for line in D.splitlines():
#     DP = {}
#     p2 += F(line, 0, 0)

#     best = None
#     for i in range(len(line)):
#         for j in range(i+1, len(line)):
#             score = int(line[i]+line[j])
#             if best is None or score > best:
#                 best = score
#     p1 += best
# print(p1)
# print(p2)


total = 0

for line in open("data.txt"):
    bank = list(map(int, line.strip()))
    jolts = 0
    for index in range(11):
        digit = max(bank[:index - 11])
        bank = bank[bank.index(digit) + 1:]
        jolts = (jolts * 10) + digit
    jolts = (jolts * 10) + max(bank)
    total += jolts

print(total)