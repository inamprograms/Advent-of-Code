from collections import Counter

with open("./input.txt", "r") as f:
    ids = f.read().splitlines()
    
count = {}

# Raw logic to count ids 
# for id in ids:
#     if id in count:
#         count[id] += 1
#     else:
#         count[id] = 1

# Count ids using get method
for id in ids:
    count[id] = count.get(id, 0) + 1

# Sorting top 3 using soreted function
# top_3 = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]
# top_3_keys = sorted(count, key=count.get, reverse=True)[:3]

# Sorting top 3 using the collection counter
count = Counter(ids)
# top_3 = count.most_common(3)
top_3_keys = [key for key, val in count.most_common(3)]

# calculatig the prodcut of top 3 keys
res = 1
for id in top_3_keys:
    res *= int(id)  
  
print(res)