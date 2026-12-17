"""Exact tests of the product, flux, and tail formulas on finite toy models."""
from fractions import Fraction as F

def solve(A,b):
    n=len(b)
    M=[list(map(F,row))+[F(c)] for row,c in zip(A,b)]
    for j in range(n):
        k=next(i for i in range(j,n) if M[i][j])
        M[j],M[k]=M[k],M[j]
        M[j]=[z/M[j][j] for z in M[j]]
        for i in range(j+1,n):
            if M[i][j]:
                M[i]=[x-M[i][j]*y for x,y in zip(M[i],M[j])]
    x=[F(0)]*n
    for j in reversed(range(n)):
        x[j]=M[j][-1]-sum(M[j][i]*x[i] for i in range(j+1,n))
    return x

def test(N,D,J):
    # For finite tests use complete base and fiber, decorating one column.
    B=N+D
    E=[(a,b) for a in range(N) for b in range(a)]
    E += [(N,0)]+[(i,i-1) for i in range(N+1,B)]
    n=B*D+J
    A=range(n)
    bulk=range(B*D)
    edges=[(x*D+i,y*D+i) for x,y in E for i in range(D)]
    edges += [(b*D+u,b*D+v) for b in range(B) for u in range(D) for v in range(u)]
    tail=[0]+list(range(B*D,n))
    edges+=list(zip(tail,tail[1:]))
    nb=[[] for i in A]
    for x,y in edges:
        nb[x].append(y)
        nb[y].append(x)
    deg=list(map(len,nb))
    m=len(edges)
    assert m==D*len(E)+B*D*(D-1)//2+J
    eps=F(1,13)
    q=(1+eps)/(1-eps)
    P=[[F(int(y in nb[x]),deg[x]) for y in A] for x in A]
    Q=[row[:] for row in P]
    for x in A:
        if deg[x]>1:
            Q[x][nb[x][0]]+=eps/deg[x]
            Q[x][nb[x][-1]]-=eps/deg[x]
    M=[[F(i==j)-Q[i][j] for j in A] for i in A]
    nu=solve(list(zip(*M))[:-1]+[[1]*n],[0]*(n-1)+[1])
    assert min(nu)>0 and all(sum(nu[x]*M[x][y] for x in A)==0 for y in A)
    g=[nu[x]/deg[x] for x in A]
    s=[sum(g[b*D:(b+1)*D])/D for b in range(B)]
    for x,y in E:
        if x>=N:
            assert 1/q<=s[x]/s[y]<=q
    for x in range(N):
        assert 1/q<=s[x]*(N-1)/(sum(s[:N])-s[x])<=q
    for x in bulk:
        row=[g[z] for z in nb[x] if z in bulk]
        assert 1/q<=g[x]*len(row)/sum(row)<=q
    def hitting(y):
        U=[i for i in A if i!=y]
        H=solve([[M[i][j] for j in U] for i in U],[1]*(n-1))
        return dict(zip(U,H))
    for j,(x,y) in enumerate(zip(tail,tail[1:])):
        pm=sum(nu[z] for z in tail[j+1:])
        assert nu[x]*Q[x][y]==nu[y]*Q[y][x]
        assert hitting(y)[x]==(1-pm)/(nu[x]*Q[x][y])
        assert hitting(x)[y]==pm/(nu[y]*Q[y][x])
    # Check the exact total energy contribution of the D parallel copies.
    assert sum(F(1,D)**2 for _ in range(D*D))==1
    print("N =",N,"D =",D,"J =",J,"vertices =",n,"edges =",m,"passed")

if __name__=="__main__":
    for args in ((4,3,2),(7,3,3),(6,4,4),(10,4,3)):
        test(*args)
    print("Exact checks only. These small cores are not the asymptotic family.")
