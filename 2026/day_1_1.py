import numpy as np

test = False

filename = 'inputs/input1' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split()

numbers = []
counts = {}

for d in data:
    numbers += [int(d)]
    if int(d) not in counts:
        counts[int(d)] = 0
    counts[int(d)] += 1

print(counts)
counts_count = sorted(list([(counts[k], k) for k in counts]))

print(counts_count)
print(counts_count[-1][1]*counts_count[-2][1]*counts_count[-3][1])