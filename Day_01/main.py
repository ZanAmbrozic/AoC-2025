
# part 1
res = 0
num = 50
rot_mul = {"L": -1, "R": 1}
for line in open("input.txt"):
    rot, clicks = line[0], int(line[1:])
    num += rot_mul[rot] * (clicks % 100)
    if num > 99:
        num -= 100
    elif num < 0:
        num += 100

    res += (num == 0)

print(res)


# part 2
res = 0
num = 50
rot_mul = {"L": -1, "R": 1}
for line in open("input.txt"):
    rot, clicks = line[0], int(line.strip()[1:])
    res += clicks // 100
    prev = num
    num += rot_mul[rot] * (clicks % 100)
    
    if (num == 0 or num == 100) and prev != 0:
        num = 0
        res += 1
        continue

    if num > 100:
        num -= 100
        res += 1
    elif num < 0:
        num += 100
        if prev != 0:
            res += 1


print(res)