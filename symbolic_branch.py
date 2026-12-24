"""Shared two-witness branching for the symbolic grid checks."""


def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m -= b


def compatible(ne, i, side, Z, span, prune, limit=None):
    # Index 0 and index i stand for individual (uncompressed) points.
    # For a section, both masks are the same. For centres, keep the
    # colour of 0 on the left and the union of the other colours on the right.
    if side:
        V = W = ne[0] & ne[i]
    else:
        V = ne[i]
        W = ne[0]
    marked = 1 | (1 << i)
    seen = set()

    def search(V, W):
        key = V, W
        if key in seen:
            return False
        if limit is not None and len(seen) >= limit:
            return True
        seen.add(key)
        U = prune(Z, V | W)
        if U & marked != marked or (not side and any(not U & v for v in span)):
            return False
        V &= U
        W &= U
        for b in bits(V):
            if W & ~ne[b]:
                if side:
                    return search(V & ne[b], W & ne[b]) or search(
                        V ^ (1 << b), W ^ (1 << b)
                    )
                return search(V, W & ne[b]) or search(V ^ (1 << b), W)
        return True

    return search(V, W)
