# Prior work and search record

**17 December 2026**

The manuscript uses the numbering of the arXiv versions.

- [Kellner, Conjecture 2](https://arxiv.org/pdf/1003.1646) concerns consecutive ordinary power sums. At $m=3$ there are exceptions, so the ordinary statement here starts at $m=4$.
- [Baoulina and Moree, Theorems 4 and 6, Lemma 11 and Proposition 4](https://arxiv.org/pdf/1510.06064) exclude coefficients $2\le a\le1500$ and derive the irregular-pair and helpful-pair tests used here. Their final remark in Section 5 excludes five classes of powers of 37 modulo 12. Their Sections 6–7 discuss the ratio 6780. Proposition 7 proves a divisibility condition on the exponent. The separate Python example combines it with one additional helpful pair.
- [Baoulina, Theorems 1 and 3 and Lemmas 8–9](https://arxiv.org/pdf/1804.04646) obtains the same coefficient range for odd bases and shows that the same helpful pairs apply to both equations.
- [Power values of power sums, Theorem 3.7](https://arxiv.org/pdf/2306.05168) records the ordinary coefficient bound of 1500. The equation with the multiplier on the right-hand side is a distinct problem.
- The transform routine is adapted from the project’s earlier *Divisibility and denominator digits in the Erdős–Moser equation*. The new verifier is self-contained. It checks all even indices for each prime in the range and uses weighted modular conditions at the leaves.

Searches covered the web and arXiv full text, with targeted searches for 2025 and 2026 work. Terms included the paper titles, author names, the Kellner–Erdős–Moser equation, forbidden integer ratios, consecutive power sums, odd bases, helpful pairs, irregular primes, prime powers, powers of 37, 1500, 1501, 6779, 6780, 10000, 100000 and 203341. Direct GitHub code queries included the equation name with different spellings, “Kellner” with “Moser” and “helpful pairs”, “Forbidden Integer Ratios” with “power sums”, and the numerical triple 6779, 119220, 203341 with “Kellner”. I located no matching larger range or explicit exclusion of 6780. The result is a computational extension using established methods. Unindexed computations, unpublished work and equivalent deductions remain possible.
