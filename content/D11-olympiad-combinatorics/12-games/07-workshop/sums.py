"""All numbers of the workshop of D11 Chapter 12."""
from functools import cache
from itertools import product
from random import Random

HEAPS = [(3, 4, 5), (2, 4, 6), (4, 5, 6), (1, 6, 7)]          # the deals of the play three-heaps
ROWS = [(4, 7), (5, 9), (2, 3, 6), (1, 4)]                     # the deals of the play skittle-alley
PAIRS = [(0, 0), (1, 2), (3, 5), (4, 7), (6, 10), (8, 13)]     # the crosses of the third experiment
PLATE, COIN = 80, 12                                           # millimetres: the circle on the plate, the radius of a coin
LAMPS = [4, 3, 4]                                              # red, yellow and blue lamps that are lit at the start


def solver(moves):
    """A function that says if a position is bad for the person who has to move; the last move wins."""
    @cache
    def bad(p):
        return all(not bad(q) for q in moves(p))
    return bad


def heap_moves(p):
    return [tuple(sorted(p[:i] + (k,) + p[i + 1:])) for i, n in enumerate(p) for k in range(n)]


def row_moves(p):
    """One ball at the rows p: it knocks down one skittle or two that stand side by side."""
    return [tuple(sorted(x for x in p[:i] + p[i + 1:] + (a, n - t - a) if x))
            for i, n in enumerate(p) for t in (1, 2) if t <= n for a in range(n - t + 1)]


def coin_moves(p):
    """One coin on squared paper: left, down, or left and down by equally much."""
    x, y = p
    return [(k, y) for k in range(x)] + [(x, k) for k in range(y)] + [(x - k, y - k) for k in range(1, min(x, y) + 1)]


def king_moves(p):
    x, y = p
    return [q for q in ((x - 1, y), (x, y - 1), (x - 1, y - 1)) if min(q) >= 0]


def half_moves(n):
    return [n - t for t in range(1, n // 2 + 1)]


def chomp_moves(p):
    """A bar with p[0] pieces in the lower row and p[1] above; the piece (1, 1) is bitter and is never chosen."""
    a, b = p
    return [(k, min(k, b)) for k in range(1, a)] + [(a, k) for k in range(b)]


def divisor_moves(written, n=72):
    return [d for d in range(1, n + 1) if n % d == 0 and not any(d % w == 0 for w in written)]


@cache
def must_write_one(written=frozenset()):
    """True if the person who has to write a divisor of 72 will have to write the 1."""
    return all(d == 1 or not must_write_one(written | {d}) for d in divisor_moves(written))


def plate(rng, plan, cup=False):
    """Coins on a plate, places on a grid of one millimetre. plan: 0 no plan, 1 the first person copies, 2 the second one."""
    reach = PLATE - COIN
    far = (2 * COIN) ** 2
    free = {(x, y) for x in range(-reach, reach + 1) for y in range(-reach, reach + 1) if x * x + y * y <= reach * reach}
    n, last = 0, None

    def put(c):
        nonlocal free
        free = {q for q in free if (q[0] - c[0]) ** 2 + (q[1] - c[1]) ** 2 >= far}
    if cup:
        put((0, 0))
    while free:
        first = n % 2 == 0
        if plan == 1 and first:
            c = (0, 0) if n == 0 else (-last[0], -last[1])
        elif plan == 2 and not first:
            c = (-last[0], -last[1])
        else:
            c = rng.choice(sorted(free))
        assert c in free
        put(c)
        last, n = c, n + 1
    return n


rng = Random(12)
WILD = [plate(rng, 0) for _ in range(6)]
COPY = [plate(rng, 1) for _ in range(6)]
CUP = [plate(rng, 2, cup=True) for _ in range(6)]


if __name__ == '__main__':
    assert (WILD, COPY, CUP) == ([23, 21, 20, 22, 22, 22], [23, 19, 23, 19, 21, 21], [22, 22, 18, 22, 20, 20])
    assert all(n % 2 for n in COPY) and not any(n % 2 for n in CUP) and {n % 2 for n in WILD} == {0, 1}
    heaps, rows, coin = solver(heap_moves), solver(row_moves), solver(coin_moves)
    # the good first moves of the four deals of each play; an empty list: let the other person begin
    assert [sorted({q for q in heap_moves(p) if heaps(q)}) for p in HEAPS] == [[(1, 4, 5)], [], [(1, 4, 5), (2, 4, 6), (3, 5, 6)], []]
    good = [sorted({q for q in row_moves(p) if rows(q)}) for p in ROWS]
    assert good == [[(2, 3, 4), (2, 7)], [], [(1, 2, 6), (2, 2, 3, 3), (2, 3, 4), (3, 6)], []]
    deals = [tuple(sorted(p)) for p in product(range(1, 8), repeat=3)]
    assert len(deals) == 343 and sum(heaps(p) for p in deals) == 42
    crosses = [(x, y) for x in range(14) for y in range(x, 14) if coin((x, y))]
    assert crosses == PAIRS
    # the three cases of the reason: 2 and 6, 3 and 9, 6 and 9
    assert (1, 2) in PAIRS and (3, 5) in PAIRS and (6, 10) in PAIRS and (4, 7) == (6 - 2, 9 - 2) and (4, 7) in PAIRS
    # the rule: the smallest number that is not used yet, and the difference one larger
    used, found = {0}, [(0, 0)]
    for k in range(1, 30):
        a = next(n for n in range(200) if n not in used)
        found.append((a, a + k))
        used |= {a, a + k}
    assert [(x, y) for x in range(40) for y in range(x, 40) if coin((x, y))] == [p for p in found if p[1] < 40]
    assert [q for q in coin_moves((6, 9)) if coin(q)] == [(4, 7)]
    # puzzles
    pile = solver(lambda n: [n - t for t in (1, 2) if t <= n])
    assert [n for n in range(13) if pile(n)] == [0, 3, 6, 9, 12] and not pile(10)

    @cache
    def misere(n):
        return n > 0 and all(not misere(n - t) for t in (1, 2) if t <= n)
    assert [n for n in range(13) if misere(n)] == [1, 4, 7, 10]
    # the daisy with 12 petals: after the first move a row of 11 or 10 is left, and both are good for the other person
    assert not rows((11,)) and not rows((10,)) and rows((5, 5)) and rows((4, 4))
    assert sorted({q for q in heap_moves((5, 6, 7)) if heaps(q)}) == [(1, 6, 7), (2, 5, 7), (3, 5, 6)]
    king = solver(king_moves)
    assert all(king((x, y)) == (x % 2 == y % 2 == 0) for x in range(8) for y in range(8)) and [q for q in king_moves((7, 7)) if king(q)] == [(6, 6)]
    bar = solver(chomp_moves)
    assert [p for p in ((a, b) for a in range(1, 9) for b in range(a + 1)) if bar(p)] == [(a, a - 1) for a in range(1, 9)]
    assert [q for q in chomp_moves((7, 7)) if bar(q)] == [(7, 6)]
    two = solver(lambda p: [(p[0] - t, p[1]) for t in (1, 2, 3) if t <= p[0]] + [(p[0], q) for q in row_moves(p[1])])
    assert {q for q in [(9 - t, (5,)) for t in (1, 2, 3)] + [(9, q) for q in row_moves((5,))] if two(q)} == {(9, (4,))}
    half = solver(half_moves)
    assert [n for n in range(1, 70) if half(n)] == [1, 3, 7, 15, 31, 63] and [q for q in half_moves(20) if half(q)] == [15]
    assert len(divisor_moves(())) == 12 and not must_write_one()
    # the divisors 2^a * 3^b of 72 are the bar of 12.3 with 3 rows and 4 columns: the only good first number is 12 = 2^2 * 3
    assert [d for d in divisor_moves(()) if d > 1 and must_write_one(frozenset({d}))] == [12]
    # the lamps over the door
    lit = {tuple(i != 4 for i in range(12))}
    todo = list(lit)
    while todo:
        p = todo.pop()
        for k in range(10):
            q = tuple(v != (k <= i <= k + 2) for i, v in enumerate(p))
            if q not in lit:
                lit.add(q)
                todo.append(q)
    assert len(lit) == 1024 and max(map(sum, lit)) == 11 and LAMPS == [sum(i % 3 == c for i in range(12) if i != 4) for c in range(3)]
    assert {p.index(False) + 1 for p in lit if sum(p) == 11} == {2, 5, 8, 11}
    print('workshop ok')
