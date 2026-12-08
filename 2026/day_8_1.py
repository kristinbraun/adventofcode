import numpy as np

test = False

filename = 'inputs/input8' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split('\n')

seed = data[0].split()[-1]
start = int(data[1].split()[-1])
length = int(data[2].split()[-1])

print(seed, start, length)

cur_pw = seed

N = 1

while len(cur_pw) < start + length:
    next_pw = cur_pw[N-1:2*N - 1]
    cur_pw = cur_pw + next_pw[::-1]
    print(cur_pw)
    N += 1

pw = cur_pw[start-1:start+length-1]

print(pw)