import numpy as np

test = False

filename = 'inputs/input2' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()

pos = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

dist = 0
cur_pos = 'r'

data_new = ''
data_new += 'r'*data.count('r')
data_new += 'v'*data.count('v')
data_new += 'b'*data.count('b')
data_new += 'g'*data.count('g')
data_new += 'y'*data.count('y')
data_new += 'o'*data.count('o')

print(data_new)

for d in data_new:
    change = pos[d] - pos[cur_pos]
    if change <= 0:
        change += 6
    dist += change
    cur_pos = d

print(dist)
