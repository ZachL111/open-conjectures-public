"""Generate a finite certificate for the exceptional binary prefixes.

Use python3 -B check.py > check.txt, then python3 -B verify.py.
All transition bounds and comparisons use integers.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path

GRID = 1 << 20


def complexity(word):
    if not word:
        return 0
    return next(j for j in range(1,len(word)+1) if word[j:] in word[:-1])


def bound(d):
    k = (d+1)//2
    return F(8,27) if d==3 else F((k-1)**(k-1),k**k)


def cases():
    heads = [('001',4), ('1001',4), ('10001',6)]
    for k in (1,2):
        for x in ('','1'):
            heads.append((x+'01'*k+'00',2*k+2))
    for head,covered in heads:
        for r in range(6):
            for bits in product('01',repeat=r):
                tail = ''.join(bits)
                if complexity(tail)>2:
                    continue
                word = head+tail
                if len(tail)==5:
                    d = len(head)+complexity(tail)
                    if tail==head[-1]*5:
                        d = len(head)
                else:
                    d = complexity(word)
                if head=='001' and tail=='00000':
                    continue  # Covered by the long final run estimate.
                if d>covered:
                    yield word,d


def upper(word,box):
    # Each symbol adds a factor GRID**2 to the common denominator.
    # Variables are the two zero probabilities, then the probabilities
    # of entering state zero given the emitted bit and the current state.
    p,q = 1,1
    for bit in reversed(word):
        k = 2+2*int(bit)
        idx = int(p>q)
        u,v = box[k][idx],box[k+1][idx]
        if bit=='0':
            a,b = box[0][1],box[1][1]
        else:
            a,b = GRID-box[0][0],GRID-box[1][0]
        p,q = a*(GRID*q+u*(p-q)), b*(GRID*q+v*(p-q))
    return max(p,q)


def solve(word,d):
    target = bound(d)*GRID**(2*len(word))
    parts = []
    stack = [[(0,GRID)]*6]
    while stack:
        box = stack.pop()
        if upper(word,box)<target:
            parts.append('.')
            continue
        # The splitting heuristic is irrelevant to the certificate checker.
        pairs = []
        for j,(a,b) in enumerate(box):
            if b-a<=1:
                continue
            mid = (a+b)//2
            left = box[:j]+[(a,mid)]+box[j+1:]
            right = box[:j]+[(mid,b)]+box[j+1:]
            x,y = upper(word,left),upper(word,right)
            pairs.append((x+y,max(x,y),a-b,j,left,right))
        if not pairs:
            raise RuntimeError((word,box))
        _,_,_,j,left,right = min(pairs)
        parts.append(str(j))
        stack.extend((right,left))
    return ''.join(parts)


if __name__=='__main__':
    cert = []
    for word,d in cases():
        tree = solve(word,d)
        cert.append((word,d,tree))
        print(word,d,tree.count('.'))
    print('Cases',len(cert))
    print('Terminal boxes',sum(t.count('.') for w,d,t in cert))
    Path('certificate.txt').write_text(''.join(f'{w} {d} {t}\n' for w,d,t in cert))
