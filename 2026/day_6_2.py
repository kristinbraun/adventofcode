import numpy as np
from queue import PriorityQueue

test = False

filename = 'inputs/input6' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split()

edges = {}

for line in data:
    n = int(line.split('-')[0])
    ns = [int(x) for x in line.split('-')[1].split(',')]
    if n not in edges:
        edges[n] = []
    edges[n] += ns

    for n2 in ns:
        if n2 not in edges:
            edges[n2] = []
        edges[n2] += [n]

nodes = list(edges.keys())

print(nodes)
print(edges)


starts = []
for n in nodes:
    if len(edges[n]) == 2:
        starts += [n]

dist = [None, None, None, None]
dist[0] = {n : np.inf for n in nodes}
dist[1] = {n : np.inf for n in nodes}
dist[2] = {n : np.inf for n in nodes}
dist[3] = {n : np.inf for n in nodes}
max_dist = {n : 0 for n in nodes}

for i, start in enumerate(starts):
    pq = PriorityQueue()
    pq.put((0, start))

    while not pq.empty():
        cur_obj = pq.get()
        dist_c, cur = cur_obj
        if dist[i][cur] != np.inf:
            continue
        dist[i][cur] = dist_c
        max_dist[cur] = max(max_dist[cur], dist[i][cur])

        for nn in edges[cur]:
            pq.put((dist_c + 1, nn))

print(max_dist)
print(dist[0])
print(dist[1])
print(dist[2])
print(dist[3])

if test:
    x1, y1 = 11, 20
    x2, y2 = 10, 22
    x3, y3 = 12, 20
else:
    x1, y1 = 47, 30
    x2, y2 = 29, 59
    x3, y3 = 56, 35
print()

def get_dists(id):
    dist_y1_1 = (len_grid + dist[1][1] - dist[3][id]) / 2
    dist_y1_2 = (len_grid + dist[0][1] - dist[2][id]) / 2

len_grid = int(np.sqrt(len(nodes))) - 1
dist_y1 = (len_grid + dist[1][1] - dist[0][1]) / 2
dist_x1 = (len_grid + dist[1][1] - dist[2][1]) / 2
print('1: ', dist_x1, len_grid - dist_x1, dist_y1, len_grid - dist_y1)
print('-> ', x1, y1)
dist_y1 = (len_grid + dist[1][2] - dist[0][2]) / 2
dist_x1 = (len_grid + dist[1][2] - dist[2][2]) / 2
print('2: ', dist_x1, len_grid - dist_x1, dist_y1, len_grid - dist_y1)
print('-> ', x2, y2)
dist_y1 = (len_grid + dist[1][3] - dist[0][3]) / 2
dist_x1 = (len_grid + dist[1][3] - dist[2][3]) / 2
print('3: ', dist_x1, len_grid - dist_x1, dist_y1, len_grid - dist_y1)
print('-> ', x3, y3)

if test:
    looked = 7
else:
    looked = 2026

dist_y1 = (len_grid + dist[1][looked] - dist[0][looked]) / 2
dist_x1 = (len_grid + dist[1][looked] - dist[2][looked]) / 2
print(looked, ': ', dist_x1, len_grid - dist_x1, dist_y1, len_grid - dist_y1)
print('-> ???')


print()
