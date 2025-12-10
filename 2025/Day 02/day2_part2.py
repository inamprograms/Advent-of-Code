# Brute force again. Just try all possible numbers. In part 1, we try splitting each number in half, and 
# in part 2 we try all factors of the number's length (and, in keeping with the brute force theme, compute 
# those factors in the simplest way possible). This actually takes a few seconds for part 2, but that's tolerable.
ranges = []
with open("data.txt", "r") as file:
    for line in file:
        for interval in line.strip().split(","):
            if interval != "": ranges.append(interval)

def is_invalidID(id):
    
    id = str(id)
    for n in range(2, len(id) + 1):
        if len(id) % n == 0:
            res = True 
            chunk = len(id) // n # sz
            left = 0 # i 
            while left < len(id):
                if id[left: left + chunk] != id[:chunk]:
                    res = False
                left += chunk
            if res:
                return True
    return False
    
sum_of_invalid_ids = 0
for val in ranges:
    start, end = val.split("-")
    start = int(start)
    end = int(end)
    for id in range(start, end + 1):
        if is_invalidID(id):
            sum_of_invalid_ids += id
# print(sum_of_invalid_ids)

