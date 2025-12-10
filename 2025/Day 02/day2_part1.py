ranges = []
with open("data.txt", "r") as file:
    for line in file:
        for interval in line.strip().split(","):
            if interval != "": ranges.append(interval)

def is_invalidID(id):
    
    res = True
    id = str(id)
    
    if len(id) % 2 != 0:
        return False
    
    left = 0
    mid = len(id) // 2
    right = mid
    
    # while right < len(id):
    #     if id[left] == id[right]:
    #         left += 1
    #         right += 1
    #         continue
   
    #     res = False
    #     break
    
    res  = id[left:mid] == id[mid:]
    return res
    
sum_of_invalid_ids = 0
for val in ranges:
    start, end = val.split("-")
    start = int(start)
    end = int(end)
    for id in range(start, end + 1):
        if (is_invalidID(id)):
            sum_of_invalid_ids += id
print(sum_of_invalid_ids)
