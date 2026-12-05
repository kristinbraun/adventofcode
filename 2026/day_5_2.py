import numpy as np
from queue import Queue

test = False

filename = 'inputs/input5' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split()

states = Queue()
states.put((0,0))

found = set()

while not states.empty():
    length, value = states.get()
    if value > 9999:
        continue
    if value in found:
        continue
    found.add(value)
    print(length, value)
    for d in data:
        if 'oct' in d:
            states.put((length + 1, int(oct(value)[2:])))
        elif 'bksp' in d:
            states.put((length + 1, int(value/10)))
        elif '->' in d:
            first = d[1]
            second = d[4]
            states.put((length + 1, int(str(value).replace(first,second))))
        elif '/' in d:
            div = int(d[2:-1])
            states.put((length + 1, int(value/div)))
        elif '*' in d:
            mult = int(d[2:-1])
            states.put((length + 1, value*mult))
        else:
            add = int(d[1:-1])
            states.put((length + 1, value*10 + add))

print(found)
print(len(found))

res = 0
for f in found:
    res += f
print(res)