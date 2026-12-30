"""The numbers of the workshop of G1 2: letters of dough, the pieces of the street that convict a postman, seven compartments, and the puzzles."""
from collections import deque
from fractions import Fraction as F
from itertools import combinations, permutations, product

# ---- the letters. Each stroke joins two knots, and each knot is a place where strokes meet or end.
LETTERS = {
    'C': ['ab'], 'I': ['ab'], 'S': ['ab'], 'O': ['aa'], 'D': ['aa'], 'T': ['am', 'bm', 'cm'], 'E': ['am', 'bm', 'cm'], 'Y': ['am', 'bm', 'cm'],
    'X': ['am', 'bm', 'cm', 'dm'], 'H': ['am', 'bm', 'cn', 'dn', 'mn'], 'P': ['mm', 'am'], 'A': ['mn', 'mn', 'am', 'bn'], '8': ['mm', 'mm'],
}
FINE = 5   # small points inside each stroke


def net(name):
    near = {}
    for i, (u, v) in enumerate(LETTERS[name]):
        chain = [u] + [(i, k) for k in range(FINE)] + [v]
        for p, q in zip(chain, chain[1:], strict=False):
            near.setdefault(p, set()).add(q)
            near.setdefault(q, set()).add(p)
    return near


def pieces(near, gone):
    left, n = set(near) - set(gone), 0
    while left:
        n, todo = n + 1, [left.pop()]
        while todo:
            for q in near[todo.pop()] & left:
                left.remove(q)
                todo.append(q)
    return n


def cuts(name, k=1):
    """How many choices of k points leave 1, 2, 3 ... pieces."""
    near, out = net(name), {}
    for gone in combinations(near, k):
        n = pieces(near, gone)
        out[n] = out.get(n, 0) + 1
    return out


# ---- the street: the moments that land strictly between the places a and b, as (from, is it in, to)
def honest(a, b):
    if a >= b:
        return None
    return (a if a < 2 else 3 + F(a - 2) / 2, False, b if b <= 2 else 3 + F(b - 2) / 2)


def quick(a, b):
    if a >= b or (a >= 2 and b <= 4):
        return None
    if a < 2:
        return (a, False, min(b, 2) if b <= 4 else b - 2)
    return (F(2), True, b - 2) if a < 4 else (a - 2, False, b - 2)


STRIPS = ((F(1, 2), F(3, 2)), (F(3, 2), F(9, 2)), (F(2), F(3)), (F(7, 2), F(5)), (F(9, 2), F(11, 2)), (F(2), F(6)))

# ---- the doll's house
ROOMS = 'abc'
OPEN = [frozenset(), frozenset('a'), frozenset('ab'), frozenset('abc')]
CLOSED = [frozenset(ROOMS) - u for u in OPEN]


def image(m, s):
    return frozenset(m[ROOMS.index(p)] for p in s)


def stamps(m):
    back = lambda u: frozenset(p for p in ROOMS if m[ROOMS.index(p)] in u)
    has = (all(back(u) in OPEN for u in OPEN), all(image(m, u) in OPEN for u in OPEN), all(image(m, k) in CLOSED for k in CLOSED))
    return ''.join(c for c, on in zip('COK', has, strict=True) if on)


def walks():
    """All shortest walks from abc that see seven compartments. A press sends one doll one room up, and from the attic to the kitchen."""
    todo, out = deque([('abc',)]), []
    while todo:
        w = todo.popleft()
        if out and len(w) >= len(out[0]) + 1:
            break
        if len({stamps(m) for m in w}) == 7:
            out.append(w)
            continue
        for i in range(3):
            m = w[-1]
            m = m[:i] + ROOMS[(ROOMS.index(m[i]) + 1) % 3] + m[i + 1:]
            if stamps(m) not in {stamps(x) for x in w}:   # with seven compartments six presses are the least, so each press must find a new one
                todo.append((*w, m))
    return out


if __name__ == '__main__':
    assert all(cuts(x) == {1: 2, 2: FINE} for x in 'CIS') and all(set(cuts(x)) == {1} for x in 'OD')
    assert all(cuts(x) == {1: 3, 2: 3 * FINE, 3: 1} for x in 'TEY') and cuts('X') == {1: 4, 2: 4 * FINE, 4: 1}
    assert cuts('H') == {1: 4, 2: 5 * FINE, 3: 2} and cuts('P') == {1: FINE + 1, 2: FINE + 1}
    assert max(cuts('A')) == 2 == max(cuts('P')) and max(cuts('A', 2)) == 4 and max(cuts('P', 2)) == 3 and max(cuts('8')) == 2
    # the street: only the pieces that contain 4 and begin at 2 or later convict the second postman
    half = [F(k, 2) for k in range(13)]
    guilty = [(a, b) for a in half for b in half if a < b and quick(a, b) and quick(a, b)[1]]
    assert guilty == [(a, b) for a in half for b in half if 2 <= a < 4 < b] and max(guilty, key=lambda v: v[1] - v[0]) == (2, 6)
    assert not any(honest(a, b)[1] for a in half for b in half if a < b)
    place = lambda t: t if t < 2 else t + 2
    first = lambda t: t if t < 2 else 2 if t < 3 else 2 * t - 4
    for a, b in combinations(half, 2):
        for t in (F(k, 24) for k in range(0, 121)):
            for f, g, end in ((place, quick, 4), (first, honest, 5)):
                s = g(a, b)
                assert t > end or (a < f(t) < b) == bool(s and (s[0] < t < s[2] or (s[1] and t == s[0]))), (a, b, t)
    assert [quick(*v) for v in STRIPS] == [(F(1, 2), False, F(3, 2)), (F(3, 2), False, F(5, 2)), None, (2, True, 3), (F(5, 2), False, F(7, 2)), (2, True, 4)]
    # the seven compartments
    assert walks() and all(len(w) == 7 for w in walks()) and len(walks()) == 3
    assert ('abc', 'aba', 'abb', 'bbb', 'cbb', 'cbc', 'ccc') in walks()
    assert [stamps(m) for m in ('abc', 'aba', 'abb', 'bbb', 'cbb', 'cbc', 'ccc')] == ['COK', 'O', 'CO', 'C', '', 'K', 'CK']
    # puzzle 4: maps between a house with two rooms and the house with three
    small = [frozenset(), frozenset('a'), frozenset('ab')]

    def good(dom, od, cod, oc):
        return [m for m in product(cod, repeat=len(dom)) if all(frozenset(p for p, q in zip(dom, m, strict=True) if q in u) in od for u in oc)]

    assert len(good('ab', small, 'abc', OPEN)) == 6 and len(good('abc', OPEN, 'ab', small)) == 4
    # puzzle 5
    assert [2 * 1 == v for v in (3 - 1, 1 + 2, 2 / 1)] == [True, False, True]
    # puzzle 8: the island of tale 2.5
    island = {frozenset(), frozenset('q'), frozenset('pq'), frozenset('qr'), frozenset('pqr'), frozenset('pqrs')}
    same = [m for m in permutations('pqrs') if {frozenset(m['pqrs'.index(x)] for x in u) for u in island} == island]
    assert same == [('p', 'q', 'r', 's'), ('r', 'q', 'p', 's')]
    # puzzle 9: red from p, blue from q, r, s
    demand = [frozenset('p'), frozenset('qrs')]
    fence = {frozenset(), frozenset('pqrs'), *demand}
    assert all(u & v in fence and u | v in fence for u in fence for v in fence)
    # puzzle 10: a ring of radius 1/2 loses the first ant at each tenth stop, the second ant is inside from stop 3 on
    jump = lambda n: F(1) if n % 10 == 0 else F(1, n)
    assert [n for n in range(3, 60) if jump(n) >= F(1, 2)] == [10, 20, 30, 40, 50] and all(abs(F((-1) ** n, n)) < F(1, 2) for n in range(3, 300))
    print('ok')
