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

max_dist = {n : 0 for n in nodes}

for start in starts:
    pq = PriorityQueue()
    pq.put((0, start))

    dist = {n : np.inf for n in nodes}


    while not pq.empty():
        cur_obj = pq.get()
        dist_c, cur = cur_obj
        if dist[cur] != np.inf:
            continue
        dist[cur] = dist_c
        max_dist[cur] = max(max_dist[cur], dist[cur])

        for nn in edges[cur]:
            pq.put((dist_c + 1, nn))

    print(dist)
print(max_dist)

print(min(max_dist, key=max_dist.get))
