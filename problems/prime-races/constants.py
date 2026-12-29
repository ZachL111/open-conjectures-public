"""Compute the explicit formula constants by Hurwitz zeta expansion."""
from flint import arb, acb, dirichlet_char, ctx

ctx.prec = 105


def const(q):
    """Return Z_1,...,Z_{q-1} and h for prime q, as real Arb balls."""
    units = list(range(1, q))
    z = [arb(0) for _ in units]
    h = arb.const_euler() + (arb.pi() * 2/q).log()

    def coefficients(t):
        x = acb(arb(t)/q)
        return -x.digamma().real, -acb.stieltjes(1, x).real

    values = [coefficients(t) for t in units]
    for index in units[1:]:
        chi = dirichlet_char(q, index)
        weights = [chi(t).conjugate() for t in units]
        h0 = sum(x*a for x, (a, _) in zip(weights, values))
        h1 = sum(x*b for x, (_, b) in zip(weights, values))
        logarithmic_derivative = h1/h0 - arb(q).log()
        for j, x in enumerate(weights):
            z[j] += (x*logarithmic_derivative).real
    return [t/(q-1) for t in z], h
