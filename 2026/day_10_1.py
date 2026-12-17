import numpy as np
from queue import PriorityQueue, Queue

test = False

filename = 'inputs/input10' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split('\n\n')

print(data)


def solve_grid(grid, start, end):
    print(start, '->', end)
    res = 0

    for s in start:
        q = Queue()
        q.put((0, s[0], s[1]))
        dist = np.full_like(grid, -1)
        while not q.empty():
            d, curx, cury = q.get()
            if dist[curx, cury] != -1:
                continue
            if grid[curx, cury] == 0:
                continue
            dist[curx, cury] = d
            q.put((d+1, curx - 1, cury))
            q.put((d+1, curx + 1, cury))
            q.put((d+1, curx, cury - 1))
            q.put((d+1, curx, cury + 1))
        end_dists = []
        for e in end:
            if dist[e] != -1:
                end_dists += [dist[e]]
        assert(len(end_dists) == 1)
        res += end_dists[0]
    return res



full_res = 1
for d in data:
    g = []
    start = []
    end = []
    lines = d.split()
    for line in lines:
        gridline = []
        for c in line:
            gridline += [c]
        g += [gridline]

    grid = np.full_like(g, 0, dtype=int)

    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            if g[i][j] == '#':
                grid[i,j] = 0
            else:
                grid[i,j] = 1
            if g[i][j] == '@':
                start += [(i, j)]
            if g[i][j] == 'S':
                end += [(i, j)]

    res = solve_grid(grid, start, end)
    print(res)
    full_res *= res

print(full_res)

