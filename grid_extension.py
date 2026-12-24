"""Exact search for the finite lemma in GRID.md. Python 3.10+, no packages.

A search cut short is kept as a possible witness. A negative linear test
requires an explicit separating combination checked against the input.
"""

from functools import lru_cache
from math import gcd, lcm
from collections import Counter

if not __debug__:
    raise SystemExit("Please run without -O")


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m -= b


def primitive(a):
    g = gcd(*a)
    return [v // g for v in a] if g > 1 else a


def witness(eq, allowed, h):
    # Seek weights on allowed with both marked entries >= 1.
    K = list(bits(allowed))
    k = len(K)
    if not eq:
        return 1 | (1 << h)
    rows = []
    for a in eq:
        b = -a[0] - a[h]
        r = [a[i] for i in K] + [b]
        if b < 0:
            r = [-u for u in r]
        if any(r):
            rows.append(r)
    # Separate artificial variables. Basic x_i=(row[-1]-sum(row[j]*x_j))/denom_i.
    original = [tuple(row) for row in rows]
    n = len(rows)
    if not n:
        return 1 | (1 << h)
    base = list(range(k, k + n))
    col = list(range(k))
    rows.append([sum(a) for a in zip(*rows)])
    ds = [1] * (n + 1)
    while rows[n][-1]:
        g = rows[n]
        c = min((j for j in range(k) if g[j] > 0), key=col.__getitem__, default=None)
        if c is None:
            # Recover an integer separating functional. With the rows written
            # as [A | b], we check y A <= 0 and y b > 0 from scratch.
            y = [ds[n]] * n
            for j, name in enumerate(col):
                if name >= k:
                    y[name - k] += g[j]
            values = [sum(a * b for a, b in zip(y, column)) for column in zip(*original)]
            assert max(values[:-1]) <= 0 < values[-1]
            return 0
        r = None
        for i in range(n):
            a = rows[i]
            if a[c] <= 0:
                continue
            if r is None:
                r = i
                continue
            d = a[-1] * rows[r][c] - rows[r][-1] * a[c]
            if d < 0 or (d == 0 and base[i] < base[r]):
                r = i
        assert r is not None
        p = rows[r]
        p[c], ds[r] = ds[r], p[c]
        den = ds[r]
        base[r], col[c] = col[c], base[r]
        for i in range(n + 1):
            if i == r:
                continue
            a = rows[i]
            q = a[c]
            if q == 0:
                continue
            a[c] = 0
            t = [u * den - v * q for u, v in zip(a, p)]
            D = ds[i] * den
            fac = gcd(D, *t)
            rows[i] = [u // fac for u in t] if fac > 1 else t
            ds[i] = D // fac
    ret = 1 | (1 << h)
    for i in range(n):
        if base[i] < k and rows[i][-1]:
            ret |= 1 << K[base[i]]
    return ret


def solve(N, cap):
    ds = [i for i in range(2, N + 1) if N % i == 0]
    F = (1 << len(ds)) - 1
    B = (1 << N) - 1

    def digits(D):
        return [ds[i] for i in bits(D)]

    gen = [lcm(*digits(D)) == N for D in range(F + 1)]
    # Ramanujan sums
    rows = []
    for d in ds:
        phi = sum(gcd(j, d) == 1 for j in range(d))

        def mu(x):
            y = 1
            for j in range(2, x + 1):
                if x % j == 0:
                    x //= j
                    if x % j == 0:
                        return 0
                    y = -y
            return y

        rs = [
            sum(k * mu(d // k) for k in range(1, d + 1) if d % k == 0 and i % k == 0)
            for i in range(d)
        ]
        rows.append([primitive([rs[(x + t) % d] for x in range(N)]) for t in range(phi)])
    O = [N // gcd(k, N) for k in range(N)]

    @lru_cache(None)
    def nb(D):
        V = set(digits(D))
        return [sum(1 << j for j in range(N) if O[j - i] in V) for i in range(N)]

    @lru_cache(None)
    def eqs(Z):
        return [r for i in bits(Z) for r in rows[i]]

    @lru_cache(200000)
    def lp(Z, A, h):
        return witness(eqs(Z), A, h)

    stats = Counter()

    def pair(Z, D, e, sig):
        # A tile pair needs a clique. A cross-colour centre pair must
        # stay in two different connected components of the forced graph.
        h = N // e
        adj = nb(D)
        meet = adj[0] & adj[h]
        must = 1 | 1 << h
        work = [(meet if sig else B ^ meet) | must]
        seen = set()
        while work:
            if len(seen) >= cap:
                stats["inconclusive"] += 1
                return True
            U = work.pop()
            if U in seen:
                continue
            seen.add(U)
            W = lp(Z, U, h)
            if not W:
                continue
            conflict = 0
            if sig:
                for x in bits(W):
                    a = W & ~(adj[x] | 1 << x)
                    if a:
                        conflict = (1 << x) | (a & -a)
                        break
            else:
                pred = {0: None}
                q = [0]
                for x in q:
                    for y in bits(W & adj[x]):
                        if y not in pred:
                            pred[y] = x
                            q.append(y)
                    if h in pred:
                        break
                if h in pred:
                    x = h
                    while x:
                        conflict |= 1 << x
                        x = pred[x]
            if not conflict:
                return True
            for v in bits(conflict & ~must):
                work.append(U ^ (1 << v))
        return 0

    primes = [p for p in ds if all(p % j for j in range(2, p))]

    def periodic(Z):
        # All Fourier characters nontrivial on an order-p subgroup vanish.
        return any(
            all(Z >> i & 1 for i, d in enumerate(ds) if (N // p) % d) for p in primes
        )

    def glued(Z, R):
        zs = set(digits(Z))
        rs = digits(R)
        tests = [
            d
            for d in ds
            if all(e in zs for e in ds if d % e == 0) and all((N // d) % e != 0 for e in rs)
        ]
        if gcd(N, *tests) == 1:
            return True
        for p in primes:
            for q in primes:
                if p == q or p not in zs or p * q not in zs:
                    continue
                if p == 2 and q not in zs:
                    continue
                if all((N // p) % d == 0 or (N // q) % d == 0 for d in rs):
                    return True
        return False

    def close_case(Z, D, R):
        a, b, c = map(lambda t: set(digits(t)), (Z, D, R))
        if N == 36 and {2, 3, 6} <= a and c <= {4, 9, 36}:
            return "A"
        if N == 36 and {4, 9, 36} <= a and b == {4, 9, 36}:
            return "B"
        raise AssertionError((N, a, b, c))

    allD = [D for D in range(1, F) if gen[D] and gen[F ^ D]]
    # Both endpoints have a periodic factor.
    for Z in range(1, F):
        stats["partitions"] += 1
        if periodic(Z) or periodic(F ^ Z):
            continue

        @lru_cache(None)
        def process(D, side):
            # Remove only orders proven impossible. All deletions are
            # monotone in the current set of permitted orders.
            if not gen[D]:
                return 0
            new = D
            for b in bits(D):
                if not pair(F ^ Z if side else Z, D if side else F ^ D, ds[b], side):
                    new ^= 1 << b
                    if not gen[new]:
                        return 0
            return process(new, side) if new != D else D

        top = process(F, True)
        if not top:
            continue
        for D in allD:
            if D & top != D:
                continue
            if glued(Z, F ^ D):
                continue
            if process(D, True) != D:
                continue
            R = process(F ^ D, False)
            if R and not glued(Z, R):
                stats[close_case(Z, D, R)] += 1
    print(
        "order",
        N,
        "linear tests",
        lp.cache_info().misses,
        "retained at cap",
        stats["inconclusive"],
        "case A",
        stats["A"],
        "case B",
        stats["B"],
        "passed",
        flush=True,
    )
    lp.cache_clear()
    return stats


if __name__ == "__main__":
    bounds = {30: 40, 36: 105, 42: 420}
    divisors = {d for m in bounds for d in range(2, m + 1) if m % d == 0}
    for n in sorted(divisors):
        solve(n, bounds.get(n, 500))
