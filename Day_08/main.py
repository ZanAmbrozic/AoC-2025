from scipy.cluster.hierarchy import DisjointSet

boxes = []
for i, line in enumerate(open("input.txt")):
    x, y, z = line.strip().split(",")
    boxes.append((int(x), int(y), int(z)))

# I randomly remembered that disjoint sets data structure exists (I, however, did not feel like implementing it),
# but the whole thing reminded me of single-linkage hierarchical clustering
disjoint_set = DisjointSet(boxes)

iters = 1000

# calculates distances for each pair of boxes
distances = {}
for index, el1 in enumerate(boxes):
        for el2 in boxes[index + 1:]:
            distances[(el1, el2)] = (el1[0] - el2[0])**2 + (el1[1] - el2[1])**2 + (el1[2] - el2[2])**2



# iterates through minimum distances
# first output is for part 1 (mul of 3 largest subsets)
# second output is for part 2 (to find it, I iterate until there is only one subset left)
# overall maybe not the best solution
p1_solved = False
for i, (el1, el2) in enumerate(sorted(distances, key=lambda d:distances[d])):
    disjoint_set.merge(el1, el2)
    if not p1_solved and i >= iters:
        # part 1
        subsets = sorted(disjoint_set.subsets(), key=lambda x: len(x), reverse=True)
        res = len(subsets[0]) * len(subsets[1]) * len(subsets[2])
        p1_solved = True
        print(res)

    if len(list(disjoint_set.subsets())) == 1:
        # part 2
        print(el1[0] * el2[0])
        break



