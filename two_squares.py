"""Symbolic p^2 q^2 check. In every order label, 2 denotes p and 3 denotes q."""

from functools import lru_cache
from itertools import product
from math import gcd, lcm

from symbolic_branch import bits, compatible

D = [d for d in range(2, 37) if 36 % d == 0]


def seq(T):
    return [D[i] for i in bits(T)]


FSET = set(D)


def terminal(z, s, r):
    if {2, 3, 6} <= z and r <= {4, 9, 36}:
        return "Grid A"
    if {4, 9, 36} <= z and s == {4, 9, 36}:
        return "Grid B"
    for _ in range(2):
        if {3, 9} <= FSET - z and 2 not in z and 4 not in s:
            return "I"
        if {2, 3, 4, 6, 18} <= z and {9, 12}.isdisjoint(z) and {4, 36}.isdisjoint(s):
            if 2 not in s:
                return "IIa"
            if 36 not in z and {2, 9, 12} <= s and 6 not in s:
                return "IIb"
        if {2, 3, 4, 12} <= z and {4, 9, 12} <= s:
            return "III"
        if {2, 3, 4, 18} <= z and {2, 3, 4, 9, 12} <= s:
            return "IV"
        if {2, 3, 4, 9, 12} <= z and {2, 3, 4, 18} <= s:
            return "V"
        if {6, 9, 12, 18}.isdisjoint(z) and {2, 36}.isdisjoint(s) and 4 in s:
            return "VI"
        if {2, 4, 36} <= z and {3, 4, 9, 36} <= s:
            return "VII"
        if {2, 18, 36} <= z and {9, 12, 36} <= s:
            return "VIII"
        trans = {2: 3, 3: 2, 4: 9, 9: 4, 6: 6, 12: 18, 18: 12, 36: 36}
        z, s, r = ({trans[t] for t in u} for u in (z, s, r))
    raise AssertionError((z, s, r))


def mk(P, cap=None):
    F = 255
    L = list(product(*[range(p) for p in P]))
    full = (1 << len(L)) - 1

    def box(T):
        return sum(1 << D.index(k) for k in set(T) if k > 1)

    @lru_cache(None)
    def sizes(d):
        return [
            (2 if not d % 4 else 1 if not d % 2 else 0),
            (2 if not d % 9 else 1 if not d % 3 else 0),
        ]

    end = {
        d: L.index(
            tuple(
                int(k == 1) if i == 1 else int(k == 2)
                for k in sizes(d)
                for i in range(2)
            )
        )
        for d in D
    }

    # The first unequal digit determines the difference order. Equal stars can split.
    def ax(x, y, o, p):
        t = set()
        for i in [0, 1]:
            if x[o + i] != y[o + i] or x[o + i] == 2:
                t.add(p ** (2 - i))
            if x[o + i] != y[o + i]:
                return t
        return t | {1}

    di = [
        [
            box(p * q for p in ax(x, y, 0, 2) for q in ax(x, y, 2, 3)) | (x == y) * 256
            for y in L
        ]
        for x in L
    ]

    @lru_cache(None)
    def nearness(T):
        return [sum(1 << i for i, v in enumerate(r) if v & T) for r in di]

    @lru_cache(None)
    def cm(pos, vals):
        return sum(1 << t for t, x in enumerate(L) if tuple(x[i] for i in pos) == vals)

    def group(pos):
        return [cm(tuple(pos), tuple(v)) for v in product(*(range(P[i]) for i in pos))]

    # Additive rectangles, uniform child laws, then coprime projections.
    @lru_cache(None)
    def rules(Z):
        z = set(seq(Z))
        rs = set()
        for i, j in product(range(3), range(3)):
            if 2**i * 3**j not in z:
                continue
            if i and j:
                t = i - 1
                u = j + 1
                for b in group(list(range(i - 1)) + list(range(2, j + 1))):
                    for x, y in product(range(P[t]), range(P[u])):
                        for X, Y in product(range(P[t]), range(P[u])):
                            if x == X or y == Y:
                                continue

                            def h(a, c, base=b, pos=(t, u)):
                                return base & cm(pos, (a, c))

                            rs.add((h(x, y) | h(X, Y), h(x, Y) | h(X, y)))
            else:
                if i:
                    t = i - 1
                    prem = list(range(i - 1))
                    extra = [2, 3]
                    ds = [2**i * 3, 2**i * 9]
                else:
                    t = j + 1
                    prem = list(range(2, j + 1))
                    extra = [0, 1]
                    ds = [3**j * 2, 3**j * 4]
                for k in range(2):
                    if ds[k] not in z:
                        break
                    prem.append(extra[k])
                for b in group(prem):
                    for g in group([t]):
                        rs.add((b, b & g))
        for i, j in product((0, 1), (2, 3)):
            a = 2 ** (1 + i)
            b = 3 ** (j - 1)
            if not {a, b} <= z:
                continue
            if i == 1 and 2 * b not in z or j == 3 and 3 * a not in z:
                continue
            for m in group(list(range(i)) + list(range(2, j))):
                for x in group([i])[:2]:
                    for y in group([j])[:2]:
                        rs.add((m & x, m & x & ~y))
                for x in range(1, (1 << P[i]) - 1):
                    for y in range(1, (1 << P[j]) - 1):
                        s = sum(
                            1 << t
                            for t, v in enumerate(L)
                            if ((x >> v[i]) ^ (y >> v[j])) & 1
                        )
                        rs.add((m, m & s))
        return list(rs)

    @lru_cache(None)
    def ddrop(Z):
        v = []
        for i, j in product((0, 1), (2, 3)):
            a = 2 ** (1 + i)
            b = 3 ** (j - 1)
            if a * b not in seq(Z):
                continue
            for m in group(list(range(i)) + list(range(2, j))):
                for x, y in [(i, j), (j, i)]:
                    for t in group([x]):
                        for h in group([y]):
                            v.append((m & t, m, m & h))
        return v

    @lru_cache(350000)
    def prune(Z, U):
        while True:
            old = U
            for a, b in rules(Z):
                if U & a and not U & b:
                    U &= ~a
            for a, b, c in ddrop(Z):
                if U & b and not U & a and not U & c:
                    U &= ~b
            if old == U:
                break
        return U

    span = [full ^ cm((i,), (0,)) for i in (0, 2)]

    @lru_cache(None)
    def possible(Z, T, d, side):
        ne = nearness(T | 256 if side else T)
        if side:
            V = ne[0] & ne[end[d]]
        if not side:
            # Connected child graph inside the two fixed prefixes.
            z = set(seq(Z))
            rs = seq(T)
            for i, j in product((1, 2), (1, 2)):
                a, b = 2**i, 3**j
                if (
                    not {a, b} <= z
                    or i == 2
                    and 2 * b not in z
                    or j == 2
                    and a * 3 not in z
                ):
                    continue
                u, v = 2 ** (3 - i), 3 ** (3 - j)
                if u * v % d == 0 and all(
                    u * v % h or (h % u == 0) == (h % v == 0) for h in rs
                ):
                    return False
        if side:
            z = set(seq(Z))
            # axis marginal with a missing digit opposite
            for u, k, j in [(2, 0, 3), (3, 2, 2)]:
                if any(not V & g for g in group([k])):
                    z.update(
                        [r // u for r in tuple(z) if r % u == 0 and r % (u * u) != 0]
                    )
                if all(any(not V & g & h for h in group([k + 1])) for g in group([k])):
                    z.update([r // (u * u) for r in tuple(z) if r % (u * u) == 0])
                if V & ~cm((k,), (0,)) == 0:
                    if j in z and u * u in z and j * j not in seq(T):
                        return False
                    if (
                        j * j not in seq(T)
                        and u * u * j * j not in seq(T)
                        and j * j * u in seq(T)
                        and j * u * u in z
                        and d % (j * j) == 0
                    ):
                        return False
                for i in [u, u * u]:
                    for l in [j, j * j]:
                        if i not in z or l not in z:
                            continue
                        if i != u and l * u not in z or l != j and i * j not in z:
                            continue
                        # Different first chosen child, same second child, same prefixes.
                        left = u**3 // i
                        right = j**3 // l
                        if not any(
                            (left * right // j) % h == 0 and h % left == 0
                            for h in seq(T)
                        ):
                            return False
        return compatible(ne, end[d], side, Z, span, prune, cap)

    def glued(Z, R):
        z = set(seq(Z))
        r = seq(R)
        ts = [
            d
            for d in D
            if all(k in z for k in D if d % k == 0) and all(36 // d % k for k in r)
        ]
        if gcd(36, *ts) == 1:
            return True
        return bool(6 in z and 36 not in r and (3 in z or 2 in z and P[0] > 2))

    def gen(m):
        return lcm(*seq(m)) == 36

    results = []
    for Z in range(1, F):
        if not (gen(Z) and gen(F ^ Z)):
            continue
        for S in range(1, F):
            R = F ^ S
            if not (gen(S) and gen(R)) or glued(Z, R):
                continue
            if not all(possible(F ^ Z, S, d, True) for d in seq(S)):
                continue
            while gen(R):
                V = box(d for d in seq(R) if possible(Z, R, d, False))
                if V == R:
                    break
                R = V
            if gen(R) and not glued(Z, R):
                z, s, r = (set(seq(h)) for h in (Z, S, R))
                results.append(terminal(z, s, r))
    return results


if __name__ == "__main__":
    from collections import Counter

    for a in (2, 3):
        P = (a, a, 3, 3)
        print("p^2 q^2", P, sorted(Counter(mk(P)).items()), "unresolved 0", flush=True)
