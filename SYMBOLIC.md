# Two periods for three distinct primes and for two prime squares

**Letian Cheng · Research addendum · 24 December 2026**

This is a computer-assisted proof proposal. It has not been independently reviewed or formally verified.

**Theorem.** The finite assertion of [GRID, §1](GRID.md) holds for a cyclic group of order $pqr$ or $p^2q^2$, where the primes in each expression are distinct. Consequently, subject to the reduction in [the paper](output/pdf/paper.pdf), the same two classes of effective horizontal grid orders admit a tiling with two independent periods. There is no size bound on the primes.

Together with the earlier prime-power and $p^a q$ arguments this covers every order with at most three prime factors counted with multiplicity. The unrestricted planar conjecture remains open in this work. For example the argument does not cover all representations of order $60=2^2\cdot3\cdot5$.

## 1. What must be excluded

Write $n$ for the rational probability on the coloured centres $C$, and $\sigma$ for any one of the section probabilities on supports $S$. We have $n*\sigma=1/N$ on the cyclic group of order $N$. Write $F$ for the nontrivial divisor orders. Use these three sets.

* $Z\subseteq F$ consists of the frequency orders where $n$ vanishes. By Galois conjugacy $n$ is nonzero at every frequency of each remaining order. Every $\sigma$ therefore vanishes at $F\setminus Z$.
* $D$ is the union of the orders of nonzero differences inside individual supports $S$.
* $R$ is an upper bound for the orders of differences between centres of different colours. Initially $R=F\setminus D$, by the order exclusion.

The goal is to retain separate subsets of one colour whose translates fill every section, using the same translations in all sections. The passage to the plane and the following reductions are in [GRID, §§1–2](GRID.md). All proper divisors are covered by the prime-power and $p^a q$ arguments. Thus we may assume that the centre differences generate the group and that $D$ and $R$ each have lcm $N$. We may also require the same lcm for both $Z$ and its complement. Otherwise one side of the convolution has a common prime-order period and the quotient lemma applies. A monochromatic set of centres gives the desired conclusion immediately.

We enumerate the possible $Z,D$ with those properties. For every $d\in D$ we need **some** section containing a pair of difference order $d$, with all its nonzero difference orders in $D$. For each $d\in R$ that actually occurs across colours, we need a centre support containing such a pair across the two colours of a cut. Take one endpoint's colour versus all others. Every difference across this cut has order in $R$. Delete impossible orders from $R$ and repeat. The actual cross-colour orders survive each iteration. The different witnesses may use different supports, an intentional relaxation.

## 2. Why three symbols suffice for the tests

Use Chinese remainder coordinates. In a prime-square factor write the digits as $x+p u$, with $x$ the leading digit for the purposes of this note. A pair changing $x$ has order $p^2$ there, and a pair changing only $u$ has order $p$. For either search, translate and multiply by a unit so the first marked point is zero and the second has a single 1 at the first differing digit in each changed factor, with all other digits zero. This preserves the required Fourier zeros and all difference orders.

Keep 0 and 1 as distinct symbols in each digit. Merge all remaining values into one symbol $*$, omitted for a binary digit. The two marked points remain singletons. A repeated $*$ may represent either equal or unequal digits, even when the actual prime is 3. The program admits a pair if **any** of the resulting orders is allowed. In the prime-square case the first unequal digit decides the order, including when the first two symbols are both $*$. Thus compression may keep spurious pairs but cannot lose an actual one.

Here are the support tests applied to the compressed arrays.

### Alternating sums and uniformity

At a prime-power frequency of order $p^i$, the corresponding character space consists of the functions of the first $i$ digits having sum zero over the $i$th digit at each earlier prefix. This follows by orthogonality and dimension. Tensor these spaces across the prime factors. A zero at a product order therefore kills the alternating difference on every box formed by two values of each last specified digit, holding earlier prefixes fixed and summing over unused digits. If zeros also hold on multiplying by every divisor of a disjoint coordinate modulus, one may condition on that modulus. This follows by Fourier inversion in the extra coordinates.

In particular a single last digit is uniform under the stated conditions. Two last digits give an additive matrix $a_i+b_j$ at the specified prefixes. If the matrix has a zero row, all its rows are constant along the columns. A nonempty additive matrix cannot have both a missing row and a missing column. If every prefix on one axis lacks a child, a mixed zero implies the pure zero on the other axis by summing this observation. For the squarefree case a missing coordinate value likewise allows its factor to be dropped from a mixed zero, by taking the difference with that empty slice.

To apply an alternating difference to compressed symbols, average uniformly over the actual values inside each chosen symbol. Equivalently choose a representative independently for each value class in the box and average the identity. The two parity sums remain equal and all terms are nonnegative. A positive entry on one parity therefore requires a positive entry on the other. Only this implication is used. Prefix conditions may also be summed over the actual prefixes of a compressed class. No equal mass of differently sized classes is assumed.

### Coprime marginals

If two digits of distinct prime sizes $p,q$ have uniform marginal laws in a nonempty block, the bipartite graph of their occupied pairs is connected. A component would otherwise have mass both $i/p$ and $j/q$ in the normalised block, impossible for a proper nonempty component. Hence both kinds of one-coordinate changes occur. When $p<q$, each value on the $p$ side meets at least two on the $q$ side. These give necessary tests on compressed supports. Connectivity survives merging vertices. For the degree test we exclude confinement to a single specified value 0 or 1.

For $p^2q^2$, the block for digits $i,j\in\{1,2\}$ fixes the prefixes of lengths $i-1,j-1$. Sufficient zeros are $p^i,q^j$, also $p^i q$ if $j=2$, and $p q^j$ if $i=2$. A change of just the first chosen digit with the second unchanged has order dividing $p^{3-i}q^{2-j}$ and divisible by $p^{3-i}$. Interchange the roles for the other change. If neither kind can cross colours, the whole block has one colour. Indeed the edges of its bipartite graph are linked by steps through common endpoints, and any two points above one edge can be compared through a neighbouring edge.

We use the same arithmetic for a deterministic coordinate. A uniform law on $m$ points cannot map to a uniform law on $l$ points unless $l\mid m$. For $pqr$ this excludes a uniform prime coordinate determined by the other two jointly uniform coordinates. For $p^2q^2$, if a section has fixed $y$ in the $q$ factor and $p^2\notin D$, then its $x$ is determined by $v$ in $y+qv$. Thus $x,v$ cannot both be uniform. If $x$ varies, their matrix cannot even be additive. Each occupied column has a single positive entry, with at least two different rows used. All these tests also apply with the coordinates interchanged.

### Two general colour tests and a three-coordinate test

As in [GRID, §3](GRID.md), if a projection modulo $d$ is uniform and its kernel admits no cross-colour difference order, every colour has mass in $d^{-1}\mathbb Z$. Several such moduli of gcd one force a single colour.

If $p,pq\in Z$, then the leading $p$ digit is uniform conditional on the leading $q$ digit. The occupied projection is a rectangle with all $p$ rows and at least two columns. When $p>2$ or $q\in Z$, at least one side has size at least three. Its graph joining cells differing in both digits is connected. Two cells in a common row have a common neighbour when there are three columns, and otherwise a path through two other rows. The column argument is symmetric. If no such diagonal change can cross colours, all centres agree.

In the three-prime check, let the axes be $i,j,k$. If $i,j,ik,jk\in Z$, then conditional on each occupied $k$, the $i,j$ marginals are uniform. Suppose every order in $R$ changes $j$ and none changes only $j$. Centres at fixed $j$ have one colour globally. At each fixed $k$ the connected bipartite graph just proved forces the same colour on all $j$, by comparing points with the same $i$.

## 3. Exhaustion

[The shared branching procedure](symbolic_branch.py) keeps candidate sets $V,W$ for the two sides of the cut. For a section both are the same set and all pairs must be allowed, including equality. Initially restrict by compatibility with the marked points. The support implications in §2 delete impossible sites from the union. Losing a marked point excludes the branch. A centre support must also vary in every leading coordinate.

If a site in $V$ conflicts with any site in $W$, either delete the first site from $V$ or restrict $W$ to its allowed neighbours. For a section perform both operations on the common set in the respective branches. Every genuine witness survives in a child. Each branch strictly shrinks at least one set. A repeated state need only be checked once. The default searches have no cutoff. With an optional cap, reaching it returns **possible**. The program never uses a heuristic declaration of impossibility.

[Three primes](three_primes.py) represents a coordinate subset by a three-bit integer. The outer bit sets record which subsets are present. [Two squares](two_squares.py) uses the divisors of 36 only as labels, by substituting 2 for $p$ and 3 for $q$. For example $12$ means $p^2q$, irrespective of the primes. Divisibility tests on these labels are tests on exponent vectors. For both programs the axes start in increasing prime order, with compressed alphabet sizes $(2,3,3)$ or $(3,3,3)$ in the first program and $(2,2,3,3)$ or $(3,3,3,3)$ in the second. The order of the primes matters for the degree test. The terminal arguments below work in either orientation.

The three-prime search leaves no case. The two-square search reaches only the two cases of [GRID, §4](GRID.md) or the cases below. These statements concern the finite search after the reductions in §1.

## 4. Terminal arguments for two squares

We keep the short order labels of §3. Write $(x,u,y,v)$ for $(x+pu,y+qv)$. A **cell** specifies $(x,y)$. A shared $y$ is one incident to at least two $x$ values. A row or column refers only to the leading digits. Write $W=F\setminus Z$ for the guaranteed section zeros. The following hypotheses are sufficient and correspond to the predicates in `terminal`. Each argument also permits swapping the two axes.

### I. A deterministic first digit

Suppose $2,3,9\in W$ and $4\notin D$. In any section the full $q^2$ coordinate determines $x$. Both are uniform, contradicting $p\nmid q^2$.

### II. Variation along one leading direction

Suppose $2,3,4,6,18\in Z$, $9,12\in W$, and $4,36\notin D$. Some support varies in $x$ by generation. Its $y$ is fixed, since varying both leading coordinates would give a pair differing in both. Moreover $x$ is a function of $v$. The digit $v$ is uniform by order 9, and $u$ is uniform conditional on $x$ by order 12 and fixed $y$.

**IIa.** If $2\notin D$, then $u$ too is a function of $v$. Each nonempty inverse image of an $x$ must have size divisible by $p$ to give the uniform $u$ law. Summing gives $p\mid q$, a contradiction.

**IIb.** Suppose $36\in W$, $2,9,12\in D$ and $6\notin D$. Orders 12 and 36 together give uniform $u$ at every occupied $(x,v)$, using the fixed $y$. Two distinct $v$ with equal $x$ would now give order 6 by choosing unequal $u$. Thus $p>q$.

For the centres the leading cells are uniform by $2,3,6\in Z$. At each $y$ the $(x,v)$ matrix is additive by 18, with equal row sums, so all its rows agree. If at least two $v$ occur, all centres there agree in colour by order 12 and the connected diagonal graph on $(x,v)$, since $p>2$. If only one $v$ occurs, each cell is monochromatic by order 2. Thus all cells are monochromatic. At fixed $x$, the $u,y$ marginals are uniform by orders $4$ and $3,6$. The connected projection links the cells there by order 9. In particular every cross-colour pair changes $x$. Its order cannot be 12. Hence $R$ can be replaced by $\{4,36\}$, and [GRID, Case A](GRID.md) applies.

### III. Propagation from a shared row

Suppose $2,3,4,12\in Z$ and $4,9,12\in D$. The leading marginals are uniform. The occupied $(x,y)$ graph is connected, so every $x$ meets a shared $y$. Every shared $y$ is monochromatic by orders 4 and 12. In each cell all $u$ occur by 4 and 12 in $Z$. Thus every centre at a given $x$ agrees with the colour of a shared $y$ there, comparing at equal $u$ by order 9. Connectivity gives one colour.

### IV. A private row

Suppose $2,3,4,18\in Z$ and $2,3,4,9,12\in D$. At fixed $(x,u)$ the colour is constant by 3 and 9. Thus each colour has mass in $p^{-2}\mathbb Z$. Every shared $y$ is monochromatic by 4 and 12. At a nonshared $y$ the $(x,v)$ matrix has a missing row, so order 18 forces uniformity of $v$ there. The colour is constant at each such $(y,v)$ by order 2. Each colour therefore also has mass in $q^{-2}\mathbb Z$, giving one colour.

### V. Two possible diagonals (also valid for a shorter search)

Suppose $2,3,4,9,12\in Z$ and $2,3,4,18\in D$. The colour at fixed $(y,v)$ is constant by 2 and 4. Each colour has mass in $q^{-2}\mathbb Z$. In each occupied cell the digit $u$ is uniform by 4 and 12 in $Z$. At fixed $x$ view the centres on the rectangle of $u$ and occupied $y$. Each vertex has one colour by 3, and vertices differing in both coordinates agree by 18.

If only one $y$ occurs, each vertex carries a fraction $1/p$ of that $x$. With at least two $y$ the rectangle is connected by diagonal steps except for the two-by-two case. In this exception each diagonal carries exactly half the mass at $x$, since it takes one of two equally weighted $u$ values in each cell. Here $p=2$. Thus in all cases every colour receives an integer multiple of $1/p^2$ from each $x$. Coprimality finishes the proof.

### VI. A uniform conditional law

Suppose $6,9,12,18\in W$, $2,36\notin D$ and $4\in D$. Take a support witnessing 4. It varies in $x$ and has fixed $y$. Orders 6 and 12 make $x$ uniform and $u$ uniform given $x$. Order 9 makes $v$ uniform. Order 18 then makes the $(x,v)$ matrix uniform. At each $x$, the digit $u$ is a function of $v$ since $2\notin D$. Again $p\mid q$ is impossible.

### VII and VIII. An isolated leading cell

In both cases $36\in Z\cap D$. At every occupied cell the mass on $(u,v)$ is additive. Write it as $a_u+b_v$ with nonnegative summands by subtracting the minimum of the first term and adding it to the second. Thus each positive site belongs to a full line in at least one direction.

Join occupied cells differing in both leading digits. Every edge forces one colour at both ends. Some edge exists by generation, since otherwise the cells lie in one row or column. Any cell outside its component must be one of the two opposite corners of its rectangle. If both such corners are outside they are adjacent to each other, and no other cells can occur. Indeed every cell in the first component must also have no diagonal edge to either of the two outside corners.

In VII the orders 4 and 9 belong to $D$. A full $u$ line links a corner to its neighbour at the same $x$ by 9. A full $v$ line links it to its neighbour at the same $y$ by 4. In VIII the orders 12 and 9 belong to $D$. For a full $v$ line choose a different $v$ to get 12. Thus in either case the two diagonals of a four-corner configuration cannot differ in colour.

It remains to exclude a single isolated cell $(x_0,y_0)$ with an exceptional colour. Every other occupied cell lies on one of its two axes, and both arms are nonempty by generation.

**VII.** Suppose $2,4,36\in Z$ and $3,4,9,36\in D$. An exceptional centre with digit $u_0$ cannot share it with any other cell at $x_0$, by 9. Hence the isolated cell carries the entire mass $1/p^2$ of $(x_0,u_0)$. Its $u_0$ row cannot have all $v$, since 3 would give that entire row the exceptional colour and 4 would link it to a centre at another $x$ with the same $y_0$. In the additive matrix this forces $a_{u_0}=0$. Every other row therefore has at least as much mass. The cell has mass at least $1/p$, leaving none for the other cells at $x_0$.

**VIII.** Suppose $2,18,36\in Z$ and $9,12,36\in D$. If the exceptional digit is $v_0$, all centres with $x\ne x_0$ lie at $y_0$ and must have $v=v_0$ by 12. At $y_0$ the $(x,v)$ matrix is additive by 18. Each row for $x\ne x_0$ has mass $1/p$ concentrated at $v_0$. In every row the difference between the $v_0$ entry and any other entry is therefore $1/p$. The isolated cell again has mass at least $1/p$, a contradiction.

## 5. Reproduction

Run the following from this directory with Python 3.10 or later. Only the standard library is needed.

```text
python three_primes.py
python two_squares.py
```

The first program checks 6,823 and 6,513 candidate pairs after its initial filters, with zero unresolved pairs. The second program reports the following terminal branch counts. Counts record sufficient tests reached, not distinct tilings.

| Smallest prime | Grid A | Grid B | I | IIa | IIb | III | IV | V | VI | VII | VIII | Unresolved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 34 | 4 | 3 | 1 | 0 | 4 | 0 | 0 | 1 | 2 | 3 | 0 |
| Odd | 59 | 4 | 18 | 2 | 1 | 4 | 1 | 0 | 1 | 2 | 4 | 0 |

The default searches ran without a cap. Reversing the order of the branching sites gave the same counts. As a consistency check, calling `mk((3,3,3,3), cap=251)` in the second module retains a possible witness earlier. It reaches Grid A 58 times and case V once. More pruning can shrink $R$ enough to invoke Grid A earlier. The proof uses only the default run, the support implications above and the written terminal arguments.

For the original conjecture see [Greenfeld and Tao, Question 10.2](https://arxiv.org/pdf/2211.15847) and [de Dios Pont, Grebík, Greenfeld and Madrid](https://arxiv.org/abs/2610.15785). No priority claim is made here.
