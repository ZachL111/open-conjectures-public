# First-tick probabilities of finite-state clocks

**2026-12-15 · Candidate proof in several parameter ranges.** [Paper](one-tick-range.pdf) · [LaTeX](main.tex) · [Derivation](derivation.md) · [Cycle checks](check.py) · [Occupation checks](late.py)

Let $P_d(L)$ be the largest probability that a classical time-homogeneous $d$-state clock emits the word $0^{L-1}1$. With $R=\lfloor d/(L-d)\rfloor$, the proposed exact answer for $d<L\le2d$ is

$$P_d(L)=\left(\frac{R}{R+1}\right)^{R+1}.$$

For $L>d$ and $J(u)=(1-1/u)^{u-1}/u$ the paper also gives

$$J(\lceil L/d\rceil)\le P_d(L)\le J(L/d).$$

Thus the proposed result is exact at every larger multiple of $d$ as well, with $P_d(L)\sim d/(eL)$ whenever $L/d\to\infty$. The paper also proves exact optimality of the proposed model for every length in dimension two by treating both signs of the smaller eigenvalue. Nonmultiples above $2d$ in dimensions at least three and the comparison for general words remain open here.

## Equality and waiting-time laws

For $d<L\le2d$, the manuscript also classifies the possible optimal distributions. The first tick occurs after a base length $L-q$ plus $q$ times a negative binomial random variable counting failures before $R$ successes of probability $R/(R+1)$. Exactly the periods $L-d\le q\le\lfloor d/R\rfloor$ occur. Theorem 7 characterizes the internal transition graphs. At an exact multiple $L=kd$, $k\ge2$, a directed cycle with one tick opportunity of probability $1/k$ is the unique optimum up to relabeling and the destination on a tick.

## Sources and status checks on 2026-12-15

- [Budroni, Vitagliano and Woods (2021)](https://doi.org/10.1103/PhysRevResearch.3.033051) and [Vieira and Budroni (2022), Sec. 4.2, Fig. 4 and Conjecture 1](https://arxiv.org/abs/2104.02467v2) supply the models, examples and problem. [Lucas Vieira Barbosa's thesis (2024)](https://doi.org/10.25365/thesis.76733), equations (2.36) and (2.37), explicitly proposes the closed formula for the best enhanced multicyclic model. I located this formula during a follow-up search after developing the early-range argument. The proposed contribution is proving optimality against arbitrary clocks in the stated ranges.
- [Weilenmann, Budroni and Navascués](https://arxiv.org/abs/2302.02918), equation (58), discuss asymptotics at dimension two. [Yu, Theorem 5](https://arxiv.org/abs/0909.4570) gives the geometric mixture used in the two-state proof, derived here by direct integration. [Norris, Peres and Zhai](https://arxiv.org/abs/1408.0822v1), Section 4, give the loop-erased path conditioning. The [earlier project paper](../one-tick/main.tex) treats the one-extra-step case by a shorter argument.
- [Scott and Sokal, Section 2](https://arxiv.org/abs/cond-mat/0309352) give the sign principles for the independent-set polynomial. [Motzkin and Straus (1965)](https://doi.org/10.4153/CJM-1965-053-6) give the classical weight-transfer method. The specific packing inequality used here is proved directly.
- Searches before and after derivation covered enhanced multicyclic models, the one-tick conjecture, finite-memory automata, first-hitting atoms, $1/e$, the large-length constant, numerical certificates, the Vienna thesis and recent work. I found no earlier proof of the exact ranges or the general asymptotic constant. Priority remains uncertain.

The [derivation](derivation.md) records how I combined the two closed-walk descriptions with cycle packing. For the long-word result I separately considered the state with the largest expected visit count conditional on ticking at $L$. Given the approach, exit and return lengths, only one count can realize that deadline. Jensen's inequality for reciprocal geometric weights then bounds the probability.

## Reproduction and verification limits

~~~sh
python3 -B check.py | diff -u check.txt -
python3 -B late.py | diff -u late.txt -
python3 -B equality.py | diff -u equality.txt -
~~~

The first script counts rooted walks directly on three small matrices with rational entries. It compares the logarithm series with a separate product of return series in 112 cases, checks the cutting and shortening bounds by class, and tests the packing cost using a rational lower bound on the logarithm. It also checks 465 examples of the Vieira–Budroni construction. The second script enumerates all 1,039 clocks with one through three states, fixed initial state zero and no-tick rows plus tick probability on the denominator-two grid. It checks the visit-count and fractional upper bounds at finite times. It separately tests both affine endpoints of the two-state coefficient recurrence on 168 pairs of rational eigenvalues through odd length 25. All code was written for this project.

The [third script](equality.py) checks the graph criterion directly against integer propagation on 102,603 grid clocks with initial state zero and tests 570 prescribed periods through 20 states. It includes a five-state optimizer with two intersecting cycles. See [the transcript](equality.txt). These examples cannot verify the general proof. Next seek a sharp result at nonmultiples above twice the memory, where the occupation argument still allows a nonintegral mean.
