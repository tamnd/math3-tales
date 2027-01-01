"""The numbers of the workshop of D11 Chapter 5. Each number in the text, in the pictures and in the play comes from here."""
from itertools import combinations, permutations, product
from math import cos, hypot, pi, sin
from random import Random

# The button on the plate: it starts on 0 and walks round seven places
ROWS = [[1, 1, 1, 1, 1, 1], [1, 2, 6, 4, 5, 1], [1, 2, 6, 4, 5, 1, 3], [3, 1, 4, 1, 5, 2, 6]]


def stops(row, n=7):
    """The places on which the button stands, the start with them."""
    out = [0]
    for x in row:
        out.append((out[-1] + x) % n)
    return out


def again(row, n=7):
    """The first stretch of neighbours that brings the button back to a place, or nothing."""
    seen = {}
    for k, p in enumerate(stops(row, n)):
        if p in seen:
            return row[seen[p]:k]
        seen[p] = k
    return None


# The trick with five cards. A card is (value 1 to 13, suit 0 to 3): clubs, diamonds, hearts, spades
ORDERS = ['SML', 'SLM', 'MSL', 'MLS', 'LSM', 'LMS']  # they say 1, 2, 3, 4, 5, 6
HAND = [(4, 2), (9, 0), (11, 2), (2, 3), (13, 1)]
OPEN = [(11, 2), (13, 1), (9, 0), (2, 3)]
SECOND = [(10, 0), (4, 1), (1, 3), (8, 2)]


def steps(a, b):
    """Steps from the value a to the value b round the ring of thirteen."""
    return (b - a) % 13


def order(three):
    low = sorted(three)
    return ''.join('SML'[low.index(c)] for c in three)


def show(hand):
    """The hidden card and the four open cards in their order."""
    for a, b in permutations(sorted(hand), 2):
        if a[1] == b[1] and steps(a[0], b[0]) <= 6:
            rest = [c for c in hand if c not in (a, b)]
            return b, [a] + next(list(p) for p in permutations(rest) if order(p) == ORDERS[steps(a[0], b[0]) - 1])


def name(four):
    """The fifth card, told from the four open ones."""
    a, far = four[0], ORDERS.index(order(four[1:])) + 1
    return (a[0] + far - 1) % 13 + 1, a[1]


# Puzzles
RING = (1, 4, 9, 5, 3, 7, 8, 2, 6, 10)
WET = [[9, 4, 13, 7], [1, 11, 6, 3], [12, 8, 2, 15], [5, 14, 10, 16]]  # the floor from the bucket in 5.2
MARKED = [(0, 0), (1, 1), (1, 2), (0, 3)]  # in each column an empty tile beside a filled one


def triples(ring):
    return [ring[i] + ring[(i + 1) % 10] + ring[(i + 2) % 10] for i in range(10)]


def moment(floor):
    """The first number at which each row or each column has a number."""
    n = len(floor)
    at = {floor[r][c]: (r, c) for r in range(n) for c in range(n)}
    rows, cols = set(), set()
    for k in range(1, n * n + 1):
        rows.add(at[k][0])
        cols.add(at[k][1])
        if len(rows) == n or len(cols) == n:
            return k, len(cols) == n


# The mat of puzzle 10: a long oval with the centre on a corner, y goes down
LONG, WIDE, TURN = 2.25, .6, .78
STEP, SHIFT = (1, 1), (.17, -.12)  # the step between the two points of the half mat, and how far their middle is from the centre
POINT_P = (STEP[0] / 2 + SHIFT[0], STEP[1] / 2 + SHIFT[1])
POINT_Q = (-STEP[0] / 2 + SHIFT[0], -STEP[1] / 2 + SHIFT[1])


def mat(k, size=1, n=120):
    a = 2 * pi * k / n
    x, y = size * LONG * cos(a), size * WIDE * sin(a)
    return x * cos(TURN) - y * sin(TURN), x * sin(TURN) + y * cos(TURN)


def inside(p, size=1):
    x, y = p[0] * cos(TURN) + p[1] * sin(TURN), -p[0] * sin(TURN) + p[1] * cos(TURN)
    return hypot(x / LONG, y / WIDE) < size


# The third experiment
DOTS = [(1, 5), (8.6, 5.4), (4.4, .8), (4.7, 3.6)]
FIFTH = (7.6, 2.6)


def convex(four):
    """Four dots form a frame without a dent if none of them lies in the triangle of the others."""
    def turn(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    for p in four:
        a, b, c = (q for q in four if q != p)
        if (turn(a, b, p) > 0) == (turn(b, c, p) > 0) == (turn(c, a, p) > 0):
            return False
    return True


# The next door: who gave in what (coat, hat, umbrella, scarf)
BOOK = [[1, 1, 1, 0], [1, 0, 1, 0], [1, 0, 0, 0], [1, 1, 1, 1], [1, 1, 0, 0]]

if __name__ == '__main__':
    assert [stops(r) for r in ROWS] == [[0, 1, 2, 3, 4, 5, 6], [0, 1, 3, 2, 6, 4, 5], [0, 1, 3, 2, 6, 4, 5, 1], [0, 3, 4, 1, 2, 0, 2, 1]]
    assert [again(r) for r in ROWS] == [None, None, [2, 6, 4, 5, 1, 3], [3, 1, 4, 1, 5]] and sum(again(ROWS[2])) == 21 and sum(again(ROWS[3])) == 14
    good = [r for r in product(range(1, 7), repeat=6) if again(r) is None]
    assert len(good) == 720 and 6**6 == 46656
    assert all(again(list(r) + [x]) for r in good for x in range(1, 7))
    # the trick
    assert name(OPEN) == (4, 2) and sorted(OPEN + [(4, 2)]) == sorted(HAND) and steps(11, 4) == 6 and steps(4, 11) == 7 and show(HAND) == ((4, 2), OPEN)
    assert name(SECOND) == (13, 0) and order(SECOND[1:]) == 'MSL'
    assert all(min(steps(a, b), steps(b, a)) <= 6 for a, b in combinations(range(1, 14), 2))
    pack, luck = [(v, s) for v in range(1, 14) for s in range(4)], Random(5)
    for _ in range(20000):
        hand = luck.sample(pack, 5)
        hidden, four = show(hand)
        assert name(four) == hidden and hidden not in four and sorted([*four, hidden]) == sorted(hand)
    # puzzles 1 to 4
    assert 4 * 2 + 1 == 9 and 39 + 3 == 42
    sums = [(a, b, a + b) for a in range(1, 5) for b in range(a, 5) if a + b <= 4]
    fill = [p for p in product((0, 1), repeat=4) if p[0] == 0 and not any(p[a - 1] == p[b - 1] == p[c - 1] for a, b, c in sums)]
    assert fill == [(0, 1, 1, 0)]

    def odd(x):
        return x if x % 2 else odd(x // 2)
    assert len({odd(x) for x in range(1, 21)}) == 10 and not any(b % a == 0 for a, b in combinations(range(11, 21), 2))
    assert 5 * 5 * 2 + 1 == 51 and 28.2 < hypot(20, 20) < 28.3
    # puzzle 5
    assert sum(range(1, 11)) * 3 == 165 and (55 - 1) / 3 == 18 and sorted(RING) == list(range(1, 11)) and max(triples(RING)) == 18
    assert triples(RING) == [14, 18, 17, 15, 18, 17, 16, 18, 17, 15]
    # puzzles 6 to 8
    assert 111111 == 7 * 15873 and all(int('1' * k) % 7 for k in range(1, 6))
    assert not any((a[0] + b[0]) % 2 == (a[1] + b[1]) % 2 == 0 for a, b in combinations([(0, 0), (1, 0), (0, 1), (1, 1)], 2))
    assert 2**3 == 8 and 8 * 2 + 9 == 25 and 2 * 512 + 513 == 1537 <= 1985
    assert 6 * 150 == 900 == 30**2
    plain = [(a, b, c) for a in range(8) for b in range(8) for c in range(8)]  # the exponents of 2, 3 and 5
    for _ in range(300):
        left, pairs = luck.sample(plain, 25), {}
        while pair := next((d for d in combinations(left, 2) if not any((x + y) % 2 for x, y in zip(*d, strict=True))), None):
            left = [x for x in left if x not in pair]
            root = tuple((x + y) // 2 % 2 for x, y in zip(*pair, strict=True))
            if root in pairs:
                assert all(sum(x) % 4 == 0 for x in zip(*pair, *pairs[root], strict=True))
                break
            pairs[root] = pair
        else:
            raise AssertionError('no four numbers')
    squares = [k * k for k in range(1, 31)]
    assert not any(a * b in squares for a, b in combinations([1, 2, 3, 5, 6, 10, 15, 30], 2))  # eight are not enough
    # puzzle 9
    assert moment(WET) == (4, True)
    late = [WET[r][c] for r, c in MARKED]
    assert late == [9, 11, 6, 7] and max(late) >= 4 + 4 and WET[0][1] == 4 and 11 - 4 == 7
    # puzzle 10
    assert pi * LONG * WIDE > 4 and pi * LONG * WIDE / 4 > 1 and inside(POINT_P, .5) and inside(POINT_Q, .5)
    big = [(2 * POINT_P[0], 2 * POINT_P[1]), (-2 * POINT_Q[0], -2 * POINT_Q[1])]
    assert all(inside(p) for p in big) and hypot((big[0][0] + big[1][0]) / 2 - STEP[0], (big[0][1] + big[1][1]) / 2 - STEP[1]) < 1e-9 and inside(STEP)
    assert [round(x, 2) for x in (*POINT_P, *POINT_Q)] == [.67, .38, -.33, -.62]
    print('area of the mat', pi * LONG * WIDE)
    # the game
    assert not convex(DOTS) and any(convex(list(f)) for f in combinations([*DOTS, FIFTH], 4))
    print('frames', [f for f in combinations(range(5), 4) if convex([[*DOTS, FIFTH][i] for i in f])])
    # the next door
    assert [sum(r) for r in BOOK] == [3, 2, 1, 4, 2] and [sum(c) for c in zip(*BOOK, strict=True)] == [5, 3, 3, 1] and sum(map(sum, BOOK)) == 12
    assert 7 * 3 == 21 and 4 * 5 == 20
    print('ok')
