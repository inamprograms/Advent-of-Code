file = open("2024/input.txt")

known = {}
for line in file:
    if line.isspace(): break
    wire, value = line.split(": ")
    known[wire] = int(value)

formulas = {}
for line in file:
    w1, op, w2, out = line.replace(" -> ", " ").split()
    formulas[out] = (op, w1, w2)

operators = {
    "OR": lambda x, y: x | y,
    "AND": lambda x, y: x & y,
    "XOR": lambda x, y: x ^ y,
}

def calc(wire):
    if wire in known: return known[wire]
    op, w1, w2 = formulas[wire]
    known[wire] = operators[op](calc(w1), calc(w2))
    return known[wire]

z = []
i = 0
while True:
    key = "z" + str(i).rjust(2, "0")
    if key not in formulas: break
    z.append(calc(key))
    i+= 1

print(int("".join(map(str, z[::-1])), 2))