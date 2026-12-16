from itertools import product
import sys


def dc(w):
    return next(j for j in range(1,len(w)+1) if w[j:] in w[:-1])


def cases(d):
    words=set()
    for period in range(1,d+1):
        for path in range(d+1-period):
            for bits in product('01',repeat=path+period):
                if bits[0]!='0': continue
                run=''.join(bits[:path])+''.join(bits[path:])*d
                for t in range(d,len(run)):
                    word=run[:t]+str(1-int(run[t]))
                    if dc(word)>d:words.add(word)
    return sorted([w for w in words if not any(t-i>=d*k and w[t]!=w[t-k] and all(w[j]==w[j-k] for j in range(i+k,t)) for t in range(d,len(w)) for k in range(1,d+1) for i in range(t))],key=lambda w:(len(w),w))


if __name__=='__main__':
    d=int(sys.argv[1])
    if d not in (3,4):
        raise ValueError(d)
    for w in cases(d):
        if w!=("0"*(d-1)+"1"+"0"*d):
            print(w)
