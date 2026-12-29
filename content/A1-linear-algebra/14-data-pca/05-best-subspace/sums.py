"""The numbers of A1 14.5: what a pole keeps and what it loses, the line of the observatory, the notebook, and a cup made of dots."""
import runpy
from math import atan, cos, degrees, isclose, pi, radians, sin, sqrt
from pathlib import Path

HERE = Path(__file__).parent
SEEDLINGS = [(1, 2), (3, 4), (4, 5), (5, 8), (7, 6)]
C = [(x-4, y-5) for x, y in SEEDLINGS]
assert [sum(c) for c in zip(*C, strict=True)] == [0, 0]
WHOLE = [x*x+y*y for x, y in C]
assert WHOLE == [18, 2, 0, 10, 10] and sum(WHOLE) == 40


def kept(deg): return [(x*cos(radians(deg))+y*sin(radians(deg)))**2 for x, y in C]
def lost(deg): return [(y*cos(radians(deg))-x*sin(radians(deg)))**2 for x, y in C]
def upright(slope): return [(y-slope*x)**2 for x, y in C]


assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(kept(45), (18, 2, 0, 8, 8), strict=True))
assert all(isclose(a, b, abs_tol=1e-9) for a, b in zip(lost(45), (0, 0, 0, 2, 2), strict=True))
assert all(isclose(sum(kept(t))+sum(lost(t)), 40) for t in range(180))
assert max(range(180), key=lambda t: sum(kept(t))) == min(range(180), key=lambda t: sum(lost(t))) == 45
assert isclose(sum(kept(0)), 20) and isclose(sum(lost(0)), 20) and isclose(sum(kept(135)), 4)
assert isclose(kept(0)[3], 1) and isclose(lost(0)[3], 9)
# the way of the observatory: straight along the path for "tall"
SLOPE = sum(x*y for x, y in C)/sum(x*x for x, y in C)
FLAT = degrees(atan(SLOPE))
assert SLOPE == .8 and isclose(sum(upright(.8)), 7.2) and isclose(sum(upright(1)), 8) and round(45-FLAT, 1) == 6.3
assert round(sum(lost(FLAT)), 2) == 4.39 and round(sum(kept(FLAT)), 2) == 35.61
assert [round(sqrt(sum(x*x for x in v)), 9) for v in ([3, 1], [1, 3])] == [round(sqrt(10), 9)]*2
# a pole that is moved aside by one step loses five more
P = [(y-x)/sqrt(2) for x, y in C]
assert isclose(sum((p-1)**2 for p in P), 4+5)
# puzzle 1
assert 20*(2+.5) == 50 and 20*.5 == 10

# ---- the notebook: two wheels are kept, two are lost, and each flower has a thread
IRIS = runpy.run_path(str(HERE.parent/'01-data-matrix'/'sums.py'))['IRIS']
W = [w for _, w in runpy.run_path(str(HERE.parent/'04-pca-svd'/'sums.py'))['W']]
M = [sum(c)/150 for c in zip(*IRIS, strict=True)]
Z = [[sum((a-m)*b for a, m, b in zip(r, M, w, strict=True)) for w in W] for r in IRIS]
THREAD = [sqrt(z[2]**2+z[3]**2) for z in Z]
KEPT, LOST = sum(z[0]**2+z[1]**2 for z in Z), sum(t*t for t in THREAD)
assert round(KEPT, 1) == 666.2 and round(LOST, 1) == 15.2 and round(KEPT+LOST, 1) == 681.4
assert round(100*KEPT/(KEPT+LOST), 1) == 97.8
LONGEST = max(range(150), key=THREAD.__getitem__)
assert LONGEST+1 == 101 and round(THREAD[LONGEST], 2) == .76 and IRIS[LONGEST] == (6.3, 3.3, 6.0, 2.5)
assert sum(t < .5 for t in THREAD) == 132


# ---- the play: a cup in a cloud
def cup():
    """Dots on the outline of a cup, nearly in one plane, turned by (A0, B0) in space."""
    flat = [(-1, 1-.2*k) for k in range(8)]+[(1, 1-.2*k) for k in range(8)]
    flat += [(-.8, -.6), (.8, -.6)]+[(-.6+.2*k, -.75) for k in range(7)]+[(-.8+.2*k, 1) for k in range(9)]
    flat += [(1+.55*cos(pi*(k/8-.5)), .3+.45*sin(pi*(k/8-.5))) for k in range(9)]
    mx, my = (sum(c)/len(flat) for c in zip(*flat, strict=True))
    r, u, n = basis(A0, B0)
    return [tuple((x-mx)*r[j]+(y-my)*u[j]+.11*((7*i) % 5-2)*n[j] for j in range(3)) for i, (x, y) in enumerate(flat)]


def basis(a, b):
    a, b = radians(a), radians(b)
    return (cos(a), 0, -sin(a)), (-sin(a)*sin(b), cos(b), -cos(a)*sin(b)), (sin(a)*cos(b), sin(b), cos(a)*cos(b))


def share(points, a, b):
    """The part of the squares that a flat picture keeps if you look along the direction (a, b)."""
    n = basis(a, b)[2]
    m = [sum(c)/len(points) for c in zip(*points, strict=True)]
    all_, off = 0, 0
    for p in points:
        d = [x-y for x, y in zip(p, m, strict=True)]
        all_ += sum(x*x for x in d)
        off += sum(x*y for x, y in zip(d, n, strict=True))**2
    return 1-off/all_


A0, B0 = 60, -25
CUP = cup()
BALL = [(s*x, t*y, 0) for x, y in ((1, 1),) for s in (1, -1) for t in (1, -1)]
BALL = BALL+[(z, x, y) for x, y, z in BALL]+[(y, z, x) for x, y, z in BALL]
assert len(BALL) == 12 and all(isclose(share(BALL, a, b), 2/3) for a in range(-90, 91, 15) for b in range(-90, 91, 15))
GRID = {(a, b): share(CUP, a, b) for a in range(-90, 91, 5) for b in range(-90, 91, 5)}
if __name__ == '__main__':
    best = max(GRID, key=GRID.get)
    print(len(CUP), best, GRID[best], 'start', GRID[0, 0], 'worst', min(GRID.values()), 'over 96:', [k for k in GRID if GRID[k] > .96])
    print('all numbers of 14.5 agree')
