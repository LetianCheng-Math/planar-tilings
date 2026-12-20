# Problem statement and priority search

Search conducted on 20 December 2026. I did not find a public claim proving both assertions of the measurable extension below. This records a bounded search and does not establish priority.

## The precise question

[De Dios Pont, Grebík, Greenfeld and Madrid, Theorem 1.3 and Remark 1.3](https://arxiv.org/pdf/2610.15785v1#page=3) give weak periodicity of every minimal translational tiling by an axis-parallel polygonal set and existence of a quasi-periodic tiling with a common nonzero period. They discuss the extension to arbitrary polygonal and bounded measurable sets as open on [page 4](https://arxiv.org/pdf/2610.15785v1#page=4). Their topology is the weak topology of the point measures. This draft addresses both conclusions of Theorem 1.3 for bounded measurable sets of positive area. It is not a claim to all of their separate conclusions, e.g. decidability.

[Greenfeld and Tao, Question 10.2](https://arxiv.org/pdf/2211.15847v3#page=46) includes the full periodic tiling problem on the plane. The conclusion requested there would impose a full-rank common lattice. That question remains outside the claim here.

## Nearby results

- [Chen, Finite local complexity and periodic translational tilings of the plane](https://github.com/shiwei-math/planar-flc-tiling-periodicity/blob/9cb8a6052bc5bb570de7ad31fd8822b150be477b/main.tex) establishes periodic existence in the presence of an FLC complement and handles several special projections. The text explicitly leaves weak periodicity of the given FLC complement aside. The arguments about auxiliary cuts, directional averages, strip repetition and the first column are adapted in this draft with attribution.
- [Martin, Half-line density, spectral generation and lattice structure of crystalline measures](https://hexagonmath.org/pdf/2611.00744v3) obtains a two-carrier density criterion and constructs exponential annihilators. We use the shift-count idea of Proposition 2.2. Our weighted projection starts with local finiteness and an upper mass bound, without assuming a linear count of projected sites.
- [Greenfeld and Tao, The structure of translational tilings in ℤᵈ](https://arxiv.org/abs/2010.03254) and [Some variants of the periodic tiling conjecture](https://arxiv.org/abs/2505.06757) treat discrete convolution equations. Higher-level tilings can have different weak periodicity behavior. Proposition 15 of the present draft uses level one.
- [Wang, A cubic tiling that is not weakly periodic](https://github.com/zianyan233/greenfeld-tao-non-weakly-periodic-tiling) treats the existence of individual non-weakly-periodic cube tilings in dimensions at least three. The present draft is planar.
- [The axis-parallel formalization](https://github.com/jaumededios/Tiling) implements the corresponding polygonal results. The records for [MathNotSlop](https://github.com/alexlegeartis/MathNotSlop), [mathematical-research-notes](https://github.com/chuyangchen-math/mathematical-research-notes), [kiwi-math-slopdrop](https://github.com/aadrianvv/kiwi-math-slopdrop), and other multi-topic collections are included below. Some results about tiling cohomology, multiple tilings or one-dimensional quasicrystals use similar words.

## Context for the revised sections

[Fan and Kiss, Positive-definite weak tilings in cyclic groups](https://arxiv.org/abs/2612.15147) report a positive-definite weak tiling without an ordinary tiling at order 324,000, and an equivalence result for groups with two prime divisors. Their weak tiling is a condition on a set and a weight in a finite group. It differs from weak periodicity of a set of centers in the plane. In Sections 12–13 the slice weights can vary with the transverse position. The proof uses a single coloring of the centers across those slices, disjoint masks and dilation by units. It does not infer an ordinary tiling from an arbitrary weighted convolution.

The rational-class argument in Section 11 uses the [Skolem–Mahler–Lech theorem](https://encyclopediaofmath.org/wiki/Skolem-Mahler-Lech_theorem) on each arithmetic progression separately. The integer compatibility argument in Section 14 uses Smith normal form and ergodicity of every nonzero power of an irrational circle rotation.

A further web search on planar measurable tilings, periodicity and shears did not identify a resolution of the general planar question. The branch records below are the original search snapshots. They do not establish novelty for the new finite-group arguments.

## Search scope and limitations

Public web searches included arXiv, Hexagon, GitHub, author pages, the paper identifier, and combinations of planar, measurable, weakly periodic, quasi-periodic, minimal tiling, translational tile and finite local complexity. The [15 public GitHub searches](literature/search.tsv) used repository, issue and code search. Up to the first 100 results were retrieved for each query. The broadest query was truncated. Code search alone cannot certify coverage of non-default branches.

For the [24 repository snapshots](literature/branches.tsv), all 2,523 listed branch tips, including 2,499 non-default tips, were checked locally. Within each repository identical blobs were read once across branches. Counts totaled 298,274 objects, of which 295,413 were treated as text, 1,930 as extractable PDFs and 931 as other binary files. PDF extraction used embedded text without OCR. The match filters included the paper identifiers and combinations of tiling, weak or quasi-periodicity, Greenfeld, finite local complexity, tectonic plates, and positive crystalline measures. The scan was a filter followed by inspection of relevant matches. There was no human reading of every object.

Another [122 branch tips](literature/paths-only.tsv) of the large Tengoku repository received a file-path search only. The indexed match was in an aperiodic monotiles library. This count is separate from the content scan. Timestamps record collection of remote branch lists. Branches can move, and the snapshots omit historical revisions outside the tip trees, unlinked repositories, private work, unindexed drafts, text obscured by notation and other languages, and changes after the search.
