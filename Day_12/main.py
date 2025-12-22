import re

added = 0
number = 0
buffer = ""
shapes = {}
areas = {}
res = 0
for line in open("input.txt"):
    line = line.strip()
    if added >= 6:
        area, *numbers = line.split()
        a, b = area[:-1].split("x")
        area = int(a) * int(b)
        test_area = sum(int(n) * areas[i] for i, n in enumerate(numbers))

        res += test_area < area
        continue

    if len(line) == 0:
        shapes[number] = buffer.strip()
        areas[number] = sum(char == "#" for char in buffer)
        buffer = ""
        added += 1
        continue

    if line[:-1].isdigit():
        number = int(line[:-1])
        continue

    buffer += line + "\n"

print(res)
