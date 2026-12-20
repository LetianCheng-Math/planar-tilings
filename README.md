# Weak periodicity of measurable translational tilings of the plane

**Letian Cheng · Research draft · 20 December 2026**

[Read the 20-page manuscript](output/pdf/paper.pdf) · [Proof audit](AUDIT.md) · [Literature and branch search](LITERATURE.md) · [LaTeX source](paper.tex) · [Finite checks](check.py)

This is a proof proposal. It uses unconditional arguments and has not been peer reviewed or formally verified.

## What the draft proposes

Suppose a bounded Lebesgue measurable set of positive area tiles the plane by translations, with exactly one tile at almost every point. The shape may have holes, disconnected pieces or an irregular boundary.

1. Every topologically minimal tiling splits into finitely many disjoint sets of translation vectors, each with a nonzero period.
2. The shape admits a possibly different tiling by a finite union of translates of full-rank lattices. Those lattices have a common nonzero vector.

These are the two conclusions of [de Dios Pont, Grebík, Greenfeld and Madrid, Theorem 1.3](https://arxiv.org/pdf/2610.15785v1#page=3), extended from axis-parallel polygonal sets to the measurable setting raised in [Remark 1.3](https://arxiv.org/pdf/2610.15785v1#page=4).

The **full planar periodic tiling conjecture remains open**. It asks for two independent common periods. Once the vertical periods agree, different horizontal shifts may still lead to incompatible vertical displacements.

## Reading the proof

| Pages | Argument |
| --- | --- |
| 2–7 | Small translations and the rigidity of how classes of tiles can move |
| 7–12 | A positive weighted projection on the line and its arithmetic structure |
| 12–15 | Simultaneous section equations and persistence of columns under limits |
| 15–18 | The lattice alternative and the obstruction to three nonperiodic phases |
| 18–20 | Replacement by periodic pieces and a common period |

The main dependencies on prior ideas, including Chen's recent FLC argument and Martin's shift count, are detailed in the [literature notes](LITERATURE.md). Build instructions and the most important points to reproduce are in the [audit](AUDIT.md).
