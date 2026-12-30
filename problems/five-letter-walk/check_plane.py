"""Exact arithmetic checks for Section 5, independent of the long sweep."""
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

here = Path(__file__).resolve().parent
word = (here / 'word.txt').read_text().strip()
tex = (here / 'main.tex').read_text()
printed = tex.split(r'\small\ttfamily')[1].split(r'\end{center}')[0]
assert printed.replace('\\', '').replace('\n', '').strip() == word


def check_intervals():
    # Work in the complex plane. Real and imaginary parts are enclosed
    # separately. Negative endpoints of intervals are reversed under negation.
    t = (F(223606, 100000), F(223607, 100000))
    assert t[0]**2 < 5 < t[1]**2
    u = tuple((-1-x)/4 for x in reversed(t))
    v = tuple((x-1)/4 for x in t)
    p = (F(58778, 100000), F(58779, 100000))
    q = (F(95105, 100000), F(95106, 100000))
    assert p[0]**2 < 1-u[0]**2 < 1-u[1]**2 < p[1]**2
    assert q[0]**2 < 1-v[1]**2 < 1-v[0]**2 < q[1]**2

    def neg(z):
        return (-z[1], -z[0])

    re = [(1, 1), u, v, v, u]
    im = [(0, 0), p, neg(q), q, neg(p)]
    f = [tuple(y+F(x)/4 for x,y in zip(X,Y)) for X,Y in zip(re,im)]


    boxes = {
        (46,65): ((-67,-65), (-62,-60)),
        (46,66): ((-79,-77), (68,70)),
        (47,65): ((52,55), (-49,-46)),
        (47,66): ((41,43), (81,84)),
    }
    for (a,c), bounds in boxes.items():
        coeff = [F(word[a:56].count(str(j)),56-a)
                 - F(word[56:c].count(str(j)),c-56) for j in range(5)]
        for z,(lo,hi) in zip((f,re),bounds):
            terms = [[1000*k*x for x in pair] for pair,k in zip(z,coeff)]
            assert lo < sum(map(min, terms)) <= sum(map(max, terms)) < hi
    assert F(17,16)*F(5,2)*(F(102,1000)/9)**2 < F(19,1000)**2
    a, b = 4383-49*t[1], 4383-49*t[0]
    assert 2*46**2 < a < b < 2*48**2
    print("Printed word and 8 Fourier projection intervals verified")


if __name__ == '__main__':
    check_intervals()
