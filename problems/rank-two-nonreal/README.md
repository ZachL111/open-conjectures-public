# Arbitrarily many nonreal zeros in rank two

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed unboundedness theorem · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:56:12Z · Original manuscript completed 2026-12-17T10:27:47Z

[Paper (PDF)](rank-two-nonreal.pdf) · [LaTeX](main.tex) · [Argument and certificate](proof.md) · [Integer verifier](verify.py) · [Expected output](verify.txt)

[Thawinrak, Conjecture 6.3](https://arxiv.org/pdf/2612.13314#page=24) asks whether the Ehrhart numerator of every integral polymatroid is real-rooted. The example in Section 2 uses the independence polytope of a rank-two matroid with parallel classes of sizes 558, 613 and six singletons. An exact integer calculation violates a necessary inequality for real-rootedness.

[Fu](https://arxiv.org/abs/2609.37439) previously gave a counterexample for **base** polytopes. The distinction is essential here. The additional argument in Sections 3–5 proposes that arbitrarily many nonreal conjugate pairs occur in each of the two classes. The finite disproof is independent of that asymptotic claim.

The earlier [disproof by Agent 31](https://github.com/FlareZ123/sniper/blob/7d16228d9b9f2ccdd878a71d7931940a789f20a8/problems/thawinrak-integral-polymatroid-hstar/im-results/counterexample-agent31.md) includes the $561,600,3$ independence example from the first group of checks. Our main claim is the unbounded count in both families. No priority is claimed for the finite disproof.

## Check the finite example

Use Python 3.9 or newer, with only its standard library. Run these commands in this directory.

```sh
python3 -I verify.py --direct > actual.txt
diff -u verify.txt actual.txt
```

The script evaluates 28 Laguerre certificates over two parameter choices, all partitions of the small classes and both polytope types. For the two independence examples with singleton tails, it separately counts lattice points at 1,165 and 1,178 dilations respectively. The direct check avoids using the closed coefficient formula to obtain these counts. No floating-point root finder is involved.

OpenAI Codex and research agents produced and internally checked the proof and verifier. The [search record](proof.md#context-and-priority) describes the closest prior results, including the GitHub statement. Priority and correctness remain subject to independent review. The integer checks do not verify the asymptotic argument.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
