"""Finite consistency checks for the draft. No search here certifies the theorem."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import csv


def crossings():
    # Assign colors to the 2m sectors cut by m lines. A jump in cyclic
    # order must be reversed at the antipodal ray, with the same labels.
    totals = {}
    for m in range(2, 9):
        ok = 0
        for half in product(range(4), repeat=m + 1):
            if any(a == b for a, b in zip(half, half[1:])):
                continue
            colors = list(half)
            for j in range(m):
                if colors[-1] != colors[j+1]:
                    break
                colors.append(colors[j])
            if len(colors) != 2*m+1 or colors[0] != colors[-1]:
                continue
            assert len(set(colors)) == 2
            ok += 1
        assert ok == (12 if m % 2 else 0)
        totals[m] = ok
    print("Oriented sectors, admissible labelings", totals)


def convolution(x, y):
    return [sum(a*y[(j-i) % len(y)] for i, a in enumerate(x))
            for j in range(len(y))]


def period_ratios():
    # Periodic projection profiles. Test every nonzero binary kernel and
    # every integer column profile with entries 0, 1, 2 on small circles.
    cases = unequal = 0
    for m in range(2, 6):
        for f in product(range(2), repeat=m):
            if sum(f) == 0:
                continue
            possible = []
            for n in product(range(3), repeat=m):
                h = convolution(f, n)
                v = set(h) - {0}
                if len(v) == 1:
                    possible.append((n, tuple(int(t > 0) for t in h), v.pop()))
            for (a,u,t), (b,v,s) in product(possible,repeat=2):
                if any(x*y for x,y in zip(u,v)):
                    continue
                left = convolution(u,b)
                right = convolution(v,a)
                assert any(left) and any(right)
                for l,r in zip(left,right):
                    assert t*l == s*r
                    if l:
                        assert Fraction(t,s) == Fraction(r,l)
                cases += 1
                unequal += t != s
    assert unequal > 0
    print("Disjoint weighted masks", cases, "with different heights", unequal)


def vertical_components():
    # Simulate the two irrational rotation orbits in the proof by long
    # finite cyclic strings, keeping a zero tail for the c_0 condition.
    cases = 0
    for m in range(3, 10):
        for a in product(range(2), repeat=m-2):
            row = (0,) + a + (0,)
            for step in range(1,m):
                if gcd(step,m) != 1:
                    continue
                b = [row[i]-row[(i-step) % m] for i in range(m)]
                if not any(b):
                    assert not any(row)
                cases += 1
    print("Rotation cycles with a zero anchor", cases)


def wronskian():
    # For z=(x,x^2), the three shifts 0,(a,0),(0,b) have reduced
    # determinant equal up to sign to a*b*(4*b*x^2-2*a*x-2).
    import sympy as sp
    x,a,b=sp.symbols('x a b')
    q=[0,-a*x,-b*x*x]
    W=sp.Matrix(3,3,lambda i,j: sp.diff(sp.exp(q[j]),x,i)/sp.exp(q[j]))
    d=sp.factor(W.det())
    assert sp.expand(d + a*b*(4*b*x*x-2*a*x-2))==0
    print("Reduced Wronskian on the parabola",d)


def search_records():
    base = Path(__file__).resolve().parent/'literature'
    for f,n in [('branches.tsv',2523),('paths-only.tsv',122)]:
        rows=list(csv.DictReader((base/f).read_text(encoding='utf8').splitlines(),delimiter='\t'))
        assert len(rows)==len({(r['repository'],r['branch']) for r in rows})==n
        assert all(len(r['tip'])==40 and int(r['tip'],16)>0 for r in rows)
        counts=Counter(r['repository'] for r in rows if r['is_default']=='true')
        assert set(counts)==set(r['repository'] for r in rows)
        assert set(counts.values())=={1}
        print(f, len(rows), "branch tips,", len(counts), "repositories")


if __name__=='__main__':
    crossings()
    period_ratios()
    vertical_components()
    wronskian()
    search_records()
