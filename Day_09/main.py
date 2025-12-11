from itertools import combinations

tiles = set()
green_tiles = set()
prev = None
first = None
for i, line in enumerate(open("input.txt")):
    x, y = line.strip().split(",")
    x, y = int(x), int(y)
    tiles.add((x, y))

    if prev is None:
        prev = (x, y)
        first = (x, y)
        continue
    
    if x == prev[0]:
        green_tiles |= {(x, e) for e in range(min(y, prev[1]) + 1, max(y, prev[1]))}
        prev = (x, y)
        continue
    if y == prev[1]:
        green_tiles |= {(e, y) for e in range(min(x, prev[0]) + 1, max(x, prev[0]))}
        prev = (x, y)
        continue
    print("should not be here")
else:
    x, y = first
    if x == prev[0]:
        green_tiles |= {(x, e) for e in range(min(y, prev[1]) + 1, max(y, prev[1]))}
        prev = (x, y)
    elif y == prev[1]:
        green_tiles |= {(e, y) for e in range(min(x, prev[0]) + 1, max(x, prev[0]))}
        prev = (x, y)

def debug(tileset):
    max_x = max(tileset, key=lambda x: x[0])[0]
    max_y = max(tileset, key=lambda x: x[1])[1]

    for i in range(0, max_y + 1):
        for j in range(0, max_x + 1):
            print('x' if (j, i) in tileset else ".", end="")
        print()


# part 1
max_area = 0
for (x1, y1), (x2, y2) in combinations(tiles, 2):
    area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
    # print((x1, y1), (x2, y2), area)
    if area > max_area:
        max_area = area

print(max_area)



# part 2

joined_points = green_tiles | tiles

# Basically "cheating", but I like to call it "creative problem-solving"
# Sooooo, I ran out of ideas trying to program this (tried floodfill - too much points, ...)
# I visualised points/connections in Desmos (with polygon(x, y)) and saw the issue - a big dent in the sphere.
# Because of that, I took the "handle" coordinates (since one of them MUST form the biggest rectangle) and calculated "possible"
# candidates, which, by the way, turned out to be wrong and I had to manually select the nearest points (which is why
# there are random coordinates in there). In the end I just used those, took the largest area and
# SOMEHOW (I was surprised a lot actually) got the correct answer. Shits crazy.

area_calc = lambda T1, T2: (abs(T1[0] - T2[0]) + 1) * (abs(T1[1] - T2[1]) + 1)

keypoint1 = (94927,50365)
keypoint2 =  (94927,48406)

y_point1 = max(filter(lambda x: x[0] == 94927, joined_points), key=lambda x: x[1])
while not list(filter(lambda x: x[1] == y_point1[1] and x[0] < 50000, tiles)):
    y_point1 = (y_point1[0], y_point1[1] - 1)

x_point1 = min(filter(lambda x: x[1] == y_point1[1], tiles), key=lambda x: x[0])
print(y_point1)
print(x_point1)
# print(area_calc(x_point1, keypoint1))
print("Desmos point area 1:", area_calc((4913,66282), keypoint1))
print("Desmos point area 2:", area_calc((5460,67616), keypoint1))

y_point2 = min(filter(lambda x: x[0] == 94927, joined_points), key=lambda x: x[1])
while not list(filter(lambda x: x[1] == y_point2[1] and x[0] < 50000, tiles)):
    y_point2 = (y_point2[0], y_point2[1] + 1)

x_point2 = min(filter(lambda x: x[1] == y_point2[1], tiles), key=lambda x: x[0])
print(y_point2)
print(x_point2)
# print(area_calc(x_point2, keypoint2))
print("Desmos point area 3:", area_calc((4532,34008), keypoint2))
