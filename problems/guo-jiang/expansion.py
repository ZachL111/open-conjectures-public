"""Coefficient checks for the 3.2 and two-node expansions."""
from direct import check,cache,add,product,mul,gaussian,bracket,quotient
from transfer import transition,exponent


@cache
def diagonal(nodes,j):
    m=len(nodes)
    x=nodes[0]
    if m==1:
        return {l:(0,)*exponent(x,x+1,l,j)+(1,) for l in range(x+1)}
    a,b=nodes[-2:]
    result={}
    for l,t in diagonal(nodes[:-1],min(j,2*m-3)).items():
        for u in range(min(l,b)+1):
            for v in range(u+1):
                e=exponent(l,b,u,j>=2*m-2)+exponent(u,b+1,v,j>=2*m-1)
                w=mul(t,transition(a,b,l,u,v))
                result[v]=add(result.get(v,()),(0,)*e+w)
    return result


@cache
def pair_coeff(a,b,l,u):
    z=mul(gaussian(a+b,b-l),gaussian(a+b+1,a-u),
          gaussian(a,u),gaussian(a+1-u,l-u))
    z=quotient(z,bracket(a+1-u))
    assert min(z)>=0
    return z


def pair(a,b,j):
    p=()
    for l in range(min(b,a+1)+1):
        for u in range(min(l,a)+1):
            e=exponent(b,a+1,l,j>=1)+exponent(l,a,u,j>=2)+exponent(u,b+1,0,j>=3)
            p=add(p,(0,)*e+pair_coeff(a,b,l,u))
    return p


if __name__=='__main__':
    count=0
    for m in range(1,6):
        for core in product(range(1,5),repeat=max(1,m-1)):
            nodes=core if m==1 else core+core[:1]
            for j,p in check(nodes):
                assert diagonal(nodes,j)[0]==p
                count+=1
    print('equal endpoint comparisons',count,flush=True)
    count=0
    for a,b in product(range(1,11),repeat=2):
        for j,p in check((a,b)):
            assert pair(a,b,j)==p
            count+=1
    print('two-node comparisons',count)

    count = adjacent = 0
    for m, h in ((2, 8), (3, 6), (4, 4)):
        for n in product(range(1, h+1), repeat=m):
            x, y = n[0], n[-1]
            if x == y:
                continue
            for j, p in check(n):
                z = diagonal(n, j)[0]
                w = diagonal(n[::-1], j)[0]
                assert min(z) >= 0 and min(w) >= 0
                top = gaussian(x+y+1, y)
                assert mul(z, top) == mul(gaussian(2*x+1, x), p)
                assert mul(w, top) == mul(gaussian(2*y+1, y), p)
                if y == x+1:
                    assert add(z, (0,)*(x+1)+z) == p
                    adjacent += 1
                count += 1
    print('two orientations', count, 'including last equals first plus one', adjacent)
    # A transfer output need not be unimodal.
    example = diagonal((2, 6), 1)[0]
    assert example[16:19] == (68, 66, 67)
    print('unequal endpoint transfer dip', example[16:19])
