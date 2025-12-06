import re
from math import log10

def is_valid(x):
    n_digits = int(log10(x))+1

    if n_digits % 2 != 0:
        return False

    n_digits = n_digits / 2

    return (x // 10**n_digits) == (x % 10**n_digits)


def is_valid_p2(x):
    sx = str(x)
    l = len(sx)
    for n in range(1, l // 2 + 1):
        if l % n != 0:
            continue

        gen = (sx[i:i + n] for i in range(0, l, n))
        prev = next(gen)
        for curr in gen:
            if prev != curr:
                break
        else:
            return True

    return False

# part 1
file = open("input.txt")
line = file.read()
file.close()

res1 = 0
res2 = 0
for interval in line.strip().split(","):
    a, b = interval.split("-")

    for i in range(int(a), int(b)+1):
        res1 += is_valid(i) * i  # part 1
        res2 += is_valid_p2(i) * i  # part 2
        pass

print(res1)
print(res2)
