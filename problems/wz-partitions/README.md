# Unimodality for two partition families

**Candidate proof, December 15, 2026.** [Paper](wz-partitions.pdf) · [LaTeX](main.tex) with integer verification routines. Independent mathematical review and priority checks are outstanding.

For a partition $\lambda$ of size $k$ write $K=k+1$ and $[\lambda m]!=\prod_i[\lambda_i m]!$ with the usual $q$-factorials. We consider

$$
 B_\lambda(m,n)=\frac{[Km]![n]!}{[\lambda m]![m-kn]![Kn]!},
 \qquad C_\lambda(m,n)=\frac{[Km]![Kn]!}{[\lambda m]![m+kn]![n]!}.
$$

Parameters are nonnegative integers, with $m\ge kn$ for $B$. We call a partition admissible if the corresponding factorial arguments pass Landau's condition for every parameter choice. The two families give the same test. For every admissible partition of size two through eleven, the candidate proves unimodality after multiplication by $1+q$. The original quotients are also unimodal except $B_{(1,1)}(2,1)$ and $B_{(2,1)}(3,1)$. The $k=1$ cases are separate, see [Qin](https://arxiv.org/abs/2611.38062) and the [companion draft](../wz-b/main.tex).

The case $B_{(3,2)}(a+5b,b)$ gives positivity and unimodality of the second two-parameter ratio $C_q(a,b)$ in [*q-rious and q-riouser*, p. 3](https://people.smp.uq.edu.au/OleWarnaar/pubs/qriouser.pdf#page=3). This includes the Chebyshev specialization $a=0$. Warnaar and Zudilin already identify $B_{(3,2)}$ with [equation (8), pp. 5–6 of arXiv v2](https://arxiv.org/pdf/2502.03993v2#page=5). The corollary spells out the reparametrization. Its notation $C_q$ predates the notation $C_\lambda$ above.

## Sources and chronology

All entries below are dated December 15, 2026.

1. [Warnaar and Zudilin, *q-rious unimodality*](https://arxiv.org/abs/2502.03993), Conjecture 5 and pp. 5–6, gives the problem, formulas and experimental context. I also compared the [author-hosted copy](https://people.smp.uq.edu.au/OleWarnaar/pubs/q-nimodality.pdf). The list on p. 6 does not exhaust the partitions passing the criterion used here. One displayed boundary specialization appears inconsistent at $q=1$. The manuscript reports both issues and gives direct checks.
2. I reduced the two sets of inequalities to one by maximizing over the fractional part of $nt$. The inequality is $\lfloor Kv\rfloor-\sum_i\lfloor\lambda_i v\rfloor\ge\mathbf 1_{v\ge1/K}$ for $0\le v<1$. Splitting parts preserves this inequality and multiplies the polynomial by a Gaussian polynomial. Enumerating the breakpoints and testing coarsenings left 17 cases from 119, including four unlisted partitions with no admissible merge. A follow-up search located the same univariate inequality in [Delaygue, pp. 4–5](https://arxiv.org/abs/1108.4352) in a mirror-map criterion. The reduction here does not invoke that result.
3. The contour method builds on [Qin, Sections 2–3](https://arxiv.org/abs/2611.38062). Earlier project proofs and programs supplied local pair estimates, integer enclosures and modular recurrences. See [super Narayana](../super-narayana/unimodality/main.tex), [log-concavity](../super-narayana/unimodality/c2/main.tex), [WZ B](../wz-b/main.tex), [sporadics](../wz-sporadic/main.tex) and [Dixon](../wz-dixon/main.tex). The manuscript identifies reused material and the corresponding new arguments.
4. I organized the factorial lengths by their separating endpoints and used $(m-kn,n)$, $(m,n)$ and $(n,m)$ divided by the tilt scale for the three parameter regions. The full absolute harmonic estimates can be too weak when $n>m$ in $C$. Removing the multinomial leaves numerator lengths $km+j$ up to $j=m$ and $kn+j$ thereafter, each at least $Kj$. This gives a separate estimate for the unresolved boxes. The analogous issue for low degrees required a separate denominator sublist and a sharper mean bound when $m$ is small relative to $n$.
5. I checked all 130,571 residual positive-parameter cases by signed modular recurrence and cross-checked small parameters on all 119 partitions by a direct implementation. The directed interval calculations and the finite sweep both pass. These are exact auxiliary checks. The reductions and contour proof still require review.
6. Searches for Warnaar–Zudilin partition families, equivalent floor criteria, height-two ratios, Chebyshev specializations and stronger unimodality statements did not locate a previous solution of the restricted problem. Priority remains uncertain. The general conjecture has a reported counterexample in [GPT 6-Astra, GPT 6.1-Sol, Levicán-Santibáñez and Yoshida, Corollary 6.1](https://projectdiderot.com/papers/ae0f59f5-0adf-4644-8fc3-9962ffac8876). [Correia, Theorem 1](https://doi.org/10.5281/zenodo.24997906), also [indexed by aiXiv](https://aixiv.online/abs/2612.03327), reports failures even for all sufficiently large dilations of certain fixed pairs. These reports concern other families.

## Reproduction

Run the command below from this directory in the repository with Python 3.9 or newer, assertions enabled, and a C++17 compiler supporting signed and unsigned 128-bit integers, threads and signed overflow trapping.

```sh
./verify.sh
```

Set CXX to select a compiler or JOBS to choose one through six workers for the finite sweep, default three. The runner uses temporary build products and compares its output against [analytic.log](analytic.log) and [finite.log](finite.log). It imports shared Python routines and a table builder from the super-Narayana folders. The scripts use only standard libraries.

- [families.py](families.py), [inputs.py](inputs.py) and [family.h](family.h) supply the shapes and endpoint lists.
- [checks.py](checks.py) handles enumeration, local inequalities, variance and scalar estimates. [low.py](low.py) uses partition products for low coefficients.
- [moments.cpp](moments.cpp), [compact.cpp](compact.cpp) and [harmonic.cpp](harmonic.cpp) check all remaining analytic bounds by directed subdivision.
- [finite.cpp](finite.cpp) handles the residual finite ranges. [audit.py](audit.py) multiplies the original factorials through the full degree for all 2996 cases with $1\le m,n\le5$ in the domain.

A separate run on 2026-12-15 reproduced both transcripts and all direct comparisons. A review of the program tightened failure propagation in the recursive frequency test. The harmonic recursion and signed bounds remain priorities for external review. For a generalization beyond eleven, the admissibility criterion remains exact but the bounded multiplicity and three-part shape list do not extend automatically.
