from functools import cache

splitters = set()
end = 0
start = None
for i, line in enumerate(open("input.txt")):
    # Note to self: coordinates are (y, x) !!!!!!!!!!
    end = i
    for j, char in enumerate(line):
        if char == "^":
            splitters.add((i, j))
            continue
        if char == "S":
            start = (i, j)
            continue

@cache
def split_number(i, j, end, splitters):
    while (i, j) not in splitters and i <= end:
        i += 1

    if i >= end:
        return 0

    # will still work with cache (even tho manipulating outside collections, I assume, isn't recommended)
    # because (at least) one instance will always be added
    splits.add((i, j))

    return 1 + split_number(i, j-1, end, splitters) + split_number(i, j+1, end, splitters)

splits = set()
res = split_number(*start, end, tuple(splitters))

# part 1
print(len(splits))

# part 2
print(res + 1)  # off by one error won't get me this time :)
