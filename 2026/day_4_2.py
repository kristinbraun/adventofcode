import numpy as np

test = False

filename = 'inputs/input4' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split()

data_n = ''
for d in data:
    data_n += d

pos = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}


def possible_with_n(s, n):
    mask = ['x']*n
    for i in range(0, len(s), n):
        for j in range(n):
            if i + j >= len(s):
                continue
            if s[i+j] == '?':
                continue
            if mask[j] == 'x':
                mask[j] = s[i+j]
                continue
            if mask[j] == s[i+j]:
                continue
            else:
                return False
    return True


res = 0

for d in [data_n]:
    print(d)
    for n in range(len(d)):
        poss = possible_with_n(d, n+1)
        if poss:
            res += n + 1
            print(n + 1)
            break

print(res)