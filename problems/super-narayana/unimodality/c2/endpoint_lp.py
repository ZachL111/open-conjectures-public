"""Heuristic test only. See attempts.md for invocation. Requires SciPy and NumPy."""
from collections import Counter
from itertools import product
import scipy.optimize as opt, scipy.sparse as sp
import numpy as np
from sys import argv
D=int(argv[1]); choices=argv[2:]
def mul(a,b):
    out=Counter()
    for (d,y,z,q),v in a.items():
        for (d2,y2,z2,q2),w in b.items():
            if d+d2<=D:
                out[d+d2,y+y2,z+z2,q+q2]+=v*w
    return out
def g(*args):
    out=Counter({(0,0,0,0):1})
    for y,q in args:
        for z in (0,1):
            out=mul(out,{(0,0,0,0):1,(1,y,z,q):-1})
    return out
def inv():
    o=Counter()
    for i in range(D//2+1):
        for j in range(i+1):o[2*i,i,j,0]=1
    return o
def correct():
    return mul(inv(),{(0,0,0,0):1,(2,1,0,1):-1,(2,1,1,1):-1,(4,2,1,2):1})
P=g((0,1),(1,1))
Q=g((0,0),(1,0))
H=g((0,0),(1,1))
I=g((1,0),(0,1))
M=g((0,0),(0,1))
N=g((1,0),(1,1))
polys={'p':P,'q':Q,'m':M,'n':N,'h':mul(H,correct()),'i':mul(I,correct())}
gxy={(0,0,0,0):1,(2,1,0,1):-1,(2,1,1,1):-1,(4,2,1,2):1}
polys.update(A=mul(mul(P,g((0,0))),inv()), B=mul(mul(P,g((1,0))),inv()), C=mul(g((1,1)),gxy), D=mul(g((0,1)),gxy))
polys.update(E=mul(mul(P,g((0,0),(1,0))),mul(inv(),inv())),J=mul(mul(P,g((0,0),(0,0))),mul(inv(),inv())),K=mul(mul(P,g((1,0),(1,0))),mul(inv(),inv())))
rows={}; cols=[]
T=Counter()
for (d,y,z,q),v in Q.items():
    for i in range(d):T[d,y,z,i]=-v
A=[]
for j in choices:
    for d in range(1,D+1):
        for y,z,q in product(range(d+4),repeat=3):
            if q>d+1 or y>d or z>d or (j=="E" and y in (0,d)) or (j=="J" and y<2) or (j=="K" and y>d-2) or (j in 'mA' and y==0) or (j=='B' and y==d):continue
            p=mul({(d,y,z,q):1},polys[j])
            for k,v in p.items():
                if k not in rows:rows[k]=len(rows)
                if v:A.append((rows[k],len(cols),v))
            cols.append((j,d,y,z,q))
B=sp.coo_matrix(([v for a,b,v in A],([a for a,b,v in A],[b for a,b,v in A])),shape=(len(rows),len(cols)))
sol=opt.linprog(np.zeros(len(cols)),A_eq=B,b_eq=[T[k] for k in rows])
print(sol.message)
if sol.success:
    for k,v in zip(cols,sol.x):
        if v and k[1]<D:print(k,round(v,3))
