# From the two tail estimates to a finite second moment

This Lean project proves the implication from the initial and refined pairing estimates of the [paper](../steinhaus.pdf) to a finite second moment. The input bounds depend on the Fourier analysis, geometric estimates and sieve in the paper. Those bounds and the final Kolountzakis–Wolff obstruction have written proofs outside Lean. The formalization therefore covers a part of the proof of the measurable Steinhaus theorem.

## Matching the mathematical statements

Take a finite measure $\mu$ and a measurable nonnegative radius $r$. The [last file](FiniteMoment.lean) defines the function $m(x)=\mu\{z:r(z)>\exp x\}$. For the paper use Lebesgue measure restricted to the putative tiling set, $r(z)=|z|$ and $x=\log R$. Thus this $m(x)$ corresponds to $m(R)$ in the paper. The theorem `Steinhaus.finite_second_moment` proves integrability of $r^2$ from the following two estimates for $p=2.95$.

* [Initial](TailData.lean) assumes for all large $x$ a bound $m(x)^2\le C[(m(.35x)+e^{-\delta x})m(x)^{2-1/p}+e^{-.15x}m(x)]$ with some $C,\delta>0$. In the first pairing calculation we can weaken .36 to .35 by monotonicity and bound the coefficient of the error term by a constant.
* [Refined](TailData.lean) assumes that whenever $m(x)=O(e^{-a x})$ for $0<a\le2.01$, the squared pairing gives $m(x)^2\le C[e^{-.99\gamma x}m(x)^{2-1/p}+B m(x)]$, with $\gamma=.369a$. Here $B$ is the sum of five exponentials whose rates are given explicitly by `errors`. In the paper multiply the inequality immediately preceding the improved exponent formula by $m(R)$. Both estimates include zero tails.

The proof in [Absorb.lean](Absorb.lean) splits according to which term dominates the squared bound. [Seed.lean](Seed.lean) proves that a vanishing nonnegative tail satisfying the first bound has some positive power decay. [Moment.lean](Moment.lean) gives an explicit improvement by a factor of $1.003$ in the exponent whenever $0<a\le2.01$, proves that iteration passes two, and sums the dyadic series. It also checks numerical margins for the smoothing and counting steps. [FiniteMoment.lean](FiniteMoment.lean) derives the vanishing of the tail from finiteness of the measure and the actual moment bound from that series.

## Reproduction

This project uses Lean 4.33.1 and [Mathlib at the pinned revision](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). Run the following commands in this directory with elan available.

```sh
lake exe cache get
lake build
lake env leanchecker --fresh --verbose FiniteMoment
```

For an offline check with an existing checkout of the compiled packages at the pinned versions, supply absolute paths and a new output directory.

```sh
bash check-local.sh /path/to/.lake/packages /path/to/lean/bin /path/to/new-directory
```

The offline script checks the Mathlib revision, compiles all five project files with warnings treated as errors, and replays the declarations in a fresh kernel environment. The [log](replay.log) records this run. The reported logical axioms are `propext`, `Classical.choice` and `Quot.sound`. The code and internal checks were generated with OpenAI Codex.
