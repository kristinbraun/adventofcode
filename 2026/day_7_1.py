import numpy as np
import gurobipy as gur

test = False

filename = 'inputs/input7' + ('_test' if test else '')

inp = open(filename, 'r')
data = inp.read()
data = data.split('\n')

nodes = {}

m = gur.Model()

for line in data:
    print(line)
    cont = line.replace(',', ' ').split()
    if 'at' in line:
        node1 = cont[0]
        if node1 not in nodes:
            nodes[node1] = (m.addVar(name=node1 + '_x'), m.addVar(name=node1 + '_y'))
        x = int(cont[3])
        y = int(cont[4])
        m.addConstr(nodes[node1][0] == x)
        m.addConstr(nodes[node1][1] == y)
    elif 'from' in line:
        node1 = cont[0]
        if node1 not in nodes:
            nodes[node1] = (m.addVar(name=node1 + '_x'), m.addVar(name=node1 + '_y'))
        node2 = cont[5]
        if node2 not in nodes:
            nodes[node2] = (m.addVar(name=node2 + '_x'), m.addVar(name=node2 + '_y'))
        x = int(cont[2])
        y = int(cont[3])
        m.addConstr(nodes[node1][0] == nodes[node2][0] + x)
        m.addConstr(nodes[node1][1] == nodes[node2][1] + y)
    elif 'between' in line:
        node1 = cont[0]
        node2a = cont[3]
        node2b = cont[5]
        if node1 not in nodes:
            nodes[node1] = (m.addVar(name=node1 + '_x'), m.addVar(name=node1 + '_y'))
        if node2a not in nodes:
            nodes[node2a] = (m.addVar(name=node2a + '_x'), m.addVar(name=node2a + '_y'))
        if node2b not in nodes:
            nodes[node2b] = (m.addVar(name=node2b + '_x'), m.addVar(name=node2b + '_y'))
        m.addConstr(2*nodes[node1][0] == nodes[node2a][0] + nodes[node2b][0])
        m.addConstr(2*nodes[node1][1] == nodes[node2a][1] + nodes[node2b][1])

m.optimize()

print(nodes['SHOVEL'])
print(nodes['X'])

for n in nodes:
    print(nodes[n])
