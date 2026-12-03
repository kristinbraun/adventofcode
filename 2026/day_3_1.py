import numpy as np

test = False

filename = 'inputs/input3' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split()

grid = np.zeros((len(data), len(data[0])))

for i, d in enumerate(data):
    for j, dd in enumerate(d):
        if dd == '#':
            grid[i,j] = 1

m, n = grid.shape

count = 0

for i1 in range(m):
    for j1 in range(n):
        if grid[i1, j1] == 0:
            continue
        for i2 in range(i1+1, m):
            for j2 in range(j1+1, n):
                if grid[i1, j2] and grid[i2, j1] and grid[i2, j2]:
                    if i2 - i1 == j2 - j1:
                        print(i1, j1, ' x ', i2, j2)
                        count += 1

print(count)