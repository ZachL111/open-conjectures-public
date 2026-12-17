# Prime multiplicities and short lists for the two-unit divisor equations

[Preprint](multiplicity.pdf) · [LaTeX](main.tex) · [Run the checks](verify.sh)

This unrefereed preprint gives two proposed results related to [Erdős 470(i)](https://www.erdosproblems.com/470). The existence of an odd weird number remains open.

## Prime factors counted with multiplicity

Let $n>3$ be odd with $|\sigma(n)-2n|=2$. The positive sign would give an odd weird number. Both signs are included in these bounds.

| Least prime factor at least | 3 | 5 | 7 | 11 | 13 |
|---|---:|---:|---:|---:|---:|
| Minimum total prime count $\Omega(n)$ | 12 | 16 | 26 | 41 | 51 |

Repeated factors count separately. Earlier work on $\omega(n)$ concerns distinct primes, including the [six-prime computations](../bridges/), [Mezrait's computations](https://github.com/Mezrait/erdos470) and [Andrew Regnier's research notes](https://github.com/AndrewRegnier/erdos-470). For example, the bound 12 would require at least four extra prime copies in an eight-prime solution. No upper bound on the number itself is imposed.

## Number of possible solutions

For all sufficiently large $B$, consider integers $n>1$ with every prime at least $B$ and $\log n\le C B^2$. The table bounds the number of solutions with both signs combined. Separately, it bounds the number of different values of $\sigma(n)/n$ among all weird numbers in that range.

| $C$ | 1.78 | 1.90 | 1.96 | 2 | 2.01 | 2.02 | 2.027 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Upper bound | 2 | 7 | 15 | 31 | 63 | 127 | 255 |

The proof counts the exponents at each prime across many candidate integers and uses one determinant per pair. The argument builds on Regnier's [pairwise determinant](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/taildet.md), [shifted-prime bound](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/pairmajor.md) and [uniqueness result](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/roughdensity.md). No numerical threshold for the start of the asymptotic range is supplied.

## Reproduction

Run `sh verify.sh` in this directory on a 64-bit machine with Python 3.10 or newer. No third-party libraries are used. The script repeats each computation with assertions enabled and compares its output with the transcript.

| Script | Role |
|---|---|
| [budget.py](budget.py) · [output](budget.txt) | Enumerates exact powers and uses the sum and discriminant of the last two primes. The raw total counts unsieved integer positions before the split, across both signs. |
| [alternate.py](alternate.py) · [output](alternate.txt) | Generates primes by trial division, tests the last power by recurrence and uses shifted coordinates for the last two primes. |
| [constants.py](constants.py) · [output](constants.txt) | Checks the rational integral upper bound, marginal costs and short-list constants. |

The first two implementations share the mathematical reduction. Their different prime cutoffs apply only where fully checked by the programs. The third script verifies the numerical inequalities in an analytic argument. Independent expert review and formal verification remain outstanding. OpenAI Codex assisted with the proof, code and manuscript. No priority claim is made.
