"""Exact tests for trees of order <= 8 using Prüfer words and integer root bounds."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import isqrt


@lru_cache(None)
def term(x,y):
    a=x*x+y*y
    u=max(i for i in range(1,isqrt(a)+1) if a%(i*i)==0)
    return (a//(u*u), (x+y)*u)


def score(counts):
    values=Counter()
    for (x,y),count in counts.items():
        radical,coeff=term(x,y)
        values[radical]+=coeff*count
    return +values


def less(x,y):
    q=10**14
    return (sum((1+isqrt(a*q*q))*v for a,v in x.items()) <
            sum(isqrt(a*q*q)*v for a,v in y.items()))


def minimum(n,r,D):
    s=n-2-r*(D-1)
    if r==1:
        if s==0:
            return score({(D,1):D})
        return score({(D,1):D-1,(D,2):1,(2,2):s-1,(1,2):1})
    j=min(s,r-1)
    return score({(D,1):r*(D-2)+2,(D,D):r-1-j,(D,2):2*j,(2,2):s-j})


def maximum(n,r,D):
    copies,extra=divmod(n-2-r*(D-1),D-2)
    degrees=[D]*r+[D-1]*copies+([extra+1] if extra else [])
    degrees.extend([1]*(n-len(degrees)))
    parent=[D]+[d for d in degrees for _ in range(d-1)]
    return degrees,score(Counter(zip(parent,degrees[1:])))


def decode(code,n):
    degree=[1]*n
    for v in code:
        degree[v]+=1
    work=degree.copy()
    edges=[]
    for v in code:
        u=work.index(1)
        edges.append((u,v))
        work[u]-=1
        work[v]-=1
    edges.append(tuple(i for i in range(n) if work[i]))
    return degree,edges


def pair_rule(degree,edges):
    adj=[[] for _ in degree]
    for u,v in edges:
        adj[u].append(v)
        adj[v].append(u)
    todo=[(degree.index(max(degree)),-1)]
    assignments=[]
    while todo:
        u,p=todo.pop()
        for v in adj[u]:
            if v!=p:
                assignments.append((degree[u],degree[v]))
                todo.append((v,u))
    return all((a-b)*(c-d)>=0 for a,c in assignments for b,d in assignments)


def tree_checks():
    for n in range(3,9):
        seen_min,seen_max=set(),set()
        cases=set()
        count=0
        for code in product(range(n),repeat=n-2):
            count+=1
            degree,edges=decode(code,n)
            delta=max(degree)
            if delta==2:
                assert degree.count(2)==n-2
                continue
            r=degree.count(delta)
            pairs=Counter(tuple(sorted([degree[u],degree[v]])) for u,v in edges)
            actual=score(pairs)
            for D in {delta,0}:
                cases.add((r,D))
                low=minimum(n,r,D or 3)
                seq,high=maximum(n,r,D or (1+(n-2)//r))
                eq_low=((D or 3)==delta and set(degree)<={1,2,delta}
                        and pairs[1,2]==int(r==1 and n>delta+1)
                        and pairs[delta,delta]==max(0,r-1-(n-2-r*(delta-1))))
                if eq_low:
                    assert actual==low
                    seen_min.add((r,D))
                else:
                    assert less(low,actual)
                if sorted(degree,reverse=True)==seq and pair_rule(degree,edges):
                    assert actual==high
                    seen_max.add((r,D))
                else:
                    assert less(actual,high)
        assert cases==seen_min==seen_max
        print(n,count,len(cases))


def threshold_checks():
    # Bounds on q(D), p(3) and the exact sign change at D=19.
    # p(3) = 3(f(3,2)-f(2,2))+f(1,2)-f(2,2)
    # q(D) = f(D,2)-f(D,1)+f(1,2)-f(2,2)
    for D in (18,19):
        a=score({(3,2):3,(D,1):1})
        b=score({(D,2):1,(2,2):3})
        assert less(b,a) if D==18 else less(a,b)
    print("Threshold comparisons passed")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("n labeled_trees parameter_classes_except_paths")
    tree_checks()
    threshold_checks()
