# my first solution to part 1, generalised it with help from part 2
def get_max_jotlage(line):
    a, b = 0, 1

    for i, char in enumerate(line[1:-1]):
        i = i + 1
        char = int(char)
        at_a = int(line[a])
        at_b = int(line[b])
        if at_a < char:
            a = i
            b = i + 1
            continue
        if at_b < char <= at_a:
            b = i
            continue

    at_b = int(line[b])
    if at_b < (x:=int(line[-1])):
        at_b = x
    return 10 * int(line[a]) + at_b

# my first solution to part 2, generalised it below
def get_max_jotlage2(line):
    max_vals = []
    arr = list(map(int, line))

    a = 0
    b = len(arr) - 11
    for i in range(0, 12):
        max_val = max(arr[a:b])
        max_i = arr[a:b].index(max_val) + a

        max_vals.append(max_val)
        a = max_i + 1
        b += 1

    return int("".join(list(map(str, max_vals))))


# line is line of input
# n is the number of batteries that need to be turned on
def get_max_jotlage_general(line, n):
    max_vals = []
    arr = list(map(int, line))

    a = 0
    b = len(arr) - n + 1
    for i in range(0, n):
        max_val = max(arr[a:b])
        max_i = arr[a:b].index(max_val) + a

        max_vals.append(max_val)
        a = max_i + 1
        b += 1

    return int("".join(map(str, max_vals)))


res1 = 0
res2 = 0
for line in open("input.txt"):
    res1 += get_max_jotlage_general(line.strip(), 2)   # part 1
    res2 += get_max_jotlage_general(line.strip(), 12)  # part 2

print(res1)
print(res2)