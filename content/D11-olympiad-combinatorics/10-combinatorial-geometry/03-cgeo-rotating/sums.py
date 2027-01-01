"""The numbers of D11 10.3: a straight string that turns against the clock from nail to nail, in whole numbers only."""
import os
import random
import sys
from fractions import Fraction as F
from itertools import product
from math import atan2, degrees

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from wall import WALL, general, hull

BELLS = {n: WALL[n] for n in 'ABCEF'}   # D and G are pulled out
START = ('F', (1, 1))                    # the string lies on F and goes one square up for one square to the right
EDGE = ('A', (1, -2))                    # the start at the edge


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def minus(p, q):
    return p[0] - q[0], p[1] - q[1]


def sides(name, u, nails):
    """The nails left and right of the string through the nail in the direction u."""
    left = ''.join(n for n in nails if n != name and cross(u, minus(nails[n], nails[name])) > 0)
    right = ''.join(n for n in nails if n != name and cross(u, minus(nails[n], nails[name])) < 0)
    return left, right


def next_nail(name, u, nails):
    """Turn against the clock: the first nail that the string meets, its direction then, and the half (front or back) that meets it."""
    found = []
    for n in nails:
        if n != name:
            v = minus(nails[n], nails[name])
            if cross(u, v) > 0:
                found.append((v, n, 'front'))
            elif cross(u, v) < 0:
                found.append(((-v[0], -v[1]), n, 'back'))
    best = found[0]
    for f in found[1:]:
        if cross(f[0], best[0]) > 0:
            best = f
    return best


def run(start, nails, steps):
    """The list of (nail, direction at the start, left and right just after the start, direction at the end, next nail, half)."""
    name, u = start
    way = []
    for _ in range(steps):
        v, n, half = next_nail(name, u, nails)
        here = sides(name, u, nails)
        if not (len(here[0]) + len(here[1]) == len(nails) - 1):   # the old nail is still on the string: look a little later
            w = (u[0] * 1000 + v[0], u[1] * 1000 + v[1])
            here = sides(name, w, nails)
        way.append((name, u, here, v, n, half))
        name, u = n, v
    return way


def counts(name, nails):
    """The numbers of nails to the left while the string turns once round one nail, from its first direction that is free."""
    dirs = sorted({d for n in nails if n != name for v in (minus(nails[n], nails[name]),) for d in (v, (-v[0], -v[1]))}, key=lambda d: atan2(d[1], d[0]))
    dirs = [(F(x, max(abs(x), abs(y))), F(y, max(abs(x), abs(y)))) for x, y in dirs]
    between = [(a[0] + b[0], a[1] + b[1]) for a, b in zip(dirs, dirs[1:] + dirs[:1], strict=True)]
    return [len(sides(name, m, nails)[0]) for m in between]


if __name__ == '__main__':
    assert general(BELLS.values()) and len(hull(BELLS.values())) == 4
    edge = run(EDGE, BELLS, 12)
    assert ''.join(a for a, *_ in edge) == 'ABCE' * 3 and all(len(h[0]) == 4 for _, _, h, *_ in edge)
    way = run(START, BELLS, 13)
    for a, _u, here, v, n, half in way[:7]:
        print(a, 'left', here[0], 'right', here[1], 'turns to', v, round(degrees(atan2(v[1], v[0])) % 360, 1), 'meets', n, half)
    assert [' '.join((a, *h)) for a, _, h, *_ in way[:7]] == ['F AE BC', 'B AE CF', 'E AB CF', 'F AB CE', 'C AB EF', 'A BC EF', 'F BC AE']
    assert [half for *_, half in way[:6]] == ['back', 'front', 'back', 'back', 'front', 'back']
    for (a, _, here, _, n, half), (b, _, after, *_) in zip(way, way[1:], strict=False):
        # the nail that is met and the old nail change their places on the same side: the front half meets left nails, the back half right nails
        k = 0 if half == 'front' else 1
        assert b == n and n in here[k] and a in after[k] and set(here[k]) - {n} == set(after[k]) - {a} and here[1 - k] == after[1 - k]
    slide = sorted((len(sides(n, START[1], BELLS)[0]), n) for n in BELLS)
    assert slide == [(0, 'E'), (1, 'A'), (2, 'F'), (3, 'B'), (4, 'C')]
    for n in BELLS:
        c = counts(n, BELLS)
        print('once round', n, c)
        assert 2 in c and all(abs(a - b) == 1 for a, b in zip(c, c[1:], strict=False))
    assert set(counts('F', BELLS)) == {1, 2, 3} and set(counts('C', BELLS)) == {0, 1, 2, 3, 4}
    # each start on this board, and the nails that have their turn
    seen = {}
    for n, d in product(BELLS, product(range(-9, 10), repeat=2)):
        if d != (0, 0) and sum(map(len, sides(n, d, BELLS))) == 4:
            seen.setdefault(len(sides(n, d, BELLS)[0]), set()).add(''.join(sorted({a for a, *_ in run((n, d), BELLS, 20)})))
    print('nails by the count on the left:', seen)
    assert seen == {0: {'ABCE'}, 4: {'ABCE'}, 1: {'ABCEF'}, 2: {'ABCEF'}, 3: {'ABCEF'}}
    # other boards: from the middle count each nail has its turn within half a turn and a little
    random.seed(7)
    done = 0
    while done < 300:
        size = random.randint(3, 9)
        nails = dict(zip('ABCDEFGHI', random.sample(list(product(range(14), repeat=2)), size), strict=False))
        if not general(nails.values()):
            continue
        k, done = (size - 1) // 2, done + 1
        u = (97, 89)
        (name,) = [n for n in nails if len(sides(n, u, nails)[0]) == k]
        assert {a for a, *_ in run((name, u), nails, size * size)} == set(nails)
        # with three nails or more two bells in a row belong to different pairs of nails
        pairs = [frozenset((a, n)) for a, _, _, _, n, _ in run((name, u), nails, size * size)]
        assert all(p != q for p, q in zip(pairs, pairs[1:], strict=False))
        # and each nail has its turn within half a turn: it is the nail of the start, or it is met on the way
        half = run((name, u), nails, 200)
        end = next(k for k, step in enumerate(half) if k and cross(u, step[3]) < 0)
        assert {n for *_, n, _ in half[:end]} | {name} == set(nails)
    # question 3: on a larger board a start with one nail on the left can leave a nail out
    for _ in range(200):
        nails = dict(zip('ABCDEFG', random.sample(list(product(range(10), repeat=2)), 7), strict=True))
        if general(nails.values()):
            (name,) = [n for n in nails if len(sides(n, (97, 89), nails)[0]) == 1]
            if {a for a, *_ in run((name, (97, 89)), nails, 60)} != set(nails):
                print('silent nail on', nails)
                break
    else:
        raise AssertionError('no such board')
    print('ok')
