from functools import cache

devices = {}
for line in open("data.txt"):
    key, val = line.strip().split(": ")
    devices[key] = val.split()

@cache
def count(key, val):
    if key == val: return 1
    return sum(count(x, val) for x in devices.get(key, []))

print(
    count("svr", "dac") * count("dac", "fft") * count("fft", "out") \
  + count("svr", "fft") * count("fft", "dac") * count("dac", "out")
)