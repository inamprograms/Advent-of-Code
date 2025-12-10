ranges = []
ids = []
ranges_apart = set()
with open("D:/Git Hub Repos/Advent of Code/2025/data.txt", "r" ) as file:
    ranges, ids = file.read().split('\n\n')

ranges = [list(map(int, range_.split('-'))) for range_ in ranges.splitlines()]
ids = list(map(int, ids.splitlines()))

count = 0
for id in ids: 
    for low, high in ranges:
        if low <= id <= high:
            count += 1
            break
print(count)
    
# print(ids)
# print(ranges)
# for range_ in ranges:
#     s, e = range_.split('-')
#     s, e = int(s), int(e)
    
#     for i in range(s, e+1):
#         ranges_apart.add(i)
    
# count = 0    
# for id in ids:
#     id = int(id)
#     if id in ranges_apart:
#         count += 1

# print(count)