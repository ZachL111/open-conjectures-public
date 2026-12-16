"""Chen and Wang, 2012 REU report, p. 11, Conjectures 6.3 and 6.4."""
def arguments(k,a,b,c):
    assert k in (3,4)
    return [k*a,k*b,k*c], [a,b,c,a+b,a+c,b+c]+[a+b+c]*(k-3)


def profile(k,a,b,c):
    x,y=arguments(k,a,b,c)
    pts=sorted(set([0,*x,*y]))
    for r,s in zip(pts,pts[1:]):
        d=sum(t>=s for t in y)-sum(t>=s for t in x)
        if d:yield r,s,d
