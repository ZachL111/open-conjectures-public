# A mixed moment for the prime factors of shifted primes

[Paper](shift.pdf) · [Source](main.tex) · [Rational certificate](knots.txt) · [Verifier](check.py)

For a uniformly sampled prime $q$ in a fixed proportional interval and a fixed reduced residue class, the lower limiting probability that $q+1$ has a prime factor above any fixed positive multiple of $\sqrt X$ exceeds $0.5606$. The same proof handles $q-1$. The positive shift is relevant to odd weird numbers because $q+1$ divides the geometric sum at every odd exponent of $q$.

This extends [Regnier's majorant](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/pairmajor.md) by including the product of small-factor log mass with a function of the individual medium factors. A numerical linear program suggested the coefficients. The proof of the finite inequalities uses only rational arithmetic.

Run `sh verify.sh` with Python 3.10 or later and assertions enabled. The verifier reads the stored integer coefficients, checks every required rounded configuration and bounds the integrals from above. The expected output is in [check.txt](check.txt). No optimizer, external data or third-party Python package is required.

The prime distribution theorems, limiting argument and continuous interpolation estimates are proved or cited in the paper. These steps remain outside the finite check. The result is an unrefereed AI-assisted preprint. It does not establish the existence or nonexistence of an odd weird number.

The script also runs [audit.py](audit.py), a second exact checker using ordered tuples, an alternative logarithm series, direct polynomial integration and a finer bound over rectangular cells. The two checkers use the same knots.
