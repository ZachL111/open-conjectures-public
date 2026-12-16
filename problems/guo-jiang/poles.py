"""Cyclotomic and residue checks independent of the pairing proof."""
from direct import bracket,mul,gaussian,quotient,product,cache
from check import lsum,add


@cache
def phi(d):
    assert d>1
    return quotient(bracket(d),mul(*(phi(i) for i in range(2,d) if d%i==0)))


@cache
def narayana(a,b):
    return quotient(mul(gaussian(a,b),gaussian(a,b-1)),bracket(a))


def predicted(nodes,d):
    a=[i%d for i in nodes]
    return d>2 and not a[0] and all(i in (0,d-2) for i in a) and all(
        i+j==d-2 or (d==3 and i==j==1) for i,j in zip(a,a[1:]+a[:1]))


def polynomial_sum(nodes):
    t=min(nodes)
    edges=list(zip(nodes,nodes[1:]+nodes[:1]))
    mats=[mul(*(narayana(a+b+1,a+k+1) for a,b in edges)) for k in range(t+1)]
    H=mul(bracket(nodes[0]),gaussian(nodes[0]+nodes[-1],nodes[0]))
    poles=tuple(d for d in range(3,nodes[0]+1) if predicted(nodes,d))
    extra=mul(*(phi(d) for d in poles))
    for r,j in [(0,0),(1,-1),(2,2*len(nodes)+2)]:
        _,p=lsum((j*k*k-(r+1)*k,mul(mats[k],bracket(2*k),*([bracket(k)]*(2*r))))
                 for k in range(1,t+1))
        quotient(mul(extra,p),H)
        for d in poles:
            try:quotient(p,phi(d))
            except AssertionError:pass
            else:raise AssertionError(('missing pole',nodes,d,r,j))
    # Test all alternating residue classes required for arbitrary polynomial phases.
    D=gaussian(nodes[0]+nodes[-1],nodes[0])
    for d in range(2,nodes[0]+nodes[-1]+1):
        if nodes[0]%d+nodes[-1]%d<d or nodes[-1]%d==d-1:continue
        for s in range(d):
            p=()
            for k in range(-t,t+1):
                if k%d==s:
                    p=add(p,(0,)*(k*(k-1)//2)+tuple((-1 if k%2 else 1)*a for a in mats[abs(k)]))
            quotient(p,phi(d))
    # Alternative direct comparison at two polynomial phases with signed exponents.
    for f in [lambda k:k**3-2*k,lambda k:3*k*k-k+1]:
        powers=[(f(k)+k*(k-1)//2,k) for k in range(-t,t+1)]
        e0=min(powers)[0]
        p=()
        for e,k in powers:
            p=add(p,(0,)*(e-e0)+tuple((-1 if k%2 else 1)*a for a in mats[abs(k)]))
        quotient(mul(bracket(nodes[-1]+1),p),D)
    return len(poles)


if __name__=='__main__':
    for m,b in [(1,12),(2,12),(3,7),(4,6),(5,4)]:
        count=hits=0
        for nodes in product(range(1,b+1),repeat=m):
            count+=1
            hits+=polynomial_sum(nodes)
        print('length',m,'lists',count,'poles',hits,flush=True)
