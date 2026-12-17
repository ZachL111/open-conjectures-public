"""Exact finite tests using only the standard library, Python 3.9 or newer."""
from itertools import combinations, product
from fractions import Fraction

def counts(n, weights, probes, base=0):
    """Exhaust all forests via include/exclude with a component partition."""
    edges = [(i,j,w) for (i,j),w in sorted(weights.items()) if w and (i,j) not in probes]
    edges += [(i,j,1) for i,j in probes]
    total = [0] * 2**len(probes)
    by_block = {}
    def visit(k, block, mass, mask):
        if k == len(edges):
            total[mask] += mass
            if base:
                key=tuple(block[base:])
                by_block[key]=by_block.get(key,0)+mass
            return
        i,j,w=edges[k]
        visit(k+1,block,mass,mask)
        a,b=block[i],block[j]
        if a!=b:
            flag = 1 << probes.index((i,j)) if (i,j) in probes else 0
            visit(k+1, tuple(a if t==b else t for t in block), mass*w, mask|flag)
    visit(0,tuple(range(n)),1,0)
    return total,by_block

def shift_poly(v,m,ch):
    # Taylor coefficients at m for (c*m+t-D) v.
    a,c=ch
    return [a*v[i]+(c*v[i-1] if i else 0)-(i+1)*v[i+1] for i in range(len(v)-1)]

def check(background,y,c,x):
    n=len(y)
    parts=counts(n+1,{(i+1,j+1):w for (i,j),w in background.items()},[],1)[1]
    m=sum(x)
    root=[0]*(n+6)
    for block,mass in parts.items():
        b=[mass]
        for label in sorted(set(block)):
            z=sum(v for v,l in zip(y,block) if l==label)
            b=[u*(1+z*m)+v*z for u,v in zip(b+[0],[0]+b)]
        for i,t in enumerate(b): root[i]+=t
    ch=(sum(y)+c*m,c)
    h=[]
    for a in shift_poly(root,m,ch):
        h.append(Fraction(a-(h[-1] if h else 0),m))
    j=shift_poly(h,m,ch)
    k=shift_poly(j,m,ch)
    A,B=sum(x[:2]),sum(x[2:])
    p,q=x[0]*x[1],x[2]*x[3]
    R,H,J,K=root[0],h[0],j[0],k[0]
    assert H*H+m*H*J-R*K>=0 and J*J-H*K>=0
    if c: assert H*H+m*H*J-R*K>0 and J*J-H*K>0
    prior=dict(background)
    prior.update({(i,n+a):v*w for i,v in enumerate(y) for a,w in enumerate(x)})
    prior.update({(n+i,n+l):c*x[i]*x[l] for i,l in combinations(range(4),2)})
    (d,b,a,r),_=counts(n+4,prior,[(n,n+1),(n+2,n+3)])
    assert r==R+A*B*H
    assert b+c*q*r==r+q*(H+A*J)
    assert a+c*p*r==r+p*(H+B*J)
    assert d+c*p*b+c*q*a+c*c*p*q*r==r+p*(H+B*J)+q*(H+A*J)+p*q*K
    assert b*a-d*r==p*q*((H+A*J)*(H+B*J)-r*K)

def matching():
    edges=list(combinations(range(6),2))
    M=[(0,1),(2,3),(4,5)]
    # Scale a forest with j background edges by 100^(5-j).
    a,_=counts(6,{e:Fraction(1,100) for e in edges},M)
    p=[100**5*sum(v for i,v in enumerate(a) if bin(i).count('1')==j) for j in range(4)]
    assert all(x.denominator==1 for x in p)
    d,c,b,a=map(int,p)
    disc=18*a*b*c*d-4*b**3*d+b*b*c*c-4*a*c**3-27*a*a*d*d
    assert disc<0
    print("Six vertices, diagonal cubic in ascending order:",[d,c,b,a])
    print("Discriminant:",disc)

def main():
    tests=0
    for bg in product((0,1,3),repeat=3):
        G=dict(zip(combinations(range(3),2),bg))
        for y in ((0,1,3),(1,2,1)):
            for c in (0,2):
                for x in ((1,2,3,4),(2,1,5,2)):
                    check(G,y,c,x)
                    tests+=1
    print("Four-terminal Rayleigh identities tested:",tests)
    matching()
if __name__=="__main__":
    if not __debug__: raise SystemExit('Omit -O.')
    main()
