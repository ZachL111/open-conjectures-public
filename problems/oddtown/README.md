# Supersaturation for Oddtown at and below the square-root scale

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Read the paper](oddtown.pdf) · [LaTeX source](main.tex) · [Run the checks](verify.sh)

## Results

Among $M$ distinct odd subsets of an $n$-element set, how few unordered pairs can have an odd intersection? Write $P_n(M)$ for this minimum. The sharp linear segment and its complete equality classification answer the first two questions in [Wei, Zhao, Zhang and Ge, §V](https://arxiv.org/pdf/2302.05586v2#page=14). For every $n\ge 5$ and admissible $s\ge1$,

$$
P_n(n+s)=s+2 \quad\Longleftrightarrow\quad s\le n-4.
$$

Theorem 1 determines the minimum throughout $M=o(2^{n/2})$ for sufficiently large $n$, and in fixed portions of the critical scale. If $M>n$, use the least $D\ge0$ with $R=n-2D\ge1$ and $M\le R2^D$. When this exists and $R\ge9$, set $r=R+2$, $B=2^{D-1}$, $t=M-rB$ and $p=4\lfloor r/4\rfloor+\mathbf 1_{r\equiv3\pmod4}$. Then

$$
P_n(M)=\min\left\{T_R(M),\ r\binom{B}{2}+3Bt+T_p(t)\right\},
$$

where $T_k(m)$ is the number of edges in $k$ balanced disjoint cliques of total order $m$. For $M\le n$ the answer is zero.

For even $n\ge12$, Sections 1 and 8 together give an exact formula for $M/2^{n/2}$ in $[0,5/16]$ and $[3/5,1]$. For odd $n\ge9$ the formula applies up to $M=(9/16)2^{(n-1)/2}$. Other exact values remain open. At fixed $M/2^{n/2}$ the two parities can have different limiting densities. Sections 9 and 10 prove effective approximation and finite attainment in a quadratic optimization model. The limiting density is rational whenever the limiting value of $M/2^{\lfloor(n-1)/2\rfloor}$ is positive and rational. The finite model for exact attainment has no proved effective dimension bound.

## Prior work and verification

[O’Neill](https://doi.org/10.1016/j.dam.2023.03.003) initiated the problem. [Wei, Zhao, Zhang and Ge](https://doi.org/10.1137/23M1586781) proved the forward range of the linear formula and established asymptotics in several regimes. The present proof uses [Kasami–Tokura](https://doi.org/10.1109/TIT.1970.1054545) in Section 7. The appendix includes the Walsh lifting argument from the [Eventown paper](../eventown/), where a [Lean proof of the lifting lemma](../eventown/lean/Lift.lean) is available. The other results here have no claimed formal verification.

Run `sh verify.sh` with Python 3.8 or newer. The script compares the output to [checks.txt](checks.txt).

- [basis.py](basis.py) checks the rational inequalities in Section 4, including all 4,494 parameter tuples in Section 4.6 and the last remaining case. This enumeration is part of the proof.
- [nine.py](nine.py) checks the residual dimension nine argument in Appendix A. It uses the rational logarithm bounds in `basis.py`.
- [verify.py](verify.py) checks the equality classification for five ground points, explicit constructions and arithmetic in the critical recurrence.
- [verify_profiles.py](verify_profiles.py) checks the signed conversion, sampling and transform identities and the rounding calculation in the final section. These last two scripts are supplementary.

Zachary J. Lewis directed this research. OpenAI Codex and its parallel agents developed proofs, searched the literature, wrote the manuscript and ran internal checks. Searches through 30 December 2026 located no earlier solution of the two follow-up questions. Priority and correctness have not been certified by independent human review.
