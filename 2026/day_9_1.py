import numpy as np
from queue import Queue

test = False

filename = 'inputs/input9' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split()


def print_grid(gr):
    for line in gr:
        for g in line:
            print(g, end='')
        print()


grid = [['#' for _ in range(len(data[0])+2)]]
grid += [[] for line in data]
for i, line in enumerate(data):
    grid[i+1] += ['#']
    for d in line:
        grid[i+1] += [d]
    grid[i+1] += ['#']
grid += [['#' for _ in range(len(data[0])+2)]]

print_grid(grid)

neighbors = np.full_like(grid, 0, dtype=int)

for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == '.':
            continue
        if i > 0:
            neighbors[i-1, j] += 1
        if i < len(grid) - 1:
            neighbors[i+1, j] += 1
        if j > 0:
            neighbors[i, j-1] += 1
        if j < len(grid) - 1:
            neighbors[i, j+1] += 1

print(neighbors)

q = Queue()

for i in range(1, len(grid) - 1):
    for j in range(1, len(grid) - 1):
        if grid[i][j] == '.' and neighbors[i][j] >= 2:
            q.put((i,j))

res = 0
cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

while not q.empty():
    x, y = q.get()
    if grid[x][y] != '.':
        continue
    #print_grid(grid)
    pos = ['L', 'F', 'J', '7', '-', '|']
    if grid[x-1][y] in ['F', '7', '|']:
        if 'F' in pos:
            pos.remove('F')
        if '7' in pos:
            pos.remove('7')
        if '-' in pos:
            pos.remove('-')
    if grid[x-1][y] in ['L', 'J', '-', '#']:
        if 'L' in pos:
            pos.remove('L')
        if 'J' in pos:
            pos.remove('J')
        if '|' in pos:
            pos.remove('|')
    if grid[x+1][y] in ['F', '7', '-', '#']:
        if 'F' in pos:
            pos.remove('F')
        if '7' in pos:
            pos.remove('7')
        if '|' in pos:
            pos.remove('|')
    if grid[x+1][y] in ['L', 'J', '|']:
        if 'L' in pos:
            pos.remove('L')
        if 'J' in pos:
            pos.remove('J')
        if '-' in pos:
            pos.remove('-')
    if grid[x][y-1] in ['F', 'L', '-']:
        if 'F' in pos:
            pos.remove('F')
        if 'L' in pos:
            pos.remove('L')
        if '|' in pos:
            pos.remove('|')
    if grid[x][y-1] in ['7', 'J', '|', '#']:
        if '7' in pos:
            pos.remove('7')
        if 'J' in pos:
            pos.remove('J')
        if '-' in pos:
            pos.remove('-')
    if grid[x][y+1] in ['F', 'L', '|', '#']:
        if 'F' in pos:
            pos.remove('F')
        if 'L' in pos:
            pos.remove('L')
        if '-' in pos:
            pos.remove('-')
    if grid[x][y+1] in ['7', 'J', '-']:
        if '7' in pos:
            pos.remove('7')
        if 'J' in pos:
            pos.remove('J')
        if '|' in pos:
            pos.remove('|')
    #print(x, y, pos)
    if len(pos) == 1:
        grid[x][y] = pos[0]
        res += cost[pos[0]] * (1 + y-1 + (x-1)*1000)
        q.put((x-1,y))
        q.put((x+1,y))
        q.put((x,y-1))
        q.put((x,y+1))

print(grid)

res2 = 0
for x in range(len(grid)):
    for y in range(len(grid[0])):
        if grid[x][y] in cost:
            res2 += cost[grid[x][y]] * (1 + x-1 + (y-1)*1000)

#print(res)
print(res2)


