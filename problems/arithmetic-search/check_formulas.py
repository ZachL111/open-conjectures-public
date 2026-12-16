"""Compare the explicit equations of the three Lean theorems to cert.py."""
from cert import CLAIMS
from pathlib import Path
import re


def read_terms(s):
    out = {}
    while s:
        term = re.match(r'(?:(\d+)\*)?a\(n\+(\d+)\)(?:\+|$)', s)
        if term is None:
            raise ValueError(s)
        mul, degree = term.groups()
        if int(degree) in out:
            raise ValueError('repeated degree')
        out[int(degree)] = int(mul or 1)
        s = s[term.end():]
    return out


for w, name in enumerate(['Three','Four','Five'],3):
    p = Path(__file__).with_name('lean') / ('Width'+name+'.lean')
    seq = 'A'+str(183301+w)
    expr = p.read_text().split('theorem '+seq+' (n : Nat) :',1)[1].split(':= by',1)[0]
    left,right = map(read_terms,''.join(expr.split()).split('='))
    start, terms = CLAIMS[w]
    coeff = {start:1}
    coeff.update({start-i:-c for i,c in enumerate(terms,1) if c})
    if any(left.get(j,0)-right.get(j,0)!=coeff.get(j,0) for j in left.keys()|right.keys()|coeff.keys()):
        raise ArithmeticError(seq)
    print(seq, 'matches the formal statement for all heights from',start)
