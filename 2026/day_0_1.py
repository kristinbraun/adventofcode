import numpy as np

test = True

filename = 'inputs/input1' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split()