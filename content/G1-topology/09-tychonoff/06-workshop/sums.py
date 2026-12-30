"""The numbers of the last evening in the palace: rugs for the sleeper, a strip of paper in thirds, cups with a dead end, and the puzzles."""
from fractions import Fraction as Q
from itertools import combinations, product

DOORS = 8


def rugs_needed(read):
    """The first-lamp rugs that stay when the sleeper's rug asks only at the doors in `read`."""
    spots = max(read, default=0) + 2
    bare = [a for a in product((0, 1), repeat=spots) if any(a[d - 1] for d in read)]
    return sorted({a.index(1) + 1 for a in bare})


def right(row):
    """The rules of the cups: never two full cups side by side, never three empty ones side by side, cups 5 and 6 empty."""
    a = ''.join(map(str, row))
    return '11' not in a and '000' not in a and all(row[k - 1] == 0 for k in (5, 6) if k <= len(row))


def rows(n):
    return [a for a in product((0, 1), repeat=n) if right(a)]


def alive(row, far=16):
    """Is there a right row of length `far` that begins with `row`? Beyond cup 6 no row dies, so this is the same as for ever."""
    todo = [tuple(row)]
    while todo:
        a = todo.pop()
        if len(a) == far:
            return True
        todo += [a + (v,) for v in (0, 1) if right(a + (v,))]
    return False


def piece(lines, length=Q(27)):
    """The piece of the strip for the lamps in `lines`: 0 keeps the left third, 1 keeps the right third."""
    a, b = Q(0), Q(length)
    for lamp in lines:
        third = (b - a) / 3
        a, b = (b - third, b) if lamp else (a, a + third)
    return a, b


if __name__ == '__main__':
    # experiment 1: only the last door that is read counts
    for read, many in (({1, 2, 3, 4}, 5), ({4}, 5), ({1, 2, 3}, 4), ({8}, 9), ({1, 3, 7}, 8), (set(), 1), ({2, 6}, 7)):
        assert len(rugs_needed(read)) + 1 == many and rugs_needed(read) == list(range(1, max(read, default=0) + 1))
    assert all((len(rugs_needed(d)) + 1 == 9) == (8 in d) for d in combinations(range(1, 9), 3))  # any three doors with door 8 are the dearest
    # experiment 2: the strip of 27 centimetres
    assert piece([0]) == (0, 9) and piece([1]) == (18, 27) and piece([0, 1]) == (6, 9) and piece([0, 1, 1]) == (8, 9) and piece([0, 1, 0]) == (6, 7)
    assert piece([1, 0]) == (18, 21) and piece([1, 0, 1]) == (20, 21) and piece([1, 1, 0]) == (24, 25)
    assert piece([0, 1, 0] + [1] * 20)[1] == 7 and piece([0] + [1] * 20)[1] == 9 and piece([1] + [0] * 20)[0] == 18
    assert all(not a <= 10 <= b for a, b in (piece(p) for p in product((0, 1), repeat=1)))
    # experiment 3: the cups
    assert [len(rows(n)) for n in range(1, 9)] == [2, 3, 4, 5, 4, 2, 2, 2]
    assert [''.join(map(str, a)) for a in rows(7)] == ['0101001', '1001001']
    assert [''.join(map(str, a)) for a in rows(4) if not alive(a)] == ['0010', '0100', '1010']
    assert all(alive(a) == (len(rows(7)) > 0 and any(b[:len(a)] == a for b in rows(7))) for n in range(1, 8) for a in rows(n))
    assert all(right((0, 1, 0, 1, 0, 0) + (1, 0) * n) for n in range(1, 9))
    # puzzles
    assert 2 ** 3 == 8 and 2 ** 8 == 256
    for n in (1, 2, 10, 1000):  # the slow guest is at t/n behind door n, the district allows less than 1/n^2
        assert not Q(1, n) / n < Q(1, n * n)
    assert all(2 ** 10 % 2 ** k == 0 for k in range(1, 11)) and 27720 % 11 == 0 and all(27720 % k == 0 for k in range(1, 13))
