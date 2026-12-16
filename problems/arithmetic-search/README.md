# Binary rectangles with no strict local majority

**2026-12-15 · [Manuscript](binary-rectangles.pdf) · [LaTeX](main.tex) · [Lean proofs](lean/)** The three empirical recurrences for widths 3–5 follow from a finite state calculation. This note also gives exact rational generating functions through width 8. The three empirical recurrences for widths 3, 4 and 5 have been verified in Lean. The other statements are candidate results. Priority is uncertain.

## Questions and results

Take an ordinary rectangular grid of height $n \ge 1$ and width $w$. Count binary fillings in which each cell agrees with at most half of its existing orthogonal neighbors. Let $a_w(n)$ be half this count. These are columns of R. H. Hardin's [OEIS A183312](https://oeis.org/A183312). Global bit complementation pairs fillings freely, so fix the upper left bit to zero.

For the first three rows of the table the claims are the empirical recurrences recorded under Formula in the linked entries. Their exact signed coefficients are the tuples in [cert.py](cert.py), ordered from lag 1 to lag $d$. Each claims $a_w(n)=\sum_{j=1}^d c_j a_w(n-j)$ for all $n$ starting at the indicated index. The last three rows extend the same calculation.

| Width | Source | Reachable states | Minimal eventual order $d$ | First $n$ | Last index checked by extend.py |
|---|---|---:|---:|---:|---:|
| 3 | [A183304](https://oeis.org/A183304) | 10 | 3 | 4 | 31 |
| 4 | [A183305](https://oeis.org/A183305) | 29 | 14 | 16 | 69 |
| 5 | [A183306](https://oeis.org/A183306) | 89 | 29 | 32 | 189 |
| 6 | [A183307](https://oeis.org/A183307) | 254 | 93 | 95 | 519 |
| 7 | [A183308](https://oeis.org/A183308) | 731 | 248 | 250 | 1473 |
| 8 | [A183309](https://oeis.org/A183309) | 2114 | 700 | 702 | 4239 |

[fractions.json](fractions.json) gives $P,Q$ in ascending powers, starting at degree zero, with $\sum_{n\ge 1}a_w(n)x^n=P(x)/Q(x)$ and $Q(0)=1$. Thus $c_j=-[x^j]Q$. For example the width-three result is $x(1+x)^2/(1-2x-x^3)$, as suggested by Colin Barker. The width-four result agrees after simplification with R. J. Mathar's 2026-11-13 empirical expression in A183305.

## Derivation

For column $j$ write $d_j$ for its horizontal degree, either 1 or 2. Represent a row by the $w-1$ flags $h_j$ of horizontal equality between columns $j,j+1$. The number of horizontal matches at $j$ is $L_j(h)=h_{j-1}+h_j$, with exterior flags zero. For height one, simply test $2L_j\le d_j$.

For larger heights the top and bottom rows allow one match per cell, and an interior row allows $d_j$. The key compression is to retain just $(h,f)$ where $f_j$ says the match allowance of the current cell is already exhausted, so equality directly below is forbidden. No full previous row is needed.

* Start each $h$ with $L_j(h)\le1$ once, setting $f_j=L_j(h)$. The fixed upper left bit makes the first row unique.
* Choose a vertical equality vector $v$ with $v_j f_j=0$ in every column. This completes the current row legally and specifies the next row uniquely given the actual current bits. Its horizontal flags are $g_j=h_j\oplus v_j\oplus v_{j+1}$ since the equality relation changes exactly when one of the bits flips.
* Put $b_j=L_j(g)+v_j$. For an interior row require $b_j\le d_j$ and take the next state $(g,([b_j=d_j])_j)$. For a bottom row instead require $b_j\le 1$ and stop.

Every filling yields these choices uniquely. Conversely the actual bits reconstruct row by row from the choices, even though different prefixes can have the same state. Count parallel transitions separately. With start row vector $u$, interior transition matrix $T$ and column $z$ counting legal bottom choices, we obtain $a_w(n)=uT^{n-2}z$ for $n\ge2$.

## Why a finite test suffices

Let $S$ be the number of reachable states. For $n\ge d+2$ the residual of the proposed recurrence equals

$$
uT^{n-d-2}\left(T^d-\sum_{j=1}^d c_j T^{d-j}\right)z.
$$

Therefore any $S$ consecutive zeros from this range imply all subsequent zeros by the [Cayley–Hamilton theorem](https://www.cis.upenn.edu/~jean/math-deep.pdf#page=233). Earlier required indices are checked separately. The short certificate checks indices 4–14, 16–44 and 32–120 respectively. In particular at width three the height-one case enters at index 4, before the matrix argument applies.

The longer check computes the convolution with $Q$ exactly. After trimming zeros it obtains $P$, verifies at least $S$ consecutive zeros starting at $\max(\deg P+1,d+2)$, and checks that $P,Q$ keep their degrees and have constant gcd modulo 1009. A common nonconstant rational factor would yield a primitive integral common factor by [Gauss's lemma](https://web.auburn.edu/holmerr/5320/Textbook/absalg2.pdf#page=57), still nonconstant modulo 1009 because neither leading coefficient vanishes. Thus $P/Q$ is reduced. Any eventual constant-coefficient recurrence over the rationals would give a polynomial multiplier of this series producing a polynomial, so its denominator must be divisible by $Q$. This proves minimality.

## Reproduction

Run in this folder with Python 3.8+ and the standard library.

```sh
python3 -B cert.py
python3 -B crosscheck.py
python3 -B extend.py
python3 -B extend.py --derive
```

The second script counts explicit pairs of binary rows with the original majority test and no symmetry reduction. It matched the compressed calculation through heights 31, 69 and 189 for widths 3, 4 and 5. Both implementations were written by the same agent. The third checks the stored fractions. The fourth rediscovers denominators by [Berlekamp–Massey](https://doi.org/10.1109/TIT.1969.1054260) and checks them over the integers. Discovery uses modular arithmetic only to propose a denominator.

## Provenance and next step

On 2026-12-15 I screened [A176612](https://oeis.org/A176612), which already links a related recurrence derivation, then found A183304 through [A084481](https://oeis.org/A084481). I consulted the linked OEIS entries and the [OEIS data mirror](https://github.com/oeis/oeisdata/tree/main/seq/A183) for definitions, recurrence coefficients and status. Robert Israel already derived the width-six recurrence in 2019. I saw the link and order before computing, and used no implementation from that work. I derived the equality/allowance state representation and the finite certificates here. The transfer method itself is standard.

Follow-up searches by entry number, minority grids, stable configurations, local maximum cuts, recurrence orders 248 and 700, and generating functions found no proof or correction for the empirical claims and no matching width-seven or width-eight formulas. The OEIS labels are evidence of conjectural status only. Other computations may exist. As a further consistency test, `python3 -B compare.py` uses curl and the network to compare the stored fractions with Hardin's b-files linked from the six entries. On 2026-12-15 all 1,200 checks passed. The transition and source audits are recorded below. For [width nine](https://oeis.org/A183310) try quotienting by horizontal reflection before computing the fraction.

## Second certificate and review on 2026-12-15

The lead agent reviewed the boundary degrees, XOR identity and residual exponent. It ran the two original counters, regenerated the fractions with `extend.py --derive`, and checked the six downloaded tables by multiplying their power series by $Q$ through degree 200. All matched. The additional script `python3 -B source_check.py` parses the signed lags and starting indices directly from the linked OEIS mirror. All three tuples agreed. This comparison requires curl and network access.

Run `python3 -B direct_certificate.py` for a second all-height argument for the three empirical formulas. The full row-pair counter from crosscheck.py has $4^w$ states $(x,y)$ for consecutive binary rows. Initialize a state exactly when the top row $x$ passes its direct local test with $y$ below it. Move to $(y,z)$ precisely when $y$ passes between $x,z$. Mark $(x,y)$ terminal exactly when $y$ passes with only $x$ above it. Thus the same matrix argument applies with exponent $n-2$ and dimension $4^w$, counting twice the target sequence. This calculation uses neither the compressed states nor bit-complement symmetry. It tests height one separately when needed. The residuals vanish from the claimed starting indices through 68, 271 and 1055 respectively, including the required $4^w$ zeros. This removes dependence on the compression for those recurrences.

One further consequence is R. J. Mathar's empirical identification in A183304. Multiplying the [A214260 generating function](https://oeis.org/A214260) $x(1+x)/(1-2x-x^3)$ by $1+x$ gives the width-three fraction, establishing the sum of adjacent terms under the recurrence definition of A214260.

All checks here are internal to this research project. External review and priority remain outstanding.

The additional command `python3 -B five_states.py` checks the hand reduction in the paper against every reachable state. The [formal checks](lean/) use actual binary rows independently of these compressed states.

Run `python3 -B check_formulas.py` to compare the coefficients in each Lean theorem statement with the empirical equation in cert.py. This is a transcription check. The kernel checks the proofs themselves.
