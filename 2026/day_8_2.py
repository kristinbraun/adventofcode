import numpy as np

test = False

filename = 'inputs/input8' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split('\n')

seed = data[0].split()[-1]
start = int(data[1].split()[-1]) + 100000000000000
length = int(data[2].split()[-1])

print(seed, start, length)

cur_pw = seed

N = 1

result = []


def get_val(pos):
    if pos < len(seed):
        return seed[pos]

    pos = pos - len(seed)

    x1 = -0.5 + np.sqrt(0.25 + 2*pos)
    N = int(x1)
    left = int(N*(N+1)/2)
    res = (N + 1) + (left - pos) + N - 1
    return get_val(res)


for i in range(start-1, start+length-1):
    print('Calculation of ', i)
    res = get_val(i)
    result += [res]

print(result)
#print(result[start-1:length+start-1])