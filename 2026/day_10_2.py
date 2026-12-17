import numpy as np
from queue import PriorityQueue, Queue

test = False

filename = 'inputs/input10' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split('\n\n')

print(data)


def visited_str(pos):
    s = ''
    for p in pos:
        s += str(p[0]) + '_' + str(p[1]) + '_'
    return s

def solve_grid(grid, start, end, use_astar=0):
    print(start, '->', end)

    visited = set()
    q = PriorityQueue()
    astar_dist = 0
    for i in range(len(start)):
        astar_dist += end[i][0] - start[i][0] + end[i][1] - start[i][1]
    q.put((astar_dist*use_astar + 0, 0, start))
    while not q.empty():
        _, d, pos = q.get()
        if visited_str(pos) in visited:
            continue
        else:
            visited.add(visited_str(pos))

        #print(d, pos)

        found = True
        for p in pos:
            if p not in end:
                found = False
        if found:
            return d

        ways = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for w in ways:
            new_pos = []
            for p in pos:
                if grid[p[0] + w[0], p[1] + w[1]]:
                    new_pos += [(p[0] + w[0], p[1] + w[1])]
                else:
                    new_pos += [p]
            astar_dist = 0
            for i in range(len(pos)):
                astar_dist = max(astar_dist, end[i][0] - pos[i][0] + end[i][1] - pos[i][1])
            q.put((astar_dist*use_astar + d + 1, d+1, new_pos))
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

    res = solve_grid(grid, start, end, use_astar=1)
    print(res)
    full_res *= res

print(full_res)

