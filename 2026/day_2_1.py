import numpy as np

test = False

filename = 'inputs/input2' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()

pos = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

dist = 0
cur_pos = 'r'

for d in data:
    change = pos[d] - pos[cur_pos]
    if change <= 0:
        change += 6
    dist += change
    cur_pos = d

print(dist)
