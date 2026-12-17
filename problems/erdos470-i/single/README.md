# One odd prime in the divisor sum

[Preprint](single.pdf) · [LaTeX](main.tex) · [Run the checks](verify.sh)

This unrefereed note addresses [Erdős 470(i)](https://www.erdosproblems.com/470). It proposes a uniform exclusion for divisor sums supported on 2 and a single unrestricted odd prime. The existence of an odd weird number remains open.

For any odd integer $n$ with $\gcd(n,\sigma(n))=1$ and $\sigma(n)=2^A q^h$ for some odd prime $q$, the proposed theorem gives $\sigma(n)/n<991/500$. Consequently every odd $n>3$ with $|\sigma(n)-2n|=2$ needs at least two distinct odd primes in its divisor sum. For weird numbers there is one remaining case with at most one odd prime in the divisor sum. Such a number would be squarefree, divisible by 3 and have $3$-smooth divisor sum.

The local exponent analysis, spacing argument and certificate at 31 follow [Andrew Regnier's notes](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/smooth_divisor_sums.md). His [length argument](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/length_leaders.md) bounds the size of the shared prime. The unrestricted exclusion here applies a cyclic height inequality from the [proof of Beal's conjecture](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Beal). Its precise specialization and all local estimates appear in Lemma 3.

For prime repunits in the finite comparison, see also [Grantham’s corrected computation](https://arxiv.org/abs/2410.03677v3). Our separate check of distinct values includes composite repunits as well.

## Reproduction

Run `sh verify.sh` using Python 3.9 or newer with assertions enabled. Both programs use standard-library arithmetic and compare their outputs with the stored transcripts.

| Program | Scope |
|---|---|
| [check.py](check.py) · [output](check.txt) | Rational bounds for the height and index constants. Small primes via root spacing and explicit successor tails. Collision test by an ordered merge of complete repunits. |
| [alternate.py](alternate.py) · [output](alternate.txt) | Trial division and the written repunit classification for small primes, using a different successor cutoff. Collision test using distinct residues modulo $2^{127}-1$. Direct divisor sums for the certificate and small signed offsets. |

The [independent checks at MIT](https://math.mit.edu/~drew/beal/) concern Beal's conjecture and Fermat's Last Theorem at the cited source revision. The [formalization](lean/) checks Lemma 3 assuming the exact intermediate predicate. The repunit bounds and divisor-sum arguments remain written proofs. Independent expert review is outstanding. OpenAI Codex assisted with the mathematics, code and writing. No priority claim is made.
