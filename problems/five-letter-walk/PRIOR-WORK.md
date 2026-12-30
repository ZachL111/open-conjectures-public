# Prior work and scope

Literature and repository review on 30 December 2026.

## What the result settles

[Cambie, Kalviainen and Shallit, §6, p. 14](https://arxiv.org/pdf/2609.20366#page=14) explicitly ask whether the dimension-six standard-basis walk without three collinear vertices can be improved to dimension five or four. [Shallit, §5, p. 8](https://arxiv.org/pdf/2609.05780#page=8) lists a cyclic morphism of length fourteen as a candidate for five. Our proof uses the same cyclic relabeling convention with a different morphism of length 133 and resolves the **existence question in dimension five**. It does not address that specific candidate or settle dimension four. The authors' [basis-walk repository](https://github.com/q5m-ai/basis-walk) describes the previous three-, four- and six-dimensional results. Their five-dimensional example there embeds a walk avoiding four collinear points.

The [joint minimum formulation](https://github.com/q5m-ai/erdos-193/blob/main/research/unit-step/JOINT-MINIMUM.md) distinguishes the least standard-basis dimension $d_*$ from the minimum size $s_*$ of a single fixed step set in three dimensions. The [research checkpoint](https://github.com/q5m-ai/erdos-193/blob/main/research/unit-step/AI-CHECKPOINT.md) records the lower bound $4\le d_*$ from ternary abelian squares. This work gives $4\le d_*\le5$. Its standard-basis conclusion gives finite three-dimensional projections of arbitrary prescribed length by the elementary argument in the joint formulation. It leaves $s_*\le5$ unproved.

## Nearby questions

The original unrestricted [Erdős #193](https://github.com/q5m-ai/erdos-193) already has a negative answer by [Cambie and Kalviainen](https://arxiv.org/abs/2609.01766). Allowing arbitrary bounded steps changes the question. The [earlier seven-letter construction](https://github.com/farev/Matematica/blob/main/conjectures/collinear-walks/NOTE.md) does not give five positive basis steps. [This benchmark](https://github.com/ArtificialZeng/AI-Has-Taste/blob/33b4ec08b57fb6b31c657adeb009b77d68254830/reproducible_source_code/BigMac2/BM2-B27-P03/source/problem.md) asks about Shallit's particular length-fourteen seed. [Four integers for additive squares](https://hexagonmath.org/pdf/2612.04047v1) and ordinary abelian-square avoidance on four letters concern adjacent blocks of equal length. Equality of frequency vectors across different lengths is an additional condition in the present question.

The search included the papers' authors and their GitHub projects, variants of Brown–Gerver–Ramsey, positive standard-basis walks, collinear triples, weak abelian and weakly abelian squarefree words, and the length-fourteen string. It also covered direct web indexes, recent preprint listings, GitHub commit queries and the cited research notes. No earlier resolution of the dimension-five existence question was located in those checks. Unindexed or private work remains possible.
