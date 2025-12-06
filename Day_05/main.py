intervals = set()

adding = True
res = 0
for line in open("input.txt"):
    line = line.strip()

    if not line:
        adding = False
        continue

    if adding:
        a, b = line.split("-")
        a, b = int(a), int(b)

        # merging intervals (otherwise my computer runs out of memory ಠ_ಠ)
        for c, d in intervals.copy():
            if d < a or b < c:
                continue
            if c <= a and b <= d:
                break

            intervals.remove((c, d))
            a = min(a, c)
            b = max(b, d)

        else:
            intervals.add((a, b))

        continue

    x = int(line)
    for a, b in intervals:
        if a <= x <= b:
            res += 1
            break

print(res)  # part 1
print(sum(b - a + 1 for a, b in intervals))  # part 2