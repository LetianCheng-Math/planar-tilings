# Review notes for the proposed proof

This is a self-review, dated 20 December 2026. The manuscript has not been independently refereed. A proof assistant has not checked it. The main risks are in Sections 2–5, where local distribution identities are turned into global geometric information.

## What is being claimed

For a bounded Lebesgue measurable tile of positive area in the plane, with translation only and level one, the proposal proves both assertions of [Theorem 1](output/pdf/paper.pdf). Minimality is needed for the assertion about the given tiling. The existence assertion uses a minimal subsystem. A common period in the second assertion means one vector, possibly after changing the tiling. The two-dimensional periodic tiling conjecture in full remains open.

## Revision from the [first public version](https://github.com/LetianCheng-Math/planar-tilings/tree/c04cfaa52fc23134c8ba953cd37ee6f962cdc34f)

I did not identify a fatal gap in Sections 2–5. Four transitions needed particular attention. The changes below are intended to make the argument independently checkable.

- **Section 2, pp. 3–4.** Fix the separation exponent for bounded-degree inputs before choosing the Taylor order. The revised remainder estimate uses one test function at a time on a common smaller ball. The normalized error is smaller than every power of the next separation. A bound in terms of the largest displacement alone would fail here.
- **Section 3, pp. 5–7.** Differentiating a rough transverse coefficient pointwise would be invalid. The revised proof pairs with tangential tests and changes the integration variable first. After straightening the transverse ordinary equation, every new Cauchy datum is a combination of tangential derivatives of zero data.
- **Section 4, pp. 9–10.** The revision removes the global stratification argument. Outside the finitely many candidate flat levels choose a support point of minimum vanishing order of the annihilator. One derivative gives a regular analytic hypersurface containing the local support. A positive surface measure subset has one fixed normal, forcing that patch to be flat. This works even if the original annihilator has a repeated factor.
- **Section 5, p. 12.** The comparison now uses explicit nested intervals. The two local descriptions give small periods on a fixed interval containing the recentered window. The subsequent rephasing uses pairwise eventual inequality for a finite patch. No uniform choice of a time for all centers is needed.

## Points to check first

| Pages | Potential failure | Safeguard in the manuscript |
| --- | --- | --- |
| 2–4 | A pair of tiny translations can agree to every power of the largest displacement. | Use the *smallest* separation, group the distances comparable to powers of it, then apply the Wronskian estimate before normalizing the Taylor polynomial. The exponent is fixed before the truncation order is chosen. |
| 3–4 | An annihilating polynomial may have repeated nonlinear factors. | Divide the common polynomial by one copy of the irreducible factor. Work in the quotient with that factor killed, then replace this one occurrence by a univariate polynomial. |
| 5–7 | There may be no two-sided boundary traces in the usual sense. | Take essential cluster values of the finite list of coefficients. The other directions are continuous into local slice L¹. Differences of limiting labels are analytic and finite-valued, hence constant. A pair of traces suffices. |
| 6–7 | A singular set can be dense. | Accumulating parallel singular lines give zero distributional Cauchy data in every transverse direction. At isolated crossings the antipodal sum is constant. Uniqueness of the direction uses local translation invariance on overlapping charts. |
| 7–8 | New displacement classes could be transverse to the first partition. | Preserve the original colors under translations tangent to the first partition. In oblique coordinates both color intersections within the new class translate by the same vector. This forces an exact local period of the original coloring. |
| 8–10 | The projection weights can tend to zero and the support need not have bounded local counts. | The torus argument uses the growth of the **sum of weights**. At all regular points the same positive measure dominates the Fourier transforms of tangent limits. There is no assumption of a uniform lower bound on atom weights. |
| 11–12 | Two incommensurable carriers can share an isolated site. | Nonconstant windows for a color would have to stay in a bounded region. Minimize the number of carrier families in the hull and rephase them by translations. Each family then occurs relatively densely. Reapply the argument to this new, recurrent two-color split. |
| 12–16 | A whole column might disappear in a limit. | The one-dimensional cut gives a triangular integer system before periodicity of occupancy is used. Its vertical factors yield finitely many possible difference means. The real recurrence for the weights gives periodicity. Minimality and comparison in a common period exclude missing columns. |
| 16–18 | A shift limit may change the original FLC tiling. | The limit stays in the same minimal subsystem. Periods of the finitely many labeled sets persist upon taking simultaneous limits back to the given set. |
| 17–19 | Three phases can represent a binary set without any period. | The mean on every lattice line is strictly between zero and one. Any overlapping active neighbor must be a complementary three-phase site. This makes an overlap component finite and produces two different finite translates with identical union, contradicting Fourier injectivity. |
| 19–20 | Separate doubly periodic pieces need not have commensurable lattices. | Keep horizontal components of period vectors in one discrete subgroup. Convolution of the integer column counts on the horizontal circle forces rational ratios of vertical periods. No corresponding conclusion is drawn about the shears. |
| 20–22 | Dilation might move the target of one piece. | First keep only vertical invariance under dilation. Integrate vertically and use mixed differences modulo one. The proper mask forces the affine phase to vanish. The final rationalization of heights fixes all first coordinates. |
| 22–23 | Dilating one color may interfere with another. | Galois conjugacy applies to the **total** integer multiplicity. Vertical invariance gives integer contributions for the individual pieces. Their sum is one. |
| 23–27 | Deleting a branch of a digit tree can change a tiling. | The reweighted tree in Proposition 19 only tests colors. Every choice preserves all marginal weights in the prime coordinate, and a shared residue fixes the color across choices. Physical copies are made only of blocks that cover an entire selected region. |
| 27–28 | Smith normal form provides a signed integer point. | Lemma 20 supplies an affine constraint. Theorem 21 needs the additional hypothesis of at most two patterns so that two distinct common points give inclusion of the entire affine line. |

## Independent ways to test the argument

1. In Lemma 3, specialize the curve to the parabola and the displacements to two coordinate directions and zero. The reduced determinant vanishes identically only when two of those points coincide. The general proof needs algebraic separation for every cluster size.
2. In Proposition 6, allow more than two cluster values at the same transverse location. The trace calculation works pair by pair. The reduction to two labels is only used at isolated crossings with constant sectors.
3. In Theorem 8, the positive weight hypothesis is used twice, for the linear sum bound after lifting the recurrence and for a common Fourier majorant at every tangent point. The argument gives no comparable conclusion for arbitrary signed measures.
4. In Section 10, two doubly periodic pieces generated by the common vertical vector and different irrational shears illustrate why agreement in height does not imply a second common period. Theorems 18 and 21 construct replacements under extra hypotheses.
5. In Section 13 the combined order set uses only differences of two positions in the **same** transverse support. Taking differences between supports can spuriously connect colors. A subgroup reduction must work for every retained block at once.

## Reproducibility

Run `python check.py` with SymPy installed. It checks oriented sector transitions through eight lines, 5,280 disjoint finite weighted masks including 2,696 with different heights, finite rotations with a zero anchor, a symbolic Wronskian, and the branch records. The finite cyclic test checks a model of the irrational-orbit step. It cannot establish the infinite statement. None of these computations is used as a proof of an analytic assertion.

Run `python grid_check.py` with SymPy. This separately checks Proposition 19 under the two generation hypotheses. For each nontrivial partition of the character orders, the code imposes the corresponding cyclotomic zero equations on the two nonnegative measures. The extreme rays of each cone have minimal support, and their unions give all supports. The test takes all unions of sets of internal difference orders, so a different support can occur on each section. The zero sets at either extreme give connectivity immediately by generation. Translating to contain zero preserves the test. A pair is counted once per choice of the prime coordinate. Small squarefree orders are tested in both orientations.

| Order | Prime coordinate | Center support and order-set pairs | Disconnected |
| --- | --- | --- | --- |
| 6 | 2 and 3 | 84 | 0 |
| 10 | 2 and 5 | 1,228 | 0 |
| 12 | 3 | 8,636 | 2 |
| 14 | 2 and 7 | 18,396 | 0 |
| 18 | 2 | 500,959 | 9 |
| **Total** | | **529,303** | **11** |

As a hand check at order 12 take centers at 0, 1, 4, 5, 8, 9 with multiplicity one. The profile of weight 1/2 on 0, 3, 6, 9 and the profile of weight 1 on 0, 2 both convolve with those centers to give one. Their internal difference orders together are 2, 4, 6. The forced color components are the pairs {0, 9}, {1, 4}, {5, 8}. For the first pair the output supports are {0, 3, 6, 9} and {0, 2, 9, 11}, respectively. Each contains one representative of every residue modulo four. Translation by 0, 4, 8 fills the group for either support. This is an example of the finite projection equations only.

Run `python build.py` with pdfLaTeX, PyMuPDF, pypdf and ReportLab installed. It typesets the manuscript twice and checks references, outlines, link destinations, page count and page bounds. The [source entry point](paper.tex) also compiles directly without the added navigation.
