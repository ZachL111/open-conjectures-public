# Relation to earlier work

The manuscript investigates a joint prediction for a particular family. Independence across the four twists is an additional part of that prediction. It does not follow from identifying the symmetry class of one twist.

## Arithmetic results

- [Andrade and Baluyot](https://arxiv.org/abs/1802.03413) give a prime-modulus one-level theorem and a 75% central nonvanishing bound under GRH. Four marginal failure bounds of one quarter leave the intersection estimate at zero. The example after Theorem 6 explains the limitation even if one keeps all the indicated one-label moments.
- [Rubinstein](https://www.math.uwaterloo.ca/~mrubinst/publications/DMJ.pdf), [Gao](https://arxiv.org/abs/0806.4830) and [Hughes and Rudnick](https://arxiv.org/abs/math/0206289) are precedents for restricted-support moments, symmetry and majorants. Theorem 2 uses standard explicit-formula arguments. It treats several labels with a common prime, including Frobenius constraints in varying fields. The pivot step removes the quadratic relations before applying [effective Chebotarev](https://arxiv.org/pdf/1709.07609).
- [Li](https://arxiv.org/abs/2612.25932) studies the second moment at the center for prime conductors. The present problem requires control over the locations of zeros in a whole interval.
- [Bui, Florea and Milinovich](https://arxiv.org/abs/2604.11941) and [the sequel](https://arxiv.org/abs/2607.21532) treat four twists averaged over characters of a common large prime modulus. Such an average can miss the quadratic character for every modulus.
- [Carneiro, Chirre and Milinovich](https://arxiv.org/abs/2109.10844) develop one-level Fourier optimization. [O’Neill, Kirkby, Astra and Fable](https://charlesponeill.com/maths-releases/chowla-nonvanishing/chowla-nonvanishing.pdf) allow a squared amplitude to depend on the zeros in a larger family of fundamental discriminants. That method motivates Section 3. Remark 4 analyzes a normalization constraint at the smaller bandwidth here. The interval argument also accounts for an unknown position of the first pair.

## Random measures

- [Tao](https://terrytao.wordpress.com/2019/05/08/the-alternative-hypothesis-for-unitary-matrices/) treats the finite cyclic ensemble underlying the ordinary trace calculation. [Lagarias and Rodgers](https://arxiv.org/abs/1907.03391) study lattice mimicry for the stationary sine process. Section 5 uses reflection, an even central multiplicity and dependence among the signs of the sectors.
- [Kim, Proposition 9.2](https://hexagonmath.org/pdf/2612.06431v1) gives a precedent for a perturbation undetectable by restricted correlation tests. That construction uses a random lattice offset. [Lee](https://doi.org/10.1080/03610929608831759) discusses classical Sarmanov distributions with prescribed marginals.
- Section 6 works directly under the continuous symplectic law. The key step is the construction of a bounded signed kernel that reproduces arbitrary centered conditional means at the first point in a finite window while annihilating all the stated factorial tests. This yields the local perturbation theorem for the complete joint law of those first points.

## Scope of the checks

The review covered research papers, arXiv, Hexagon and public GitHub material. Queries included prime-conductor low-lying zeros, simultaneous quadratic twists, the first zero under Frobenius conditions, symplectic lattice mimicry, fixed-bandwidth factorial statistics and determinantal gap couplings. No direct match for the four interval estimates or the exact-marginal perturbation theorem was identified. The search is incomplete. General results phrased in other terms could subsume parts of the argument.

The [Langlands project declaration](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L22706-L22715) motivates the specified analytic inputs. The paper uses classical statements of those inputs. It does not require the full general linear group correspondence and does not certify a Lean translation. See the separate [MIT verification record](https://math.mit.edu/~drew/gln/) for the revision tested there.
