"""Small-order adversarial checks of Proposition 19, using exact integers.

For each partition of the nontrivial character orders, force zeros of
one probability on one side and zeros of every other probability on the
other. This covers all possibilities when the first probability is rational.
The zero constraints have integer matrices in the coefficient basis modulo
cyclotomic polynomials. Only supports, not particular values, are tested.
"""
from functools import lru_cache
from math import gcd, lcm
import sys
import sympy as sp


def members(mask):
    while mask:
        yield (mask & -mask).bit_length()-1
        mask &= mask-1


@lru_cache(None)
def equations(m, d):
    x = sp.Symbol('x')
    phi = sp.Poly(sp.cyclotomic_poly(d, x), x, domain=sp.ZZ)
    r = sp.Poly(1, x, domain=sp.ZZ)
    cols = []
    for _ in range(m):
        cols.append(tuple(int(r.nth(j)) for j in range(phi.degree())))
        r = (r*x).rem(phi)
    return tuple(zip(*cols))


def intersect(rays, row):
    # Slicing a pointed nonnegative cone by one homogeneous equality
    # keeps the zero rays and the cancellations of positive/negative pairs.
    out, plus, minus = {}, [], []
    for s,v in rays.items():
        h = sum(x*y for x,y in zip(v,row))
        if h == 0:
            out[s] = v
        else:
            (plus if h>0 else minus).append((s,v,abs(h)))
    for a,v,g in plus:
        for b,w,h in minus:
            if a|b not in out:
                u = tuple(h*x+g*y for x,y in zip(v,w))
                k = gcd(*u)
                out[a|b] = tuple(x//k for x in u)
    # The extreme rays of {Av=0, v>=0} are exactly its minimal supports.
    # Two positive solutions on the same minimal support are proportional.
    minimal = {}
    for s in sorted(out, key=int.bit_count):
        if not any(s&t==t for t in minimal):
            minimal[s] = out[s]
    return minimal


def supports(m, zero):
    rays = {1<<i: tuple(int(i==j) for j in range(m)) for i in range(m)}
    for d in sorted(zero,reverse=True):
        for row in equations(m,d):
            rays = intersect(rays,row)
    possible = {0}
    for mask in rays:
        possible.update({s|mask for s in possible})
    # Translation to include zero leaves all orders and connectivity intact.
    return [s for s in possible if s&1]


def check(m, q):
    x = m//q
    divisors = {d for d in range(2,m+1) if m%d==0}
    def generates(d):
        return lcm(*d)==m
    def order(a,b):
        return m//gcd(m,a-b)
    @lru_cache(None)
    def differences(s):
        v=list(members(s))
        return frozenset(order(a,b) for a in v for b in v if a<b)
    def test(c,d):
        remaining = set(members(c))
        colors = {}
        while remaining:
            root=remaining.pop()
            queue=[root]
            while queue:
                a=queue.pop()
                colors[a]=root
                side={b for b in remaining if order(a,b) in d}
                queue.extend(side)
                remaining-=side
        if len(set(colors.values()))==1:
            return 0
        # In the copying branch every Y-fiber of centers has one color,
        # all Y occur, and no support difference changing Y matches the
        # X order of any center pair (even within a fiber).
        msg = (m,q,c,d,colors)
        assert {a%q for a in colors}==set(range(q)),msg
        assert len({(a%q,col) for a,col in colors.items()})==q,msg
        assert {v//q for v in d if v%q==0}.isdisjoint(
            {x//gcd(x,a-b) for a in colors for b in colors}),msg
        return 1
    # Empty and full zero sets force either a uniform second probability
    # (all orders appear) or uniform first probability (all centers occur).
    # Under generation, both extreme cases are connected and omitted.
    orders=sorted(divisors)
    found=set()
    copies=0
    for mask in range(1,2**len(orders)-1):
        zeros={orders[j] for j in members(mask)}
        patterns = {differences(s) for s in supports(m,divisors-zeros)}
        # Take all unions of internal order sets, allowing many supports.
        unions = {frozenset()}
        for e in patterns:
            unions.update({d|e for d in unions})
        unions = {d for d in unions if generates(d)}
        if not unions:
            continue
        for c in supports(m,zeros):
            if not generates(differences(c)):
                continue
            for d in unions:
                if (c,d) in found:
                    continue
                found.add((c,d))
                copies+=test(c,d)
    print("order",m,"q",q,"support/order-set pairs",len(found),
          "disconnected",copies,flush=True)


if __name__=='__main__':
    for m in (list(map(int,sys.argv[1:])) or [6,10,12,14,18]):
        factors=sp.factorint(m)
        assert len(factors)==2 and 1 in factors.values()
        for q,e in factors.items():
            if e==1:
                check(m,int(q))
