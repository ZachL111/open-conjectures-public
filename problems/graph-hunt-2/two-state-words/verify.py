"""Check coverage and every terminal box independently, using fractions."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path


def require(value):
    if not value:
        raise ValueError('Invalid certificate')


def complexity(word):
    if not word:
        return 0
    for size in range(1,len(word)+1):
        for lead in range(size):
            if all(word[i]==word[lead+(i-lead)%(size-lead)]
                   for i in range(size,len(word))):
                return size
    raise ValueError(word)


def required():
    heads = {'001':4, '1001':4, '10001':6, '0100':4, '10100':4,
             '010100':6, '1010100':6}
    tails = {''}
    for n in range(1,6):
        for a,b in [('0','1'),('1','0')]:
            tails.update([a*n,a+b*(n-1),((a+b)*n)[:n]])
    result = {}
    for h,t in product(heads,tails):
        w = h+t
        if len(t)<5:
            d = complexity(w)
        elif len(set(t))==2:
            d = len(h)+2
        elif h[-1]==t[0]:
            d = len(h)
        elif h=='001':
            continue
        else:
            d = len(h)+1
        if d>heads[h]:
            result[w] = d
    return result


def verify_tree(word,d,tree):
    k = (d+1)//2
    limit = F(8,27) if d==3 else F(1,k)*F(k-1,k)**(k-1)
    symbols = list(map(int,word))
    nodes = iter(tree)

    def visit(box):
        step = next(nodes)
        if step!='.':
            require(step in '012345')
            j = int(step)
            lo,hi = box[j]
            midpoint = (lo+hi)/2
            return sum(visit(box[:j]+[half]+box[j+1:]) for half in
                       ((lo,midpoint),(midpoint,hi)))
        p = [F(1),F(1)]
        for bit in symbols[::-1]:
            values = []
            for i in [0,1]:
                a = max(abs(bit-x) for x in box[i])
                j = 2+2*bit+i
                values.append(a*max(u*p[0]+(1-u)*p[1] for u in box[j]))
            p = values
        require(max(p)<limit)
        return 1

    leaves = visit([(F(0),F(1))]*6)
    require(next(nodes,None) is None)
    return leaves


if __name__=='__main__':
    needed = required()
    count = len(needed)
    leaves = 0
    for line in Path('certificate.txt').read_text().splitlines():
        w,d,t = line.split()
        require(needed.pop(w)==int(d))
        leaves += verify_tree(w,int(d),t)
    require(not needed)
    print('Verified',count,'finite prefix bounds using',leaves,'terminal boxes.')
