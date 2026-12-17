# Sources and novelty search

**17 December 2026** · [Paper](nondeterministic-excursions.pdf) · [Derivation and tests](audit.md)

**Finding.** I found no earlier proof of the three finite-alphabet statements and no theorem from which the full result followed directly. The most relevant earlier construction compares nearby computations of a transducer. The most convincing apparent solution on GitHub concerns a different theorem of the same paper. This is a dated search assessment. It cannot establish priority.

## Problem and scope

Élie de Panafieu and Michael Wallner, [*Combinatorics of nondeterministic walks*, arXiv:2311.03234v2](https://arxiv.org/abs/2311.03234v2), revised 12 May 2026. All numbering below refers to v2.

- [Definitions 1.1–1.3](https://arxiv.org/pdf/2311.03234v2#page=3) supply the walk model and the existential counting convention. A word may have many compatible walks. The generating function counts the word once.
- [Section 5, p. 35](https://arxiv.org/pdf/2311.03234v2#page=35) defines the translated, pruned arithmetic progressions used as types. The manuscript uses this exact meaning of type.
- [Conjectures 6.4 and 6.6, Definition 6.5 and Conjecture 6.7, pp. 45–46](https://arxiv.org/pdf/2311.03234v2#page=45) ask for finitely many types covering the reachable sets of meanders, a deterministic automaton assigning those types with separate threshold tests on both extrema, and algebraicity of the excursion series. The authors call 6.7 their main conjecture.
- [Section 1.2, p. 6](https://arxiv.org/pdf/2311.03234v2#page=6) and [Section 7, p. 48](https://arxiv.org/pdf/2311.03234v2#page=48) ask about unambiguous grammars. Section 7 specifies the finite-family reading of 6.7. We use it throughout. With all letters $\{0,n\}$ for positive $n$, even the unweighted coefficient of length one would be infinite.

The [earlier short paper](https://arxiv.org/abs/1812.06650), Wallner's [Oberwolfach slides](https://www.dmg.tuwien.ac.at/mwallner/files/2026_Wallner_NondeterministicWalks_MFO.pdf), the [workshop report](https://ems.press/content/serial-article-files/53596#page=51), de Panafieu's [2026 Lattice Path Conference slides, last part](https://lpc2026.conf.tuwien.ac.at/pdf/slides/panafieu.pdf#page=22) and [Wallner's publication list](https://www.dmg.tuwien.ac.at/mwallner/) were status checks. The LPC presentation still lists the assertion for general excursions as a conjecture.

## Could it be an immediate consequence?

| Source or route | What is available | Remaining issue |
|---|---|---|
| Source paper, Theorems 3.7 and 4.6 | Algebraicity in the Dyck and Motzkin models. | Arbitrary sets of steps can have large gaps. Expanding long steps into unit steps can turn one input letter into many encodings, losing the count of distinct words. |
| Theorem 5.1 and Propositions 5.4–5.5 | Algebraicity for bridges and structure for unconstrained sums. | The word $\{-1\}\{1\}$ is a bridge and fails the prefix condition. Truncation after every step affects the reachable sets. Algebraicity alone also gives no unambiguous grammar. |
| Theorem 6.1 | Taking every maximum suffices to determine feasibility and the largest final height. We use this observation in Sections 3 and 4. | The minimum among feasible endpoints cannot be obtained by taking every minimum. For $\{0,2\}\{-1\}$ the only feasible endpoint is 1. |
| Theorem 6.3 | Reflection symmetry under reversing a word and negating its steps in a symmetric alphabet. | It supplies no word-counting grammar or proof of algebraicity for arbitrary alphabets. |
| [Theorem 6.8, pp. 47–48](https://arxiv.org/pdf/2311.03234v2#page=47) | Given a suitable automaton, algebraicity follows when every letter has a nonpositive choice. | Both the automaton and a bounded minimum matter. A letter $\{1\}$ repeated arbitrarily often breaks the minimum bound. Our Theorem 1 is independent of the automaton in Theorem 5. |
| [Sakarovitch and de Souza, STACS 2008](https://doi.org/10.4230/LIPIcs.STACS.2008.1324), Section 3.3, Property 3.9 | A lag separation construction retains computations with no earlier competitor of the same input and output within a prescribed lag. This is a close precedent for the finite comparison in Section 3. | The finite-valued decomposition does not supply a uniform improvement bound under prefix nonnegativity. A word of $n$ copies of $\{0,1\}$ has $n+1$ possible endpoints. We also compare across endpoints. Lemma 3 proves the needed bound. |
| [Render and Kambites, *Rational subsets of polycyclic monoids and valence automata*](https://arxiv.org/abs/0710.3711), pp. 1–2 | Bicyclic monoid automata connect the existential language to partially blind counters. | Recognition by a nondeterministic counter leaves the multiplicity of accepting runs unresolved. |
| [Almagor and Yeshurun, CONCUR 2022](https://doi.org/10.4230/LIPIcs.CONCUR.2022.18), Section 2 | Determinization questions for one-counter nets with acceptance by final control state. | Excursions require an exact return to zero. Ordinary final-state acceptance after nonnegative evolution does not impose that condition. |

The authors describe their [GitLab software](https://gitlab.com/depanafieuelie/non-deterministic-walks) on pp. 46–47. Their procedure starts with proposed types and tests representatives heuristically. I checked the project listing and the description in the paper. I did not audit every project file. The specific guessed degree-four equation on p. 47 is a separate question. The draft makes no claim to identify its polynomial.

## GitHub checks

Searched GitHub code, repository descriptions and READMEs, issues, pull requests and commit messages. Counts below describe returned matches during the search and may change.

| Search | Result inspected |
|---|---|
| Code containing `"nondeterministic walks"` or `"2311.03234"` | Five and eight results respectively, including bibliographic lists, numeric coincidences and a [paper dossier](https://github.com/oneski/left-to-solve-dossiers/blob/main/dossiers/arxiv-2311.03234.md). |
| Code containing `"N-excursions" "Wallner"`, `"meander automaton"`, `"nondeterministic excursions"`, `"N-excursions" "unambiguous"` or `"lag separation" "one-counter"` | No matching code returned. |
| Code containing `"N-excursions" "algebraic"` or `"N-meanders" "excursions"` | Eleven and two results respectively. Inspected matches concerned other models, including fixed-composition and Brownian paths. |
| Issues, PRs and commits with `2311.03234` | One issue, five PRs and seven commits. The relevant formalizations examined concern reflection. Search by the title and by phrases including `meander automaton` and `nondeterministic excursions` gave no competing proof. |

The most important check was the theorem statement inside [the Lean file](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/arxiv-2311.03234.lean). The reverse-and-negate bijection corresponds to **Theorem 6.3**, already in the source paper. See also [issue 200169](https://github.com/lefttosolve2/open-math-agents/issues/200169), [PR 157197](https://github.com/lefttosolve2/open-math-agents/pull/157197), [PR 221095](https://github.com/lefttosolve2/open-math-agents/pull/221095) and [the SSmurf commit](https://github.com/SSmurf/LeftToSolve/commit/b73108049b82ba69333c3b0dec8f0e6cbce67e09). Some search hits were large batches. This review did not inspect every unrelated file in those batches.

## Search breadth, attribution and limits

The web and arXiv full-text searches covered the title, author names, arXiv identifier, conjecture numbers, alternate spellings and French terminology. Follow-up searches targeted possible implications using unambiguous one-counter grammars, lag separation, bounded competitors, stateless counter nets, one-place Petri nets, Dyck substitutions, bicyclic monoids, prefix-constrained sumsets, periodic reachable sets and bounded integer relations. Site searches included GitHub, GitLab, HAL, Zenodo, OSF, Figshare, MathOverflow and MathDB. Some citation and repository APIs, including OpenAlex, Semantic Scholar and Zenodo, were inaccessible during this search. Indexing delays, unindexed material, private work and different terminology limit coverage.

The proposed contributions are the feasible bounded-comparison argument with a quadratic lower example, its application to unambiguous enumeration, and the independent residue splice and guarded transitions. Lexicographic selection, bounded lag, first-return decomposition, the algebraicity of unambiguous grammars, elementary zero-sum arguments and implicit polynomial systems are established techniques. The manuscript proves the particular steps it needs. The two Python programs were written for this investigation. The TeX layout follows [the collection’s ballot paper](../guo-wang-ballot/main.tex).

A specialist reading, newer versions of the source and further citation searches could reveal additional prior work. An earlier general theorem with the needed hypotheses would change this assessment.

### Release-day citation check

The [journal's accepted papers listing](https://escholarship.org/uc/combinatorial_theory/acceptedPapers) and the author's publication page indicated acceptance by *Combinatorial Theory*. The text checked here was arXiv v2. The [Oberwolfach report, pp. 131–132](https://ems.press/content/serial-article-files/53596#page=51) cites the paper and describes the general case as conjectural. [alphaXiv](https://www.alphaxiv.org/abs/2311.03234) and [Emergent Mind](https://www.emergentmind.com/papers/2311.03234) each displayed one citation. The citing title could not be resolved from those displays. Direct Google Scholar, OpenCitations and DataCite queries were also unavailable. A separate search of the last year's arXiv material and web-indexed Zenodo records produced no later proof. Citation coverage is incomplete.
