"""Exact finite implementation of the ranked tree and cycle recurrences."""
from collections import Counter
from functools import lru_cache
from math import isqrt

SCALE = 10**14
ZERO = ()


@lru_cache(None)
def edge(x,y):
    a = x*x+x*y+y*y
    unit = max(j for j in range(1,isqrt(a)+1) if a%(j*j)==0)
    return ((a//(unit*unit),unit),)


def add(*values):
    sums = Counter()
    for value in values:
        sums.update(dict(value))
    return tuple((a,sums[a]) for a in sorted(sums) if sums[a])


def mult(k,value):
    return tuple((a,k*v) for a,v in value) if k else ZERO


@lru_cache(None)
def interval(value):
    low = high = 0
    for a,v in value:
        w = isqrt(a*SCALE*SCALE)
        low += v*(w+int(v<0))
        high += v*(w+int(v>0))
    return low,high


def ordered(values):
    out = sorted(set(values),key=interval)
    for x,y in zip(out,out[1:]):
        if interval(x)[1]>=interval(y)[0]:
            raise ArithmeticError("Increase comparison precision")
    return out


def retain(values,k=4):
    seq = ordered(values)
    if len(seq)>2*k:
        return tuple(seq[:k]+seq[-k:])
    return tuple(seq)


def insert(table,state,scores,k):
    table[state] = retain((*table.get(state,()),*scores),k)


def rooted(limit,k):
    # External degrees 0,1,2 indicate a whole tree, a child, or a cycle vertex.
    # The root degree is final even while the list of children is incomplete.
    tables = [{n:{} for n in range(1,limit+1)} for _ in range(3)]
    for degree in range(limit):
        for ext in range(min(2,degree)+1):
            if degree==ext:
                tables[ext][1][degree,0,0] = (ZERO,)
    for n in range(2,limit+1):
        for d in range(1,limit):
            level = {(1,0,0):(ZERO,)}
            for j in range(1,min(d,n-1)+1):
                nxt = {}
                for (used,h,a),left in level.items():
                    for size in range(1,n-used+1):
                        for (v,g,b),right in tables[1][size].items():
                            state = used+size,max(h,1+g),max(a,b,h+1+g)
                            insert(nxt,state,(add(x,y,edge(d,v)) for x in left for y in right),k)
                level = nxt
                if 0<=d-j<=2:
                    for (used,h,a),scores in level.items():
                        if used==n:
                            tables[d-j][n][d,h,a] = scores
    return tables


def solve(limit,k=4):
    tree,_,cluster = rooted(limit,k)
    answer = {}
    for n in tree:
        for (d,h,diam),scores in tree[n].items():
            insert(answer,("T",n,diam),scores,k)
    # Slot records hold first degree, last degree and the two height maxima.
    for m in range(3,limit+1):
        p,e = divmod(m,2)
        slots = [(side,j) for j in range(p+e) for side in (0,1) if side==0 or j<p]
        level = {(0,0,None,None):(ZERO,)}
        for step,(side,j) in enumerate(slots):
            nxt = {}
            for (used,diam,first,second),left in level.items():
                same,other = (first,second) if side==0 else (second,first)
                for size in range(1,limit-used-(m-1-step)+1):
                    for (v,h,b),right in cluster[size].items():
                        a = max(diam,b)
                        links = []
                        if same:
                            z,y,minus,plus = same
                            a = max(a,h+j+minus)
                            record = z,v,max(minus,h-j),max(plus,h+j)
                            links.append(edge(y,v))
                        else:
                            record = v,v,h-j,h+j
                        if other:
                            a = max(a,h-j+p+(e if side==0 else 0)+other[3])
                        pair = (record,other) if side==0 else (other,record)
                        state = used+size,a,*pair
                        insert(nxt,state,(add(x,y,*links) for x in left for y in right),k)
            level = nxt
        for (n,diam,first,second),scores in level.items():
            links = edge(first[1],second[0]),edge(second[1],first[0])
            insert(answer,("U",n,diam),(add(x,*links) for x in scores),k)
    return answer


if __name__=='__main__':
    from argparse import ArgumentParser
    parser = ArgumentParser()
    parser.add_argument("kind",choices=["T","U"])
    parser.add_argument("n",type=int)
    parser.add_argument("diameter",type=int)
    parser.add_argument("--ranks",type=int,default=4)
    args = parser.parse_args()
    if args.n<1 or args.ranks<1:
        parser.error("n and ranks must be positive")
    vals = solve(args.n,args.ranks).get((args.kind,args.n,args.diameter),())
    if not vals:
        print("No such graph")
    for label,seq in [("min",vals[:args.ranks]),("max",vals[::-1][:args.ranks])]:
        for i,value in enumerate(seq,1):
            print(label,i," + ".join(f"{v} sqrt({a})" for a,v in value) or 0)
