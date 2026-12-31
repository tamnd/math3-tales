"""The numbers of the workshop of D1 Chapter 6: the pieces of the plate, the tower of coins, the two knobs and the puzzles."""
from fractions import Fraction as Q
from itertools import combinations, product


def plate(places):
    """Lines, crossings and pieces, if each dot on the rim is joined with each other one. A place t is the point ((1 - tt), 2t) : (1 + tt)."""
    dots = [((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)) for t in map(Q, places)]
    meet = {}
    for a, b, c, d in combinations(range(len(dots)), 4):
        # The dots stand in order on the rim, so of the four only the lines a-c and b-d cross inside.
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = dots[a], dots[c], dots[b], dots[d]
        det = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3)
        s = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / det
        assert 0 < s < 1
        meet.setdefault((x1 + s * (x2 - x1), y1 + s * (y2 - y1)), set()).update({(a, c), (b, d)})
    lines = len(dots) * (len(dots) - 1) // 2
    # A line adds one piece, and one more for each place where it crosses older lines.
    return lines, len(meet), 1 + lines + sum(len(v) - 1 for v in meet.values())


def tower(n):
    """The coins (1 is the smallest) in the order of their moves, and the towers after each move, from saucer 0 to saucer 2."""
    posts, moves, seen = [list(range(n, 0, -1)), [], []], [], []

    def carry(k, a, b):
        if k:
            carry(k - 1, a, 3 - a - b)
            posts[b].append(posts[a].pop())
            moves.append((k, a, b))
            seen.append([tuple(p) for p in posts])
            carry(k - 1, 3 - a - b, b)
    carry(n, 0, 2)
    return moves, seen


def shortest(n, allowed):
    """The least number of moves from post 0 to post 2, found by trying everything."""
    start, goal, seen, front, count = (0,) * n, (2,) * n, {(0,) * n}, [(0,) * n], 0
    while goal not in seen:
        assert start in seen
        count, new = count + 1, []
        for s in front:
            for d, b in product(range(n), range(3)):
                if (s[d], b) in allowed and s[d] not in s[:d] and b not in s[:d]:
                    t = s[:d] + (b,) + s[d + 1:]
                    if t not in seen:
                        seen.add(t)
                        new.append(t)
        front = new
    return count


def mix(b, c, count=5):
    return [b * 2**n + c * (-1)**n for n in range(1, count + 1)]


ORDERS = {'A': [5, 7, 17, 31, 65], 'B': [4, 2, 10, 14, 34], 'C': [3, 3, 9, 15, 35], 'D': [1, 3, 5, 11, 21]}
AMOUNTS = {'A': (2, -1), 'B': (1, -2), 'C': (1, -1), 'D': (Q(2, 3), Q(1, 3))}


def row(first, rule, count):
    out = list(first)
    while len(out) < count:
        out.append(rule(out))
    return out


if __name__ == '__main__':
    rim = [-5, -2, Q(-1, 2), Q(1, 5), 1, 3]
    assert [plate(rim[:n]) for n in range(1, 7)] == [(0, 0, 1), (1, 0, 2), (3, 0, 4), (6, 1, 8), (10, 5, 16), (15, 15, 31)]
    # Three lines through the middle: three pairs of opposite dots. The place of the dot opposite t is -1/t.
    assert plate([-3, -1, Q(-1, 2), Q(1, 3), 1, 2]) == (15, 13, 30)
    assert plate([-7, -3, -1, Q(-1, 5), Q(1, 2), Q(3, 2), 5])[2] == 57 == 1 + 21 + 35
    # The coins.
    moves, seen = tower(4)
    order = [k for k, a, b in moves]
    assert order == [1, 2, 1, 3, 1, 2, 1, 4, 1, 2, 1, 3, 1, 2, 1] and [order.count(k) for k in (1, 2, 3, 4)] == [8, 4, 2, 1] and order[11] == 3
    assert [k for k, a, b in tower(3)[0]] == [1, 2, 1, 3, 1, 2, 1] and 1 + 2 + 4 + 8 == 15
    for n in range(1, 7):
        turn = [(b - a) % 3 for k, a, b in tower(n)[0] if k == 1]
        assert len(set(turn)) == 1 and all((k == 1) == (i % 2 == 0) for i, (k, a, b) in enumerate(tower(n)[0]))
        # The paver's rule: the smallest coin goes round 1, 2, 3, and between its moves the smaller top coin of the two other squares moves.
        squares, small = [list(range(n, 0, -1)), [], []], 0
        for i in range(2**n - 1):
            a, b = (small, (small + 1) % 3) if i % 2 == 0 else sorted({0, 1, 2} - {small}, key=lambda q: squares[q][-1] if squares[q] else n + 1)
            small = b if i % 2 == 0 else small
            assert not squares[b] or squares[b][-1] > squares[a][-1]
            squares[b].append(squares[a].pop())
        assert len(squares[2 if n % 2 == 0 else 1]) == n
    assert [[i for i, k in enumerate(order, 1) if k == c] for c in (2, 3, 4)] == [[2, 6, 10, 14], [4, 12], [8]]
    anywhere = [(a, b) for a in range(3) for b in range(3) if a != b]
    assert [shortest(n, anywhere) for n in range(1, 6)] == [1, 3, 7, 15, 31]
    # The knobs.
    for name, (b, c) in AMOUNTS.items():
        want = ORDERS[name]
        assert mix(b, c)[:2] == want[:2] and Q(sum(want[:2]), 6) == b and 2 * b - want[0] == c
        assert (mix(b, c) == want) == (name != 'C')
    assert mix(1, -1) == [3, 3, 9, 15, 33] and 15 + 2 * 9 == 33 and mix(1, 0) == [2, 4, 8, 16, 32]
    # The puzzles.
    lamps = [sum('11' not in ''.join(w) for w in product('01', repeat=n)) for n in range(1, 11)]
    assert lamps == row([2, 3], lambda r: r[-1] + r[-2], 10) and lamps[:3] == [2, 3, 5] and lamps[-1] == 144
    assert row([1], lambda r: 2 * r[-1] + 3, 6) == [2 * 2**n - 3 for n in range(1, 7)] and 2 * 2**1 - 3 == 1 and 2 * -3 + 3 == -3
    p = row([1, 2], lambda r: r[-1] + r[-2], 100)
    assert all((v % 2 == 0) == (n % 3 == 2) for n, v in enumerate(p, 1)) and p[99] % 2 == 1 and 100 % 3 == 1
    assert row([1], lambda r: 2 * r[-1] + 1, 4) == [1, 3, 7, 15] and [n * n - n + 1 for n in range(1, 5)] == [1, 3, 7, 13]
    assert row([1, 3], lambda r: 2 * r[-1] + r[-2], 4) == [1, 3, 7, 17]
    colours = row([2, 7], lambda r: 2 * r[-1] + 3 * r[-2], 8)
    assert colours[:4] == [2, 7, 20, 61] and all(4 * v == 3**(n + 1) + (-1)**n for n, v in enumerate(colours, 1))
    near = [(0, 1), (1, 0), (1, 2), (2, 1)]
    assert [shortest(n, near) for n in range(1, 6)] == [3**n - 1 for n in range(1, 6)] == [2, 8, 26, 80, 242]
    debt = row([3, 0], lambda r: 6 * r[-1] - 9 * r[-2], 8)
    assert debt[:4] == [3, 0, -27, -162] and all(v == (2 - n) * 3**n for n, v in enumerate(debt, 1))
    times = row([2, 2], lambda r: r[-1] * r[-2], 8)
    assert times[:6] == [2, 2, 4, 8, 32, 256] and times == [2**e for e in row([1, 1], lambda r: r[-1] + r[-2], 8)] and times[7] == 2**21 == 2097152
    print('workshop of Chapter 6: all numbers are right')
