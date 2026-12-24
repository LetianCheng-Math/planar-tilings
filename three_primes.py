"""Check all p q r with distinct primes via three compressed alphabets."""

from functools import lru_cache as cache
from functools import reduce
from itertools import permutations, product

from symbolic_branch import bits, compatible

# Inner masks 1..7 encode coordinates. Bit d of an outer mask means
# that the coordinate subset d is present as a frequency or a difference.
F = 254


def gen(m):
    return all(any(d & i for d in bits(m)) for i in (1, 2, 4))


def mk(P):
    L = list(product(*[range(p) for p in P]))

    def diff(x, y):
        return sum(1 << j for j in range(3) if x[j] != y[j])

    mask = [[diff(x, y) for y in L] for x in L]
    full = (1 << len(L)) - 1

    end = [mask[0].index(i) for i in range(8)]

    # Parity of corners, also after conditioning on w.
    @cache(None)
    def rules(Z):
        rs = set()
        for d in bits(Z):
            for w in range(8):
                if d & w or any(not (Z >> (d | v) & 1) for v in range(8) if v | w == w):
                    continue
                cells = [
                    sum(1 << j for j, x in enumerate(L) if mask[i][j] & (w | d) == 0)
                    for i in range(len(L))
                ]
                for i in range(len(L)):
                    for j in range(len(L)):
                        if mask[i][j] != d:
                            continue
                        left = 0
                        right = 0
                        for k, x in enumerate(L):
                            if mask[i][k] | d != d or mask[i][k] & mask[j][k]:
                                continue
                            if mask[i][k].bit_count() % 2:
                                right |= cells[k]
                            else:
                                left |= cells[k]
                        rs.add((left, right))
        return rs

    @cache(None)
    def same(u, d):
        return sum(1 << j for j in range(len(L)) if mask[u][j] & d == 0)

    # Coprime uniform marginals imply connected projections.
    @cache(None)
    def extras(Z):
        ex = set()
        for i, j in permutations([0, 1, 2], 2):
            if i >= j:
                continue
            for w in (0, 7 ^ (1 << i) ^ (1 << j)):
                if not all(
                    (Z >> d) & 1 for d in {1 << i, 1 << j, w | 1 << i, w | 1 << j}
                ):
                    continue
                for t, x in enumerate(L):
                    if x[i] > 1 or any(x[k] > 1 for k in bits(w)):
                        continue
                    if x[j] <= 1:
                        ex.add(
                            (
                                same(t, w | 1 << i),
                                same(t, w | 1 << i) & ~same(t, 1 << j),
                            )
                        )
                for x in range(1, 1 << P[i]):
                    if x == (1 << P[i]) - 1:
                        continue
                    for y in range(1, 1 << P[j]):
                        if y == (1 << P[j]) - 1:
                            continue
                        s = sum(
                            1 << t
                            for t, v in enumerate(L)
                            if ((x >> v[i]) ^ (y >> v[j])) & 1
                        )
                        for t in range(len(L)):
                            ex.add((same(t, w), s & same(t, w)))
        return list(ex)

    @cache(None)
    def clauses(Z):
        return list(rules(Z)) + extras(Z)

    @cache(None)
    def prune(Z, U):
        while True:
            was = U
            for a, b in clauses(Z):
                if U & a and not U & b:
                    U &= ~a
            if U == was:
                V = Z
                for i in (1, 2, 4):
                    if any(not U & same(t, i) for t in range(len(L))):
                        V |= sum(1 << (d ^ i) for d in bits(Z) if d & i and d != i)
                if V != Z:
                    return prune(V, U)
                break
        return U

    # A repeated star can either coincide or split into two values.
    star = [sum(1 << i for i, v in enumerate(x) if v == P[i] - 1 and v > 1) for x in L]

    @cache(None)
    def allow(T):
        return [
            sum(
                1 << j
                for j, y in enumerate(L)
                if any(
                    (T >> (mask[i][j] | k)) & 1
                    for k in range(8)
                    if not k & ~(star[i] & star[j])
                )
            )
            for i, x in enumerate(L)
        ]

    span = [same(0, 1 << i) ^ full for i in range(3)]

    @cache(None)
    def possible(Z, T, d, side):
        i = end[d]
        ne = allow((1 | T) if side else F ^ T)
        if side:
            V = ne[0] & ne[i]
            # Localised coprime test
            z = Z
            for a in (1, 2, 4):
                if not V & ~same(0, a):
                    z |= sum(1 << (h ^ a) for h in bits(z) if h & a and h != a)
            for a, b in permutations([1, 2, 4], 2):
                if not (z >> a & 1 and z >> b & 1):
                    continue
                if not any(
                    h & a
                    and not h & b
                    and T >> h & 1
                    and not any(h & k and V & ~same(0, k) == 0 for k in [1, 2, 4])
                    for h in range(1, 8)
                ):
                    return False
        return compatible(ne, i, side, Z, span, prune)

    def glued(Z, R):
        for i, j, k in permutations([1, 2, 4]):
            if all(Z >> u & 1 for u in (i, j, i | k, j | k)) and all(
                t & j and t != j for t in bits(R)
            ):
                return True
        tests = [
            d
            for d in range(1, 8)
            if all(
                (t & d or not R >> t & 1) and (t | d != d or Z >> t & 1)
                for t in range(1, 8)
            )
        ]
        if tests and reduce(lambda a, b: a & b, tests) == 0:
            return True
        for i, j in permutations([1, 2, 4], 2):
            if not Z >> i & 1 or not Z >> (i | j) & 1:
                continue
            if i == 1 and P[0] == 2 and not Z >> j & 1:
                continue
            if all(t & i == 0 or t & j == 0 for t in bits(R)):
                return True
        return False

    results = []
    checked = 0
    for Z in range(2, 254, 2):
        if not (gen(Z) and gen(F ^ Z)):
            continue
        for D in range(2, 254, 2):
            R = F ^ D
            if not (gen(D) and gen(R)) or glued(Z, R):
                continue
            checked += 1
            if any(
                not D >> i & 1
                and all((F ^ Z) >> t & 1 for t in range(1, 8) if t & i == 0 or t == i)
                for i in (1, 2, 4)
            ):
                continue
            if not all(possible(F ^ Z, D, d, True) for d in bits(D)):
                continue
            while gen(R):
                V = sum(1 << d for d in bits(R) if possible(Z, F ^ R, d, False))
                if V == R:
                    break
                R = V
            if gen(R) and not glued(Z, R):
                results.append((Z, D, R))
    if results:
        raise AssertionError(results)
    print("pqr", P, "initial candidate pairs", checked, "unresolved", len(results))


if __name__ == "__main__":
    for P in ((2, 3, 3), (3, 3, 3)):
        mk(P)
