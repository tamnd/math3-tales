"""The numbers of the workshop of F1 3: the bridge of eleven pieces, the three glasses, the folded triangle, and ten puzzles."""
from collections import deque
from itertools import combinations, product
from math import hypot, isqrt, pi, sqrt, tan

# what each piece of the small bridge lies on: 1 to 4 are pebbles, 5 to 11 are matches
LIES = {1: (), 2: (), 3: (), 4: (), 5: (1, 2), 6: (1, 2), 7: (1, 4), 8: (3, 5, 6), 9: (8,), 10: (8, 9), 11: (7, 9, 10)}
FALLS = {1: [5, 6, 7, 8, 9, 10, 11], 2: [5, 6, 8, 9, 10, 11], 3: [8, 9, 10, 11], 4: [7, 11], 5: [8, 9, 10, 11],
        6: [8, 9, 10, 11], 7: [11], 8: [9, 10, 11], 9: [10, 11], 10: [11], 11: []}
FOLDS = [(70, 99), (29, 41), (12, 17), (5, 7), (2, 3), (1, 1)]
TILES = 4_444_447


def falls(out):
    """What comes down when the pieces in out are taken away. One pass is enough, because each piece lies on smaller numbers only."""
    gone = set(out)
    for piece, under in LIES.items():
        if gone & set(under):
            gone.add(piece)
    return sorted(gone-set(out))


def glasses(n, k, start=None):
    """The least number of moves until all n glasses stand upside down, if each move turns k of them. None if it cannot be done."""
    start = start or (0,)*n
    seen, queue = {start: 0}, deque([start])
    while queue:
        now = queue.popleft()
        for pick in combinations(range(n), k):
            new = tuple(1-g if i in pick else g for i, g in enumerate(now))
            if new not in seen:
                seen[new] = seen[now]+1
                queue.append(new)
    return seen.get((1,)*n), seen


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))


if __name__ == '__main__':
    # 1. the small bridge
    assert all(max(u, default=0) < p for p, u in LIES.items())
    assert {p: falls([p]) for p in LIES} == FALLS
    assert max(len(v) for v in FALLS.values()) == 7 and [p for p, v in FALLS.items() if len(v) == 7] == [1]
    best = max((c for r in range(12) for c in combinations(LIES, r) if 8 not in c and 8 not in falls(c)), key=len)
    assert best == (4, 7, 9, 10, 11)
    # 2. the glasses
    least, seen = glasses(3, 2)
    assert least is None and len(seen) == 4 and {sum(s) for s in seen} == {0, 2}
    assert glasses(3, 2, (0, 1, 0))[0] == 1 and glasses(4, 3)[0] == 4 and glasses(3, 2, (1, 0, 1))[0] is None
    show = [0, 1, 0]
    for pick in ((0, 1), (0, 2), (0, 1)):
        for i in pick:
            show[i] = 1-show[i]
    assert show == [1, 1, 1]
    assert {sum(1 if g == 0 else -1 for g in pair) for pair in product((0, 1), repeat=2)} == {2, 0, -2}
    # 3. the triangle
    a, c = FOLDS[0]
    for row in FOLDS:
        assert row == (a, c) and abs(c*c-2*a*a) == 1
        a, c = c-a, 2*a-c
    assert (a, c) == (0, 1) and round(70*sqrt(2), 1) == 99.0
    e = 70*tan(pi/8)
    assert abs(e-(70*sqrt(2)-70)) < 1e-9 and round(e) == 29 and round(hypot(e, e)) == 41
    for a in range(1, 50):
        for c in range(1, 50):
            assert (2*a-c)**2-2*(c-a)**2 == -(c*c-2*a*a)
    # puzzles
    assert isqrt(15)**2 != 15
    assert all((3*n+1) % 2 == 1 for n in range(-20, 21, 2))
    assert [2**n+1 for n in range(4)] == [2, 3, 5, 9] and 4 % 4 == 0 and 2 % 4 != 0
    assert not any(prime(p) and prime(4-p) and p != 4-p for p in range(1, 4))
    assert not {2**k for k in range(1, 60)} & {3**k for k in range(1, 60)}
    places = [(i, j) for i in range(8) for j in range(8) if (i, j) not in ((0, 0), (7, 7))]
    assert len(places) == 62 and sorted(sum((i+j) % 2 == b for i, j in places) for b in (0, 1)) == [30, 32]
    assert {n**4 % 10 for n in range(10)} == {0, 1, 5, 6} and {n*n % 10 for n in range(10)} == {0, 1, 4, 5, 6, 9}
    assert TILES == 4*1_111_111+3 and {(x*x+y*y) % 4 for x in range(4) for y in range(4)} == {0, 1, 2}
    assert [n*(n+1)*(n+2)*(n+3)+1 for n in (1, 2, 3)] == [25, 121, 361] and all(n*(n+1)*(n+2)*(n+3)+1 == (n*n+3*n+1)**2 for n in range(-30, 30))
    assert abs((sqrt(2)**sqrt(2))**sqrt(2)-2) < 1e-12
    print('ok')
