"""Confirm the hand reduction in section 3, directly from the ten raw states."""
from collections import Counter
from cert import profile

groups = ('00/000', '01/011 10/110 10/111 01/111', '00/101',
          '01/001 10/100', '00/100 00/001')
index = {state: i for i,words in enumerate(groups) for state in words.split()}
single, starts, states, edges, ends = profile(3)
def group(s):
    h,f = s
    return index[''.join(map(str,h))+'/'+''.join(map(str,f))]

u = [0]*5
z = [2,1,1,2,1]
rows = ('ABBC','D','A','BDE','AB')
if single != 1 or len(states) != len(index):
    raise ValueError('unexpected width-three model')
for s in states:
    i = group(s)
    u[i] += starts[s]
    successors = Counter('ABCDE'[group(t)] for t in edges[s].elements())
    if successors != Counter(rows[i]) or ends[s] != z[i]:
        raise ArithmeticError(s)
for target in ([1,2,0,0,0],[1,2,1,2,0],[2,4,1,4,2],[5,10,2,8,4]):
    if target != u:
        raise ArithmeticError(u)
    print(u, sum(x*y for x,y in zip(u,z)))
    u = [sum(x*r.count(c) for x,r in zip(u,rows)) for c in 'ABCDE']
