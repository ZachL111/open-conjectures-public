"""Find, certify and minimize recurrences. Python 3.8+."""
from cert import profile, CLAIMS
from pathlib import Path
import json
import sys


def terms(w):
    one, starts, states, edges, ends = profile(w)
    index = {s: i for i,s in enumerate(states)}
    rows = [[index[t] for t in edges[s].elements()] for s in states]
    v = [ends[s] for s in states]
    u = [index[s] for s in starts.elements()]
    a = [0,one]
    for _ in range(2*len(v)+10):
        a.append(sum(v[i] for i in u))
        v = [sum(v[i] for i in row) for row in rows]
    return len(v),a


def guess(a):
    # Berlekamp–Massey, J. Massey (1969), doi:10.1109/TIT.1969.1054260.
    # Success of this heuristic is unnecessary for soundness.
    p = 2**521 - 1
    a = [x % p for x in a]
    c, old, shift, pivot, length = [1], [1], 1, 1, 0
    for i, term in enumerate(a):
        error = sum(q*a[i-j] for j,q in enumerate(c)) % p
        if error:
            saved = c.copy()
            scale = error * pow(pivot,-1,p) % p
            c.extend([0]*(shift+len(old)-len(c)))
            for j,x in enumerate(old):
                c[j+shift] = (c[j+shift]-x*scale) % p
            if 2*length <= i:
                old, shift, pivot, length = saved, 0, error, i+1-length
        shift += 1
    while c[-1] == 0:
        c.pop()
    return [x if 2*x < p else x-p for x in c]


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def certify(w, denominator=None):
    size,a = terms(w)
    q = guess(a[:size+10]) if denominator is None else denominator
    d = len(q)-1
    r = trim([sum(a[n-j]*x for j,x in enumerate(q) if j<=n)
              for n in range(len(a))])
    first = len(r)
    if q[0] != 1 or max(first,d+2)+size > len(a):
        raise ArithmeticError("insufficient vanishing tail")
    if w in CLAIMS:
        n0,coefs = CLAIMS[w]
        if first > n0 or q[1:] != [-c for c in coefs]:
            raise ArithmeticError("source mismatch")
    # Compute a polynomial gcd over F_1009. Preserve both degrees.
    p = 1009
    f, g = [[x%p for x in t] for t in (r,q)]
    if not f[-1] or not g[-1]:
        raise ArithmeticError("bad prime")
    while g:
        while len(f)>=len(g):
            k = f[-1]*pow(g[-1],-1,p) % p
            for i in range(1,len(g)+1):
                f[-i] = (f[-i]-k*g[-i]) % p
            trim(f)
        f,g = g,f
    if len(f)!=1:
        raise ArithmeticError("gcd not constant")
    print(w,size,d,first,max(abs(x) for x in q),len(a)-1)
    return r,q


if __name__ == '__main__':
    record = Path(__file__).with_name('fractions.json')
    data = json.loads(record.read_text()) if record.exists() else {}
    rebuild = '--derive' in sys.argv
    print('width states order first max_abs_coefficient last_check')
    for w in range(3,9):
        saved = data.get(str(w))
        r,q = certify(w, None if rebuild or not saved else saved['Q'])
        pair = {'P': r, 'Q': q}
        if saved and pair != saved:
            raise ArithmeticError('stored fraction mismatch')
        data[str(w)] = pair
    if '--write' in sys.argv:
        record.write_text(json.dumps(data, indent=2)+'\n')
