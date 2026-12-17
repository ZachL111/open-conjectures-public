"""Exact checks of the current criterion, resistance, and weighted hitting times."""
from fractions import Fraction as F
from itertools import product

def product_graph(lengths, periodic):
    vs = list(product(*(range(l) for l in lengths)))
    edges = set()
    for i, v in enumerate(vs):
        for j, l in enumerate(lengths):
            if v[j]+1 == l and not periodic:
                continue
            w = v[:j]+((v[j]+1)%l,)+v[j+1:]
            edges.add(tuple(sorted((i, vs.index(w)))))
    return len(vs), sorted(edges), sum(lengths), [sum(min(x,l-x) if periodic else x for x,l in zip(v,lengths)) for v in vs]

def tree(b,h):
    n = (b**(h+1)-1)//(b-1)
    depth = [0]
    for v in range(1,n):
        depth.append(1+depth[(v-1)//b])
    return n, [((i-1)//b,i) for i in range(1,n)], 2*h, depth

def inverse(a):
    n = len(a)
    b = [list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k = next(i for i in range(j,n) if b[i][j])
        b[k], b[j] = b[j], b[k]
        b[j] = [x/b[j][j] for x in b[j]]
        for i in range(n):
            if i!=j and b[i][j]:
                b[i] = [x-b[i][j]*y for x,y in zip(b[i],b[j])]
    return [row[n:] for row in b]

def solve_chain(P):
    """Return stationary law and all mean hitting times by the fundamental matrix."""
    n = len(P)
    assert all(sum(row)==1 for row in P)
    U = inverse([[F(i==j)-P[i][j]+F(1,n) for j in range(n)] for i in range(n)])
    p = [sum(row[j] for row in U)/n for j in range(n)]
    assert all(sum(p[i]*P[i][j] for i in range(n))==p[j] for j in range(n))
    H = [[(U[j][j]-U[i][j])/p[j] for j in range(n)] for i in range(n)]
    for j in range(n):
        for i in range(n):
            if i != j:
                assert H[i][j]==1+sum(P[i][k]*H[k][j] for k in range(n))
    return p,H

def check(graph):
    n,edges,bound,phi = graph
    V = range(n)
    m = len(edges)
    w = [[F(0)]*n for _ in V]
    for i,j in edges:
        w[i][j]=w[j][i]=F(1)
    deg = list(map(sum,w))
    P = [[z/s for z in row] for row,s in zip(w,deg)]
    pi,H = solve_chain(P)
    J = max(sum(abs(H[i][y]-H[j][y]) for i,j in edges)/(2*m) for y in V)
    assert J<=bound
    eps = min(F(1,2),1/(8*J))
    Q = [row[:] for row in P]
    for i in V:
        a = [j for j in V if P[i][j]]
        if len(a)>1:
            Q[i][a[i%len(a)]] += eps/deg[i]
            Q[i][a[(i+1)%len(a)]] -= eps/deg[i]
    nu,Hq = solve_chain(Q)
    assert all(F(2,3)<=nu[i]/pi[i]<=F(4,3) for i in V)
    assert all(Hq[i][j]+Hq[j][i]<=3*(H[i][j]+H[j][i]) for i in V for j in V)
    for i,j in edges:
        w[i][j]=w[j][i]=F(9,10)**(phi[i]+phi[j])
    D = list(map(sum,w))
    Pw = [[z/s for z in row] for row,s in zip(w,D)]
    assert all(F(81,100)*P[i][j]<=Pw[i][j]<=F(100,81)*P[i][j] for i in V for j in V)
    mu,Hw = solve_chain(Pw)
    # Ground the final vertex for independent resistance computations.
    A = inverse([[D[i]*(i==j)-w[i][j] for j in range(n-1)] for i in range(n-1)])
    M = [row+[F(0)] for row in A]+[[F(0)]*n]
    R = [[M[i][i]+M[j][j]-2*M[i][j] for j in V] for i in V]
    f = [sum(mu[j]*R[i][j] for j in V) for i in V]
    assert all(2*Hw[i][j]==sum(D)*(R[i][j]+f[j]-f[i]) for i in V for j in V)
    return n*n

def transfers(P):
    from itertools import permutations
    pi,H = solve_chain(P)
    n=len(P)
    V=range(n)
    # Compute H_S for all masks S from ordinary first-step equations.
    cover = {0:[F(0)]*n}
    weights = {}
    for S in range(1,1<<n):
        a = [[F(i==j)-(P[i][j] if not S>>i&1 else 0) for j in V] for i in V]
        b = [cover[S^(1<<i)][i] if S>>i&1 else F(1) for i in V]
        v = cover[S] = [sum(c*z for c,z in zip(row,b)) for row in inverse(a)]
        weights[S]=[pi[i]*(1-v[i]+sum(p*y for p,y in zip(P[i],v))) for i in V]
        assert sum(weights[S])==1 and min(weights[S])>=0
    count = 0
    full=(1<<n)-1
    for path in permutations(V):
        S = full
        old=[F(0)]*n
        h=t=F(0)
        for i,x in enumerate(path[:-1]):
            S ^= 1<<x
            for j in range(i+1,n):
                y=path[j]
                b=weights[S][y]-old[y]
                assert b>=0
                h += b*H[x][y]
                t += b*(j-i)
            old=weights[S]
        assert h==cover[full][path[0]] and t==n-1
        count += 1
    return count

def check_transfers():
    tests=0
    for n in range(2,7):
        for t in (0,1):
            W=[[F(1+(2*i+j+i*j+t)%5) for j in range(n)] for i in range(n)]
            if t:
                W=[[W[i][j]+W[j][i] for j in range(n)] for i in range(n)]
            tests+=transfers([[z/sum(row) for z in row] for row in W])
    print("transfer checks on complete visitation orders:",tests)

if __name__=='__main__':
    gs = [product_graph(v,False) for v in [(2,3),(3,4),(2,3,3)]]
    gs += [product_graph(v,True) for v in [(3,3),(4,4),(3,3,3)]]
    gs += [product_graph((2,)*k,False) for k in range(2,6)]
    gs += [tree(2,3),tree(3,2)]
    print("graphs:", len(gs))
    print("ordered pairs including diagonal:",sum(map(check,gs)))
    print("exact flow bounds, nonreversible comparisons and weighted identities passed")
    check_transfers()

    for s,r in [(2,2),(4,2),(6,3),(9,3)]:
        # Vertices 0 and r are the centers.
        n=2*s+r+1
        left=range(r+1,r+s+1)
        right=range(r+s+1,n)
        for complete in (False, True):
            edges=[(i,i+1) for i in range(r)]
            edges += [(0,i) for i in left]+[(r,i) for i in right]
            if complete:
                edges += [(i,j) for i in left for j in left if j<i]
            W=[[F(0) for j in range(n)] for i in range(n)]
            for i,j in edges:
                W[i][j]=W[j][i]=F(1)
            _,H=solve_chain([[z/sum(row) for z in row] for row in W])
            if complete:
                assert H[0][r]==s*(s+1)*r+r*r
            else:
                assert H[0][r]==H[r][0]==len(edges)*r
                assert H[0][r+1]==2*len(edges)-1
                assert H[r+1][r+2]==2*len(edges)
    print("two-star crossing identities passed on four pairs of graphs")
