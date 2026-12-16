"""Exhaustive graph generation and tests of the explicit and recursive rules."""
from collections import defaultdict
from functools import lru_cache
from sys import argv
from ranks import ZERO, add, edge, mult, ordered, retain, solve


@lru_cache(None)
def trees(n):
    if n==1:
        return ((),)
    types = [(s,t) for s in range(1,n) for t in trees(s)]
    def choose(need,i):
        if not need:
            yield ()
            return
        while i<len(types) and types[i][0]<=need:
            s,t = types[i]
            for rest in choose(need-s,i):
                yield (t,)+rest
            i+=1
    return tuple(choose(n-1,0))


def cycles(n):
    def arrange(left,prefix):
        if left==0:
            m = len(prefix)
            if m>=3 and all(prefix<=s[i:]+s[:i] for s in [prefix,prefix[::-1]] for i in range(m)):
                yield prefix
            return
        for s in range(1,left+1):
            for t in trees(s):
                if not prefix or prefix[0]<=t:
                    yield from arrange(left-s,prefix+(t,))
    yield from arrange(n,())


def measure(components):
    graph = []
    def attach(t):
        u = len(graph)
        graph.append([])
        for child in t:
            v = attach(child)
            graph[u].append(v)
            graph[v].append(u)
        return u
    roots = [attach(t) for t in components]
    if len(roots)>1:
        for i,u in enumerate(roots):
            v = roots[i-1]
            graph[u].append(v)
            graph[v].append(u)
    diameter = 0
    values = []
    for root,row in enumerate(graph):
        for v in row:
            if root<v:
                values.append(edge(len(row),len(graph[v])))
        dist = [-1]*len(graph)
        dist[root] = 0
        queue = [root]
        for u in queue:
            for v in graph[u]:
                if dist[v]==-1:
                    queue.append(v)
                    dist[v]=dist[u]+1
        diameter=max(diameter,max(dist))
    return diameter,add(*values)


c = edge(2,2)
def g(x):
    return add(edge(x,2),mult(-1,c))


def interaction(x,y):
    return add(edge(x,y),mult(-1,c),mult(-1,g(x)),mult(-1,g(y)))


def P(x):
    return add(mult(x,g(x)),mult(x-2,g(1)))


def Q(x):
    return interaction(x,1)


A,B,L = P(3),Q(3),mult(-1,interaction(3,3))


def minimum(kind,n,d):
    def two(adjacent,leaves):
        return add(mult(2,A),mult(leaves,B),mult(-adjacent,L))
    if kind=="T":
        base = add(mult(n-1,c),mult(2,g(1)))
        p = n-d-1
        if d<=p+1:
            three = lambda t,j: add(mult(3,A),mult(-t,L),mult(j,B))
            row = [three(2,0),three(1,0),three(2,1)]
            if d==p+1:
                row.insert(0,two(1,0))
            else:
                row.append(three(0,0))
        elif p==0:
            row = [ZERO]
        elif p==1:
            row = [add(A,B),add(A,mult(2,B))]
        else:
            j = max(0,4-p)
            row = [two(1,j),two(0,j),two(1,j+1)]
            if d>=2*p:
                row.insert(0,A)
            elif d>=2*p-2:
                row.append(two(0,1))
            else:
                row = row[:2]+[add(mult(3,A),mult(-t,L),mult(max(0,6-p),B)) for t in (2,1)]
    else:
        base = mult(n,c)
        t = 2*d-n
        if t==-1:
            row = [ZERO,two(1,0),two(0,0),two(1,2)]
        elif t==0:
            row = [ZERO,add(A,B),two(1,0),two(0,0)]
        elif t==1:
            row = [A,add(A,B),two(1,0),two(0,0)]
        else:
            row = [A,two(1,0),two(0,0),two(1,1)]
    return tuple(add(base,z) for z in row)


def uni_max(n,d):
    q = n-d
    M = q+1
    # Relative to the contribution of the two branch vertices and q-2 leaves.
    base = add(mult(n,c),P(M),mult(q-2,Q(M)),A)
    X,H = Q(M),interaction(M,3)
    if d==3:
        row = [add(X,B,H),add(X,mult(-1,A)),mult(-1,A)]
        if q>=3:
            if q==3:
                tail = add(mult(3,A),mult(3,B),mult(-3,L))
            else:
                tail = add(P(q),P(4),mult(q-2,Q(q)),mult(2,Q(4)),interaction(q,4))
            return tuple(add(base,z) for z in row)+(add(mult(n,c),tail),)
    elif d==4:
        row = [add(X,B),add(X,H),add(B,H),mult(-1,A)]
        if q==4:
            row[-1]=add(mult(2,P(4)),mult(4,Q(4)),mult(-1,P(5)),mult(-2,Q(5)),mult(-1,A))
        if q==2:
            row.pop(2)
    elif d==5:
        if q==2:
            row = [B,add(B,H),H,mult(-1,A)]
        else:
            row = [X,B,add(X,H),add(B,H)]
    elif q==2:
        row = [B,add(B,H),ZERO,H]
    elif q<=4:
        row = [X,B,add(X,H),ZERO]
    else:
        row = [X,B,ZERO,add(X,H)]
    return tuple(add(base,z) for z in row)


def small_diameter(n,d):
    if d==1:
        return [mult(3,c)] if n==3 else []
    def ring(leaves):
        deg = [a+2 for a in leaves]
        return add(*(add(mult(a,edge(deg[i],1)),edge(deg[i],deg[i-1]))
                     for i,a in enumerate(leaves)))
    if d==2:
        return ([ring([n-3,0,0])] if n>=4 else [])+([mult(n,c)] if 4<=n<=5 else [])
    out = [mult(n,c)] if n in (6,7) else []
    for m in [4,5]:
        for a in range(1,n-m+1):
            out.append(ring([a,n-m-a]+[0]*(m-2)))
    for a in range(n-2):
        for b in range(1,n-2-a):
            if a>=b>=n-3-a-b:
                out.append(ring([a,b,n-3-a-b]))
    for b in range(1,n-3):
        a=n-4-b
        out.append(add(c,mult(2,edge(a+3,2)),mult(a,edge(a+3,1)),
                       edge(a+3,b+1),mult(b,edge(b+1,1))))
    return out


def verify(limit):
    table = solve(limit)
    print("n rooted_trees unicyclic_graphs actual_parameter_pairs")
    for n in range(1,limit+1):
        values = defaultdict(set)
        for t in trees(n):
            d,value = measure((t,))
            values["T",n,d].add(value)
        count = 0
        for graph in cycles(n):
            count+=1
            d,value = measure(graph)
            values["U",n,d].add(value)
        for state,scores in values.items():
            kind,_,d = state
            assert table.pop(state)==retain(scores),state
            row = ordered(scores)
            if kind=="U":
                if d>=3:
                    assert tuple(row[::-1][:4])==uni_max(n,d),state
                if d<=3:
                    assert row==ordered(small_diameter(n,d)),state
            if n>=12 and ((kind=="T" and (2*d>=n+1 or (2*d>=n-1 and n>=17))) or (kind=="U" and 2*d>=n-1)):
                assert tuple(row[:4])==minimum(kind,n,d),state
        print(n,len(trees(n)),count,len(values),flush=True)
    assert not table


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    verify(int(argv[1]) if len(argv)>1 else 17)
