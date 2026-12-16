"""Direct exact arithmetic for Guo-Jiang 3.3, using repo polynomial helpers."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'guo-wang'))
from check import bracket,add,mul,gaussian,quotient,fact,product,cache


def check(nodes,jset=None):
    edges=list(zip(nodes,nodes[1:]+nodes[:1]))
    den=mul(gaussian(nodes[0]+nodes[-1]+1,nodes[0]),*(bracket(a+b+1) for a,b in edges[:-1]))
    w=[(k,mul(*(gaussian(a+b+1,a+k+i) for a,b in edges for i in (0,1))))
       for k in range(-min(nodes),min(nodes)+1)]
    for j in (jset or range(2*len(nodes))):
        p=()
        for k,t in w:
            p=add(p,(0,)*(j*k*k+k*(k-1)//2)+tuple((-1 if k%2 else 1)*x for x in t))
        while p and not p[-1]:p=p[:-1]
        try:q=quotient(p,den)
        except AssertionError:
            print('nonintegral',nodes,j)
            raise
        if q and min(q)<0:
            print('negative',nodes,j,q)
            raise AssertionError
        yield j,q


if __name__=='__main__':
    for m in range(1,6):
        count=0
        for nodes in product(range(1,(13,12,8,6,5)[m-1]),repeat=m):
            for j,q in check(nodes):count+=1
        print(m,count,flush=True)
