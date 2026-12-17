# Odd weird squares with eight distinct prime factors

[Paper](squares.pdf) · [LaTeX](main.tex) · [Verifier](verify.py) · [Transcript](verify.txt)

**Version 2.** The [follow-up paper](../five/) rules out the excess-five row and restricts the other three. The four-row reduction below remains valid and is proved independently of the follow-up.

**Computer-assisted candidate result for [Erdős 470(i)](https://www.erdosproblems.com/470).** The existence of an odd weird number remains open. The result allows arbitrarily large prime factors and exponents.

For an odd integer with exactly eight distinct prime factors, the proposed characterization of a **primitive weird square** is the following list. A row requires all three entries. Excess means the sum of all positive divisors minus twice the integer.

| Excess | Two smallest prime factors | Additional primes that must be absent |
|---:|---|---|
| 5 | 3, 7 | None |
| 15 | 3, 7 | 11 |
| 7 | 3, 5 | 7 |
| 11 | 3, 5 | 7 and 11 |

The necessity proof uses interval propagation, signed divisor-sum searches, and a separate proof for the largest prime when the window does not transfer. The converse uses parity, the small available divisors, and the formula for deleting one prime. No solution of a row is exhibited.

For general odd weird squares on at most eight primes, Theorem 1 retains two possible extensions of a seven-prime square. The [seven-prime square exclusion](https://github.com/AndrewRegnier/erdos-470/blob/main/research/erdos470/constructive/squareclosure.md) and [Shnoudi’s odd almost-perfect bound](https://ai.vixra.org/pdf/2610.0070v1.pdf), Theorem 11.19, would together remove those exceptions. Neither external computation was rerun here. The paper includes its own checks of all smaller cases used in the primitive characterization.

## Reproduction

Run `sh verify.sh` from this directory with Python 3.9 or later and assertions enabled. The shell wrapper repeats the searches and compares the full transcript. The verifier uses only the standard library. The two inventories contain 200 interval certificates. The 252 signed searches visit 71,183,337 nodes. Each search line gives the exact support size, signed excess, first prime, lower bounds on the second and third primes, and the node counts starting with zero primes left to choose.

The code is a single implementation with integer arithmetic. The [Lean project](lean/) verifies the four-row sufficiency and Proposition 3. The forward classification assumes the reduction to candidate cases. The searches remain outside Lean. Independent review is outstanding.

## Sources and scope

The transfer argument builds on the [six-prime paper](../arithmetic/) and the [seven-prime paper](../arithmetic/seven/). The linear deficiency-one criterion comes from [Run 216](https://github.com/AndrewRegnier/erdos-470/blob/main/research/erdos470/constructive/run216.md). Proposition 3 includes the extension to every positive exponent. The square calculation here uses neither the nonsquare seven-prime search nor its outstanding final branch. Searches of GitHub, arXiv and public research notes for stronger eight-prime square results found no matching four-row classification. Priority remains uncertain.
