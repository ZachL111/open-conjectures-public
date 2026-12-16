"""Unit weight checks from graph6 input. See nauty's graph6 format description."""
import sys
from fractions import Fraction

def parse(line):
    n=ord(line[0])-63
    if not 1<=n<=62:
        raise ValueError('short graph6 expected')
    adjacency=[[] for _ in range(n)]
    bits=((ord(c)-63)>>i & 1 for c in line[1:] for i in range(5,-1,-1))
    for j in range(n):
        for i in range(j):
            if next(bits):
                adjacency[i].append(j)
                adjacency[j].append(i)
    return adjacency

def evaluate(adj):
    n=len(adj)
    m=sum(map(len,adj))//2
    tau=[]
    for v in range(n):
        q=[v]
        ds=[None]*n
        ds[v]=0
        for u in q:
            for x in adj[u]:
                if ds[x] is None:
                    q.append(x)
                    ds[x]=1+ds[u]
        tau.append(sum(ds))
    mo=sum(abs(tau[x]-tau[y]) for x in range(n) for y in adj[x] if x<y)
    return n*m-mo-2*min(tau), m-n+1

if __name__=='__main__':
    opt={}
    count=0
    for line in sys.stdin:
        line=line.strip()
        adj=parse(line)
        n=len(adj)
        gap,rank=evaluate(adj)
        if gap<rank or (not rank and gap):
            raise ArithmeticError((line,gap,rank))
        if rank and (n not in opt or gap<opt[n][0]*rank):
            opt[n]=Fraction(gap,rank),line
        count+=1
    print(count, opt)
