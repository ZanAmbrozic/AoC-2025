from collections import defaultdict
file = open("input.txt")
grid = file.readlines()
file.close()

grid = list(map(lambda x: "." + x.strip() + ".", grid))
grid = ["."* len(grid[0])]  + grid + ["."* len(grid[0])]

rolls = defaultdict(int)
is_roll = {"@": 1, ".": 0}
for i, line in enumerate(grid[1:-1], start=1):
    line = line.strip()

    for j, char in enumerate(line[1:-1], start=1):
        neighbours = is_roll[line[j-1]] + is_roll[line[j+1]] + is_roll[char]
        if is_roll[grid[i-1][j]]:
            rolls[(i-1,j)] += neighbours
        if is_roll[grid[i+1][j]]:
            rolls[(i+1,j)] += neighbours

        if is_roll[char]:
            rolls[(i, j)] += neighbours


# for i in range(1, len(grid[0][1:])):
#     for j in range(1, len(grid[0][1:])):
#         if (i, j) in rolls:
#             print(rolls[(i, j)], "", end="")
#             #print("x" if rolls[(i, j)] <= 4 else "@", "", end="")
#         else:
#             print(". ", end="")
#
#     print()

# part 1
print(sum(map(lambda x: rolls[x] <= 4, rolls)))


# part 2
queue = list(filter(lambda x: rolls[x] <= 4, rolls))
res = 0
while queue:
    y, x = queue.pop(0)
    res += 1
    for i in range(-1, 2):
        for j in range(-1, 2):
            coordinates = (y + i, x + j)
            if (coordinates not in rolls) or (coordinates in queue) or (i == 0 and j == 0):
                continue
            rolls[coordinates] -= 1
            if rolls[coordinates] <= 4:
                queue.append(coordinates)

    rolls.pop((y, x))

print(res)
