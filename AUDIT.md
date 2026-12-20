# Review notes for the proposed proof

This is a self-review, dated 20 December 2026. The manuscript has not been independently refereed. A proof assistant has not checked it. The main risks are in Sections 2–5, where local distribution identities are turned into global geometric information.

## What is being claimed

For a bounded Lebesgue measurable tile of positive area in the plane, with translation only and level one, the proposal proves both assertions of [Theorem 1](output/pdf/paper.pdf). Minimality is needed for the assertion about the given tiling. The existence assertion uses a minimal subsystem. A common period in the second assertion means one vector, possibly after changing the tiling. The two-dimensional periodic tiling conjecture in full remains open.

## Points to check first

| Pages | Potential failure | Safeguard in the manuscript |
| --- | --- | --- |
| 2–4 | A pair of tiny translations can agree to every power of the largest displacement. | Use the *smallest* separation, group the distances comparable to powers of it, then apply the Wronskian estimate before normalizing the Taylor polynomial. The exponent is fixed before the truncation order is chosen. |
| 3–4 | An annihilating polynomial may have repeated nonlinear factors. | Divide the common polynomial by one copy of the irreducible factor. Work in the quotient with that factor killed, then replace this one occurrence by a univariate polynomial. |
| 5–7 | There may be no two-sided boundary traces in the usual sense. | Take essential cluster values of the finite list of coefficients. The other directions are continuous into local slice L¹. Differences of limiting labels are analytic and finite-valued, hence constant. A pair of traces suffices. |
| 6–7 | A singular set can be dense. | Accumulating parallel singular lines give zero distributional Cauchy data in every transverse direction. At isolated crossings the antipodal sum is constant. Uniqueness of the direction uses local translation invariance on overlapping charts. |
| 7–8 | New displacement classes could be transverse to the first partition. | Preserve the original colors under translations tangent to the first partition. In oblique coordinates both color intersections within the new class translate by the same vector. This forces an exact local period of the original coloring. |
| 8–10 | The projection weights can tend to zero and the support need not have bounded local counts. | The torus argument uses the growth of the **sum of weights**. At all regular points the same positive measure dominates the Fourier transforms of tangent limits. There is no assumption of a uniform lower bound on atom weights. |
| 10–12 | Two incommensurable carriers can share an isolated site. | Nonconstant windows for a color would have to stay in a bounded region. Minimize the number of carrier families in the hull and rephase them by translations. Each family then occurs relatively densely. Reapply the argument to this new, recurrent two-color split. |
| 12–15 | A whole column might disappear in a limit. | The one-dimensional cut gives a triangular integer system before periodicity of occupancy is used. Its vertical factors yield finitely many possible difference means. The real recurrence for the weights gives periodicity. Minimality and comparison in a common period exclude missing columns. |
| 15–17 | A shift limit may change the original FLC tiling. | The limit stays in the same minimal subsystem. Periods of the finitely many labeled sets persist upon taking simultaneous limits back to the given set. |
| 17–18 | Three phases can represent a binary set without any period. | The mean on every lattice line is strictly between zero and one. Any overlapping active neighbor must be a complementary three-phase site. This makes an overlap component finite and produces two different finite translates with identical union, contradicting Fourier injectivity. |
| 18–20 | Separate doubly periodic pieces need not have commensurable lattices. | Keep horizontal components of period vectors in one discrete subgroup. Convolution of the integer column counts on the horizontal circle forces rational ratios of vertical periods. No corresponding conclusion is drawn about the shears. |

## Independent ways to test the argument

1. In Lemma 3, specialize the curve to the parabola and the displacements to two coordinate directions and zero. The reduced determinant vanishes identically only when two of those points coincide. The general proof needs algebraic separation for every cluster size.
2. In Proposition 6, allow more than two cluster values at the same transverse location. The trace calculation works pair by pair. The reduction to two labels is only used at isolated crossings with constant sectors.
3. In Theorem 8, the positive weight hypothesis is used twice, for the linear sum bound after lifting the recurrence and for a common Fourier majorant at every tangent point. The argument gives no comparable conclusion for arbitrary signed measures.
4. In the last section, two doubly periodic pieces generated by the common vertical vector and different irrational shears illustrate why the proof stops at one common period. The manuscript imposes no equality of those shears.

## Reproducibility

Run `python check.py` with SymPy installed. It checks oriented sector transitions through eight lines, 5,280 disjoint finite weighted masks including 2,696 with different heights, finite rotations with a zero anchor, a symbolic Wronskian, and the branch records. The finite cyclic test checks a model of the irrational-orbit step. It cannot establish the infinite statement. None of these computations is used as a proof of an analytic assertion.

Run `python build.py` with pdfLaTeX, PyMuPDF, pypdf and ReportLab installed. It typesets the manuscript twice and checks references, outlines, link destinations, page count and page bounds. The [source entry point](paper.tex) also compiles directly without the added navigation.
