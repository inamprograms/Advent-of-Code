devices = {}
for line in open("data.txt"):
    key, val = line.strip().split(": ")
    devices[key] = val.split()

def count(key, val):
    if key == val: return 1
    return sum(count(x, val) for x in devices.get(key, []))

print(count("you", "out"))