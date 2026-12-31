"""The numbers of D1 6.1: paths of short and long stones, the tower of discs, and the pieces of a yard."""
from fractions import Fraction
from itertools import combinations, product


def paths(n):
    """All paths of n metres, read from the gate, as tuples of the lengths 1 and 2."""
    if n < 0:
        return []
    if n == 0:
        return [()]
    return [w + (1,) for w in paths(n - 1)] + [w + (2,) for w in paths(n - 2)]


def row(first, second, count):
    """The row that starts with two numbers and then always adds the two before."""
    out = [first, second]
    while len(out) < count:
        out.append(out[-1] + out[-2])
    return out[:count]


P = [None] + row(1, 2, 10)      # P[n] is the number of paths of n metres
TOWER = [None, 1]               # TOWER[n] is the number of moves for n discs
while len(TOWER) < 11:
    TOWER.append(2 * TOWER[-1] + 1)
PIECES = [1]                    # PIECES[n] is the number of pieces after n lines
while len(PIECES) < 11:
    PIECES.append(PIECES[-1] + len(PIECES))


def fewest_moves(n):
    """The smallest number of moves for n discs from post 0 to post 2, by trying all positions."""
    start, goal, seen, front, moves = (0,) * n, (2,) * n, {(0,) * n}, [(0,) * n], 0
    while goal not in seen:
        moves, new = moves + 1, []
        for place in front:
            for disc in range(n):
                if any(place[small] == place[disc] for small in range(disc)):
                    continue
                for post in range(3):
                    if post != place[disc] and all(place[small] != post for small in range(disc)):
                        after = place[:disc] + (post,) + place[disc + 1:]
                        if after not in seen:
                            seen.add(after)
                            new.append(after)
        front = new
    assert start in seen
    return moves


def cut(lines):
    """The number of pieces of the plane for lines y = a x + b, counted from the corners: 1 + lines + (lines through a corner - 1) for each corner."""
    corners = {}
    for (i, (a, b)), (j, (c, d)) in combinations(list(enumerate(lines)), 2):
        if a != c:
            x = Fraction(d - b, a - c)
            corners.setdefault((x, a * x + b), set()).update((i, j))
    return 1 + len(lines) + sum(len(through) - 1 for through in corners.values())


if __name__ == '__main__':
    assert P[1:] == [1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
    for n in range(1, 11):
        brute = [w for k in range(1, n + 1) for w in product((1, 2), repeat=k) if sum(w) == n]
        assert len(brute) == len(set(brute)) == P[n] and set(brute) == set(paths(n))
    assert sum(w[-1] == 1 for w in paths(5)) == 5 and sum(w[-1] == 2 for w in paths(5)) == 3
    assert row(1, 3, 5) == [1, 3, 4, 7, 11]
    assert TOWER[1:6] == [1, 3, 7, 15, 31] and all(TOWER[n] == 2**n - 1 for n in range(1, 11))
    assert all(fewest_moves(n) == TOWER[n] for n in range(1, 7))
    assert PIECES[:5] == [1, 2, 4, 7, 11] and all(PIECES[n] == 1 + n * (n + 1) // 2 for n in range(11)) and PIECES[10] == 56
    good = [(0, 0), (1, 1), (2, -3), (-1, 5), (-3, 2)]
    assert [cut(good[:n]) for n in range(6)] == PIECES[:6]
    assert cut([(0, 0), (1, 0), (2, 0)]) == 6 == cut([(0, 0), (0, 1), (1, 0)])
    three = [w for k in range(1, 5) for w in product((1, 2, 3), repeat=k) if sum(w) == 4]
    assert len(three) == 7 == 4 + 2 + 1
    calm = [w for w in paths(4) if (2, 2) not in zip(w, w[1:], strict=False)]
    assert len(calm) == 4 == 3 + 1 and len([w for w in paths(5) if (2, 2) not in zip(w, w[1:], strict=False)]) == 6 == 4 + 2
    print('6.1: all numbers are right')
