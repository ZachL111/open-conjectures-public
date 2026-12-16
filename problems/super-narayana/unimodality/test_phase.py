"""Regression for the unlinked length scale. Run python3 -B test_phase.py.

The limit at y=0 is 6*v^2*Z(t)/U(t). Enclose it directly using
successive rational partial sums, without local.py's grid or tables.
"""
from fractions import Fraction as F
from math import factorial

from local import UNIT, certify


def partial(t, z, terms):
    if z:
        return sum((j+1)*(-t*t)**j/(3*factorial(2*j+5)) for j in range(terms))
    return sum((-t*t)**j/factorial(2*j+2) for j in range(terms))


def witness(v, t, threshold):
    if not 0 < t <= 6:
        raise ValueError(t)
    # From j=39 the magnitude ratios are bounded by 2*36/(81*82).
    u, U = partial(t, False, 40), partial(t, False, 41)
    z, Z = partial(t, True, 40), partial(t, True, 41)
    if not (0 < u <= U and 0 < z <= Z):
        raise ArithmeticError('series bounds')
    lower, upper = 6*v*v*z/U, 6*v*v*Z/u
    if not threshold < lower < upper < threshold + F(1, 100):
        raise ArithmeticError('limit outside stipulated interval')
    print('v', v, 't', t, 'R_d strictly between', threshold, 'and', threshold+F(1,100))


def test():
    for y,v,t,c,bad,good,threshold in [
            (1,2,F(6),20,180,1200,F('8.64')),
            (1,3,F(6),20,405,2700,F('19.45')),
            (3,3,F('5.25'),15,130,340,F('2.00'))]:
        witness(v,t,threshold)
        grid = int(t*UNIT)
        if F(grid,UNIT) != t:
            raise ValueError('not a grid point')
        try:
            certify(y,grid,v,c,None,bad)
        except ArithmeticError:
            pass
        else:
            raise ArithmeticError('incorrect phase bound accepted')
        certify(y,grid,v,c,None,good)
    print('All three old bounds rejected and revised bounds certified.')


if __name__ == '__main__':
    test()
