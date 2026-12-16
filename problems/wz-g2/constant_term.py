"""Independent Laurent expansion of the Macdonald--Morris G2 constant term.

Root monomials and exponent directions from Warnaar and Zudilin,
q-rious and q-riouser, p. 3. The calculation uses no factorial identities.
"""
from small import polynomial


def constant_term(m,n):
    p={(0,0,0):1}
    for u,v,h in [(1,0,m),(0,1,m),(-1,1,m),(1,1,n),(-2,1,n),(-1,2,n)]:
        for i in range(h):
            for a,b,j in [(u,v,i),(-u,-v,i+1)]:
                q=p.copy()
                for (x,y,t),c in p.items():
                    key=(x+a,y+b,t+j)
                    value=q.get(key,0)-c
                    if value:
                        q[key]=value
                    else:
                        q.pop(key,None)
                p=q
    d=3*(m*m+n*n)
    return [p.get((0,0,i),0) for i in range(d+1)]


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    count=0
    for s in range(10):
        for n in range(s+1):
            m=s-n
            assert constant_term(m,n)==polynomial(m,n),(m,n)
            count+=1
    print("Laurent constant terms matched all coefficients of",count,"products")
