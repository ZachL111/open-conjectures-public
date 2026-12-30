# Formal scope of the lattice obstruction

The Lean project covers the translation inequalities and the last implication of the paper, with two explicit analytic hypotheses. It uses Lean 4.33.1 and Mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`. OpenAI Codex generated this formalization.

For a finite-dimensional real inner product space with Lebesgue measure, consider a Borel set $S$ of positive finite volume and positive-volume complement. These are the conditions in `Genuine S`. In the application, Fubini permits a Borel representative, and $|S|$ equals the covolume. The complex indicator is `ind S`. The function `energy (ind S) N` is the integral of the squared modulus of its ordinary Fourier transform over $|\xi|>N$. Write this integral as $V(N)$ and the volume of $S$ outside radius $R$ as $m(R)$.

* [Plancherel](Plancherel.lean) identifies the Fourier integral with the Hilbert space transform almost everywhere on $L^1\cap L^2$, using the distributional transform.
* [Phase](Phase.lean) bounds the Fourier transform of a translation difference by comparing the phases for shifts $u$ and $2u$.
* [Indicator](Indicator.lean) proves the translation lemma in Section 6. The squared $L^2$ change $\Delta(u)$ is at most $12V(N)$ for $N|u|\le 1/64$. There is a $c>0$ with $NV(N)\ge c$ for all $N\ge1$.
* [Decay](Decay.lean) rules out a superlinear recurrence with $pq>1$ for tails bounded below by a constant times the inverse radius.
* [Obstruction](Obstruction.lean) proves `SteinhausLattice.obstruction`. The hypotheses `Sampling S` and `Pairing S` cannot both hold for `Genuine S`.

## The two hypotheses

In logarithmic radius $x$, sampling requires a fixed $A>0$ and, for all sufficiently large $x$,

$$
 V(e^x)\le A\left(m(e^{0.45x})+e^{-10x}\right).
$$

Pairing requires a fixed $B>0$ and, for all sufficiently large $y$,

$$
 m(e^y)\le B\left(e^{-y}+D\right)^{5/2}
$$

for every $D\ge0$ bounding $\Delta(u)$ throughout $|u|\le e^{-y}$. These are exactly the two estimates proved in Section 6 using lattice sampling, the positive spherical measure and the local second moment. The inequalities are hypotheses in Lean. The geometric analysis deriving them from tiling remains outside Lean.

## Replay

Run the following in this directory with the pinned Lean toolchain.

~~~sh
lake exe cache get
lake build
lake env leanchecker --fresh --verbose Obstruction
~~~

An alternative offline check uses an existing Mathlib package tree with compiled dependencies. Supply absolute paths and choose a new build directory.

~~~sh
bash check-local.sh /path/to/.lake/packages /path/to/lean/bin /path/to/new/build
~~~

The script rebuilds each of the five modules with warnings treated as errors and requests a fresh kernel replay. The main theorem prints only `propext`, `Classical.choice` and `Quot.sound` among its axioms. The included code does not certify novelty or the written analytic estimates.
