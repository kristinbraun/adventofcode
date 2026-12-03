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
        for i2 in range(i1, m):
            for j2 in range(n):
                if i1 == i2 and j1 == j2:
                    continue
                if not grid[i2, j2]:
                    continue

                diff_i = i2 - i1
                diff_j = j2 - j1

                if diff_i < 0 or diff_j <= 0:
                    continue

                i3, j3 = i2 - diff_j, j2 + diff_i
                i4, j4 = i1 - diff_j, j1 + diff_i

                if i3 >= m or i4 >= m or j3 >= n or j4 >= n:
                    continue
                if i3 < 0 or i4 < 0 or j3 < 0 or j4 < 0:
                    continue

                if not grid[i3, j3] or not grid[i4, j4]:
                    continue


                print(i1, j1, ' x ', i2, j2, ' x ', i3, j3, ' x ', i4, j4)
                count += 1

print(count)