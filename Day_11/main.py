from functools import cache

devices = {}
for line in open("input.txt"):
    device, *outs = line.strip().split()
    devices[device[:-1]] = outs

devices["out"] = []


@cache
def dfs(device, visited):
    if device in visited:
        return 0
    if device == "out":
        return 1

    return sum(dfs(d, tuple(set(visited) | {device})) for d in devices[device])


@cache
def dfs2(device, visited_fft, visited_dac, visited):
    if visited > 588:
        return 0
    if device == "fft":
        visited_fft = True
    elif device == "dac":
        visited_dac = True
    elif device == "out":
        return visited_dac and visited_fft

    return sum(dfs2(d, visited_fft, visited_dac, visited + 1) for d in devices[device])



def bfs():
    start = ("svr", 0, False, False)
    queue = [start]
    res = 0
    while queue:
        device, points, visited_fft, visited_dac = queue.pop(0)
        print(len(queue),"  \t", points, res)
        if points > 588:
            continue
        if device == "fft":
            visited_fft = True
        elif device == "dac":
            visited_dac = True
        elif device == "out":
            res += (visited_dac and visited_fft)
            continue

        for d in devices[device]:
            queue.append((d, points + 1, visited_fft, visited_dac))

    return res



# print(dfs("you", tuple()))
# print(dfs2("svr", False, False, tuple()))
# print(bfs())
print(dfs2("svr", False, False, 0))



