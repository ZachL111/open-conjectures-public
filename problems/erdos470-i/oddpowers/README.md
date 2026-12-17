# Odd exponents and large prime supports

[Preprint](oddpowers.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Transcript](check.txt)

This unrefereed paper gives proposed necessary conditions for [Erdős 470(i)](https://www.erdosproblems.com/470) and [Erdős 828](https://www.erdosproblems.com/828). Both existence questions remain open.

## Results

Assume every prime factor of $n$ is at least $B$, for sufficiently large $B$. Let $E(n)=\sigma(n)-2n$ and let $\omega(n)$ count distinct prime factors.

- A weird number whose positive prime exponents are all odd satisfies $\log(n/E(n))>B^{2.0308}$. This includes squarefree weird numbers.
- For a weird number failing that bound, the primes between $B^{1.932}$ and $B^{2.0308}$ occurring to positive even exponent have reciprocal sum greater than $0.000014$.
- For each fixed nonzero integer $a$, a composite solution of $\varphi(n)\mid n+a$ satisfies $\omega(n)>B^{2.0308}$. This includes Lehmer's totient problem at $a=-1$.
- The same bound on $\omega(n)$ applies to composite solutions of $\sigma(n)\equiv a\pmod n$ when the indicated reciprocal sum is at most $0.000014$. In particular, it applies to $E(n)=\pm2$ with all positive exponents odd.

The argument gives no numerical lower cutoff for $B$.

## Idea and dependencies

If a prime $q$ occurs to odd exponent and $p\mid q+1$, then $p\mid\sigma(n)$. If only a few primes can divide both $n$ and $\sigma(n)$, many such $p$ must be missing. The proof varies the upper cutoff on $p$ with the size of $q$. Within this range, all the related $q$ together cost at most $(1+o(1))/p$ in reciprocal weight. A Selberg sieve combined with Bombieri–Vinogradov controls what is lost beyond the cutoff. The totient version uses $p\mid q-1$.

Andrew Regnier's [size estimate](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/roughcost.md) and [relative-excess bound](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/roughglobal.md) give the earlier exponent $2+10^{-7}$ in the weird-number case. The preprint uses the companion papers on [shifted primes](../shift/) and [extracting a prefix](../pressure/).

Run `sh verify.sh` with Python 3.10 or newer. The check uses exact fractions on 2,000 intervals and tests the sieve identities in 60 finite examples. The shifted-prime constant has a [separate certificate](../shift/). The analytic arguments remain unrefereed and have not been formally verified. OpenAI Codex assisted with mathematical derivations, internal review, programming and writing. No priority claim is made.
