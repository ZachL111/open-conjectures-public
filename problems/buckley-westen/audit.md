# Proof audit and tests

**17 December 2026** · [Paper](buckley-westen.pdf) · [Source search](sources.md)

## Points that control the argument

| Issue | Check |
|---|---|
| Which law is tilted? | All original odds are multiplied by the same positive factor. A configuration with $j$ successes receives a factor depending only on $j$. Consequently $\pi_i$ is independent of the common shift. The parameter maximizing the mass at $h$ is exactly the optimizer of $xh-K(x)$. |
| Why does Newton's inequality give the stated order? | When comparing $i,j$, the ratio with $i$ omitted retains the odds of $j$. The two-omission function is increasing in the retained odds. This reverses the ordering of the ratio relative to $p_i^2$. At $h=1,n-1$ use zero values outside the index range. The denominator is always positive. |
| How does the derivative simplify? | $B''/B=1-3u+2\mathbb E_b p_i^2$ and $C''/C=-v+2\mathbb E_c p_i^2$. Their difference divided by $1-u+v$ gives $D'/D$. Even if all parameters coincide, the last strict step in Lemma 3 holds because $u>0$ and $1-u+v<2$. |
| Is the sign reversed below the mean? | Differentiating $R$ leaves the factor $3B'/B-D'/D$ because $A'B-D=AB'$. The function $R$ increases through zero at the same point as $A$, so $R/A>0$ on both sides. At the zero, $z/A$ tends to $1/\sqrt{A'}$. The slope is continuous there. |
| Does a strictly convex graph give the desired strict inequality? | The graph runs from $(0,0)$ to $(1,1)$ in the limit. It lies below the chord. For the upper count tail this gives $\Pr(S>h)<\Phi(-G(h))$. Complementing the Bernoulli trials gives the opposite bound. At the endpoints the strict Gaussian tail inequality follows e.g. by writing the normal tail integral with argument $a+t$, $t\ge0$. |
| Why do both thresholds appear? | With $h=q-1$ and $k=n-h$, $\tau_h\tau_k$ exactly matches the shift dependence of the Jacobian. The derivative $W_h'$ cancels $\tau_h$. Differentiation then leaves the mass at $k$, so branches must be paired at equal $\tau_k$. |
| Do the branches have the right orientation? | On the left, $t=\tau_k$ rises from zero to its peak and $A_k\tau_k\,dx=-dt$. On the right it falls to zero, giving the positive term. Matching the heights and applying Corollary 4 to $W_k$ bounds $W_h(l)+W_h(r)$ because $h\ge k$. The growth comparison is strict through $B$ even at $m=2$. |
| Do the improper integrals converge? | Before taking slices, $g'$ is bounded on the cube. The integration by parts takes place on a fixed slice. Both boundary factors decay exponentially there, with $A_k,B'/B$ bounded. In the separate odd proof, the integrable product bound on $1/\tau$ justifies reflection of a single term. |
| Are all quotas covered? | $h\ge n/2$ includes the even minimum and all higher quotas of either parity. The sole missing case $n=2h+1,q=h+1$ is the Kim–Shin argument on page 5. Unanimity also has the direct formula $m^{1-n}$. |

An internal second reading checked the quota split, mass pairing and four-voter table. The readings used related AI models. External review is still needed.

## Executable checks

Run `sh verify.sh` to compare fresh output from [verify.py](verify.py) with [verify.txt](verify.txt). The recorded run used Python 3.12.16.

- **120 exact comparisons.** For $n=2,\ldots,9$ and each quota $q>n/2$, the program compares successive candidate counts from two through seven. It counts complete ballots by the subset of rivals ranked below a fixed candidate. Each update merges permutations of the rival vote totals. This works by exchangeability, since a permutation of the current totals just permutes the next ballot's subset. The test uses the sorted-count idea also described in [OpenWitness post 9911](https://www.openwitness.net/p/9911), retaining all counts for all quotas.
- **45 direct checks.** When $(m!)^{n-1}\le20000$, a second computation fixes the first ballot by neutrality and exhausts the other rankings. It tests every potential winner against every rival. Across the selected sizes this covers 44,544 profiles and validates 45 probabilities.
- **1,849 exact derivative checks.** For all unordered probability vectors of lengths one through six on the grid $1/16,1/3,1/2,4/5,15/16$, convolution gives the whole distribution. For each interior threshold, central moments of that distribution give $A'$ and $A''$. Removing each variable separately gives $\pi_i$. The test checks the derivative identity, both positive signs in Lemma 3, the moment ordering and the formula for $D'/D$ in rational arithmetic.
- **2,771 numerical comparisons.** The same 461 vectors, including endpoints and integer means, are checked at 64 decimal digits of working precision. A bisection in the odds multiplier solves for the tilted mean from the probability polynomial. A power series then computes the Gaussian tail. The test reflects to the smaller tail and requires both gaps to exceed $10^{-35}$. This numerical procedure uses no certified interval bounds.

The universal claim depends on the proof. These checks sample the analytic identities and independently verify small elections.
