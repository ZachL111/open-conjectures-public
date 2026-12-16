"""Search deficient prefixes with prescribed upper bound on deficiency."""
from search import interval_primes
from math import prod
from collections import Counter


def certify(h, minimum, depth, budget, fixed13=False):
    from search import divisors
    base = sum(divisors(h))
    A = 2*h
    counts = Counter()

    def recurse(P,E,left):
        counts['calls'] += 1
        t = prod(p**e for p,(e,_) in zip(P,E))
        s = base*prod((p**(e+1)-1)//(p-1) for p,(e,_) in zip(P,E))
        u = A*t-s
        if u<=0:
            return
        c,d = base,1
        options=[]
        for j,(p,(e,free)) in enumerate(zip(P,E)):
            if free:
                c *= p
                d *= p-1
                options.append((p**(e+1),j))
            else:
                c *= (p**(e+1)-1)//(p-1)
                d *= p**e
        gap = A*d-c

        def split():
            counts['split'] += 1
            _,i = min(options)
            v=E[i][0]
            for step in [(v,False),(v+1,True)]:
                recurse(P,E[:i]+(step,)+E[i+1:],left)

        if left == 0:
            if u<=budget:
                assert budget==6 and u==6, (h,P,E,u)
                near = list(interval_primes(h*t-10,h*t+24))
                if len(near)>=3:
                    assert prod(q-1 for q in near[:3])*h*t>=prod(near[:3])*(h*t-3),(h,P,E,u,near)
                if not options:print('exceptions',h*t,P,E,u,near,flush=True)
            if options and gap*t<=budget*d:
                split()
            return
        l = max(minimum,P[-1]+1 if P else minimum, s//u+1)
        # Each future prime is at least l, bounding the allowed normalized deficiency.
        D = t*l**left
        den = gap*D-budget*d
        if den<=0:
            split()
            return
        upper = (A*d*D*left)//den
        if options and upper-l>15000:
            split()
            return
        counts['max_prime']=max(counts['max_prime'],upper)
        if left>=2:
            assert upper < 200000,(h,P,E,upper)
        for r in interval_primes(l,upper):
            if left>=2:
                n = prod(r+2*i for i in range(left))
                f = prod(r+2*i-1 for i in range(left))
                if (A*d*f-c*n)*D>budget*d*f:
                    break
            recurse(P+(r,),E+((1,True),),left-1)
    if fixed13:
        recurse((13,),((2,True),),depth)
    else:
        recurse((),(),depth)
    print('base',h,'minimum',minimum,'depth',depth,'threshold',budget,'13:',fixed13,
          sorted(counts.items()),flush=True)


if __name__ == '__main__':
    certify(315,107,3,6)
    certify(1155,389,2,6)
    certify(105,101,2,6,True)
    certify(315,311,4,30)
