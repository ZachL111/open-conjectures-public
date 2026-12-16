# The local random energy threshold for Gaussian Ising spin glasses

[Paper (PDF)](local-rem.pdf) · [Complete proof](proof.md) · [Source and referee audit](audit.md) · [Exact output](verification.txt)

**Verdicts — Proved** for the question of Borgs, Chayes, Mertens and Nair on linear energies. **Disproved** for Bovier and Kurkova's Conjecture 1.

**Status — Checked internally, 15 December 2026.** The [open-status and priority searches](audit.md) found no earlier resolution. Independent expert review is pending.

## The question

A spin glass assigns a random energy to each of the $2^n$ ways to choose $n$ signs. Configurations that agree in almost every position have strongly correlated energies. If we look just above a prescribed energy, do the next few levels nevertheless have the spacings of independent samples? Do the corresponding sign vectors have the overlaps of independent uniform signs?

C. Borgs, J. T. Chayes, S. Mertens and C. Nair, *Proof of the local REM conjecture for number partitioning II. Growing energy scales*, [2005 preprint, §8.3, pp. 37–38](https://arxiv.org/pdf/cond-mat/0508600#page=37), [final manuscript, p. 38](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/3-REM2-final.pdf#page=38). The operative question verbatim is

> whether the REM conjecture remains valid if $p\ge 3$ and $\alpha_n$ grows like $n\kappa$ for some small $\kappa>0$.

Here $n\kappa$ is a product. The authors specify a centered Gaussian field of covariance $nR(\sigma,\tau)^p$ on the sign cube, where $R(\sigma,\tau)=\sigma\cdot\tau/n$. The local random energy model (REM) law means a rate-one Poisson process just above $\alpha_n$, after rescaling by the local density of distinct levels, together with standard normal limits for $\sqrt n R$ between fixed distinct ranks. In even degree count identical antipodal energies once and choose signs fairly as on p. 2 of the preprint. The first-coordinate-positive convention gives the same limit. In odd degree the antipodal energies have opposite signs. The [proof](proof.md) explains both conventions and the overlap notation in the source.

## Answer

**Yes, for every fixed integer $p\ge3$ and every $0<\kappa<c_p$.** For arbitrary deterministic $\alpha_n\ge0$ the exact criterion is

$$
\frac{n c_p-\alpha_n}{\sqrt n}\longrightarrow+\infty .
$$

Equation (2) of the paper defines $c_p$ by a one-dimensional Gaussian integral and an optimization over one real variable. For example, $1.0855<c_3<1.0856$. The law thus holds at $\alpha_n=1.08n$ for the cubic model. At $1.09n$, every fixed bounded window in the prescribed rescaled coordinates is empty with probability tending to one. At $nc_p$ itself the unit Poisson law already fails.

The same threshold governs detection of a hidden sign tensor in Gaussian noise. Write $b_n=\alpha_n/n$ and $x_n=\sqrt n(b_n-c_p)$. For detection we compare independent standard Gaussian noise with that noise plus $b_n n^{(1-p)/2}\sigma^{\otimes p}$ for an independent uniform sign vector $\sigma$.

| Regime for $p\ge3$ | Local spectrum above $\alpha_n$ | Total variation distance in detection |
|---|---|---|
| $x_n\to-\infty$ | Rate-one Poisson with independent Gaussian overlaps | Tends to zero |
| $x_n$ bounded | Rate-one Poisson law fails | Stays away from zero and one |
| $x_n\to+\infty$ | Empty on bounded intervals with high probability | Tends to one |

The precise replacement law and the total variation profile inside the bounded window remain undetermined here. The result concerns statistical distinguishability, with no claim of a computationally efficient test.

**Two spins.** For $p=2$ and $b_n\to b\in(0,1/\sqrt2)$ the limit is Poisson conditional on a random rate $\exp(\sqrt v Z-v/2)$, where $v=-\log(1-2b^2)/2$ and $Z$ is standard normal. The rescaled overlaps have limiting variance $1/(1-2b^2)$. At $b=0$ one recovers the usual local law. When $\liminf b_n\ge1/\sqrt2$ the local windows are empty with high probability.

## A related conjecture and the proof mechanism

A. Bovier and I. Kurkova, [*Local energy statistics in spin glasses*, §3.2, Conjecture 1, p. 8](https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Anton_Bovier/publications/cortona.pdf#page=8), [journal version](https://doi.org/10.1007/s10955-006-9141-8).

> For any $p\ge 3$, $\rho_p<\infty$. Moreover, $\lim_{p\uparrow\infty}\rho_p=1/\ln 2$.

Here $\rho_p$ is their supremum in (13) over all tuple lengths and feasible overlaps with invertible covariance. Theorem 3 gives $\rho_p=\infty$ for every finite $p\ge3$. Taking $1+d^{2p}$ configurations whose columns consist of independent signs of mean $1/d$ gives a ratio at least $d^2/2$.

This obstruction affects the actual level counts. At positive fixed densities below $c_p$, sufficiently high factorial moments grow exponentially even though the counts converge to Poisson. Rare samples containing many similar states can dominate the moments. The proof removes such neighbors and controls the probability of removal even after conditioning on **several exact energy values**. A Gaussian comparison treats all overlap magnitudes in a sector together. An independent small noise component converts a bound on the total weight into a bound for exponentially short intervals. A separate argument using fluctuations perpendicular to a fixed configuration handles equality at the transition.

## Why this does not follow directly from earlier results

Bovier and Kurkova's Theorem 2 requires a bound that the construction above disproves for every positive density. The scalar threshold itself was known from [tensor detection](https://arxiv.org/pdf/1809.06790#page=7) and [spin glass theory](https://arxiv.org/pdf/2408.14630#page=4). The fixed-strength results there do not control several exact energy constraints, exponentially short intervals or the approach to criticality at a variable rate. Section 11 derives the detection window from the local estimates. The [audit](audit.md) details the comparisons and limitations.

## Reproduction

Use Python 3.10 or newer with assertions enabled. No third-party packages are required.

~~~sh
python3 -I verify.py > actual.txt
diff -u verification.txt actual.txt
~~~

[verify.py](verify.py) runs the finite identities, [tensor tests](tensors.py) and the [rational certificate](spin_bound.py). The expected output is [verification.txt](verification.txt). For the PDF, keep [main.tex](main.tex) and [proof.tex](proof.tex) together and run the following command twice.

~~~sh
pdflatex -jobname=local-rem main.tex
~~~

OpenAI Codex and parallel AI agents prepared and checked this work. The analytic proof and the finite checks have no human peer review or proof-assistant certification.
