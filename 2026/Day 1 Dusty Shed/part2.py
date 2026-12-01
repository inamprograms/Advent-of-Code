from collections import Counter

with open("./input.txt", "r") as f:
    ids = f.read().splitlines()
    
count = {}

for id in ids:
    count[id] = count.get(id, 0) + 1

# Sorting least 3 using soreted function
least_3 = sorted(count.items(), key=lambda x: x[1], reverse=True)[-3:]
least_3_keys = sorted(count, key=count.get, reverse=True)[-3:]

# Sorting least 3 using the collection counter
# count = Counter(ids)
# least_3 = count.most_common()[-3:]
# least_3_keys = [key for key, val in count.most_common()[-3:]]

# Calculatig the prodcut of least 3 keys
res = 1
for id in least_3_keys:
    res *= int(id)
      
print(least_3) 
print(res)