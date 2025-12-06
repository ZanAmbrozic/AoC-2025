with open("input.txt") as inputfile:
    rows = []
    raw = []
    for line in inputfile:
        rows.append(line.split())
        raw.append(line.strip("\n"))


# part 1
# the mighty/cursed eval() one-liner
print(sum(eval(column[-1].join(column[:-1])) for column in zip(*rows)))

# part 2
# no one-liner :(
number = 0
operator = None
res = 0
op = {"+": lambda x, y: x + y,
      "*": lambda x, y: x * y}

for column in zip(*raw):
    if all(" " == e for e in column):
        res += number
        number = 0
        operator = None
        continue

    if operator is None:
        operator = column[-1]
        number = 1 if operator == "*" else 0
    number = op[operator](number, int("".join(column[:-1])))

print(res + number)

