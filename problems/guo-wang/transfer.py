"""Exact transfer checks against Guo-Wang 6.2 and 6.4 for equal endpoints."""
from check import (cache,product,mul,bracket,fact,gaussian,quotient,lsum,single,
                   expansion,direct)


def exponent(a,b,t,flag):
    return t*t if flag else (a-t)*(b-t)


@cache
def transition(a,b,l,u,v):
    numerator=mul(gaussian(a+b,a-l),gaussian(a+b+1,a-u),
                  gaussian(a+1-u,l-u),gaussian(b-v,u-v))
    res=quotient(numerator,bracket(a+1-u))
    assert min(res)>=0
    return res


@cache
def terminal(a,v):
    res=quotient(mul(gaussian(a-1,v-1),gaussian(a,v-1)),bracket(v))
    assert min(res)>=0
    return res


@cache
def states(nodes,j):
    a=nodes[0]
    m=len(nodes)
    if m==1:return {v:(exponent(a,a+1,v,j), (1,)) for v in range(1,a+1)}
    a,b=nodes[-2:]
    p=states(nodes[:-1],min(j,2*m-3))
    result={}
    for l,(e,w) in p.items():
        for u in range(1,min(l,b)+1):
            f=e+exponent(l,b,u,j>=2*m-2)
            for v in range(1,u+1):
                g=f+exponent(u,b+1,v,j>=2*m-1)
                result.setdefault(v,[]).append((g,mul(w,transition(a,b,l,u,v))))
    return {v:lsum(terms) for v,terms in result.items()}


def formula(nodes,r,j):
    m=len(nodes)
    out=[]
    for v,(e,w) in states(nodes,min(j,2*m-1)).items():
        f,z=expansion((v,),r,int(j==2*m))
        out.append((e+f,mul(w,terminal(nodes[-1],v),z)))
    return lsum(out)


if __name__=="__main__":
    count=pos=trans=0
    for a,b in product(range(1,7),repeat=2):
        for l in range(a+1):
            for u in range(min(l,b)+1):
                for v in range(u+1):
                    t=transition(a,b,l,u,v)
                    A=mul(fact(a+b),fact(a+b+1),fact(b-v),fact(b+1-v))
                    B=mul(*(fact(i) for i in (a-l,a+1-l,l+b,l-u,b-u,u+b+1,u-v,b+1-v)))
                    assert mul(t,B)==A
                    trans+=1
    print('transition comparisons',trans,flush=True)
    for m in range(1,5):
        for core in product(range(1,5),repeat=max(1,m-1)):
            nodes=core if m==1 else core+core[:1]
            for r in range(3):
                for j in range(-1,2*m+2):
                    e,p,d=direct(nodes,r,j,True)
                    q=quotient(p,d)
                    count+=1
                    if 0<=j<=2*m:
                        assert min(q)>=0
                        assert (e,q)==formula(nodes,r,j),(nodes,r,j,e)
                        pos+=1
    print('equal endpoint cases',count,'transfer comparisons',pos)

    tested = 0
    for m, bound in ((2, 6), (3, 5), (4, 4)):
        for nodes in product(range(1, bound+1), repeat=m):
            x, y = nodes[0], nodes[-1]
            if x == y:
                continue
            for r in (0, 1):
                for j in range(2*m+1):
                    e, a, b = direct(nodes, r, j, True)
                    f, w = formula(nodes, r, j)
                    assert e == f and min(w) >= 0
                    assert mul(a, gaussian(2*x+1, x-1)) == mul(b, gaussian(x+y+1, y-1), w)
                    tested += 1
    print('unequal endpoint positive multiples', tested)
