"""The numbers of D11 3.3: pegs that jump over a line, and the weight of an endless army.

A hole is (column, row). The army stands in the rows 0, -1, -2 and so on, and the goal is (0, r).
"""
from math import isclose, sqrt

X = (sqrt(5) - 1) / 2
ROW2 = ([(0, 0), (1, 0), (2, 0), (0, -1)], [((0, -1), (0, 1)), ((2, 0), (0, 0)), ((0, 0), (0, 2))])
ROW3 = ([(-2, 0), (-1, 0), (0, 0), (1, 0), (2, 0), (-2, -1), (-1, -1), (0, -1)],
        [((-2, -1), (-2, 1)), ((-1, -1), (-1, 1)), ((-2, 1), (0, 1)), ((0, 0), (0, 2)), ((2, 0), (0, 0)), ((0, -1), (0, 1)), ((0, 1), (0, 3))])
ROW4 = ([(c, 0) for c in range(-4, 5)] + [(c, -1) for c in range(-1, 4)] + [(c, -2) for c in range(-1, 3)] + [(0, -3), (2, -3)],
        [((0, -1), (0, 1)), ((-2, 0), (0, 0)), ((-4, 0), (-2, 0)), ((-1, -2), (-1, 0)), ((0, -3), (0, -1)), ((0, 0), (0, 2)), ((-2, 0), (0, 0)),
         ((0, -1), (0, 1)), ((0, 1), (0, 3)), ((1, -1), (1, 1)), ((2, -1), (2, 1)), ((2, -3), (2, -1)), ((3, -1), (1, -1)), ((1, -2), (1, 0)),
         ((1, 0), (1, 2)), ((4, 0), (2, 0)), ((2, 0), (2, 2)), ((2, 2), (0, 2)), ((0, 2), (0, 4))])
NEEDED = {1: 2, 2: 4, 3: 8, 4: 20}


def jump(pegs, move):
    """One jump: along a row or a column, over a peg, into an empty hole. The peg in the middle goes."""
    (a, b), (c, d) = move
    mid = ((a + c) // 2, (b + d) // 2)
    assert abs(a - c) + abs(b - d) == 2 and 0 in (a - c, b - d)
    assert (a, b) in pegs and mid in pegs and (c, d) not in pegs, move
    return (pegs - {(a, b), mid}) | {(c, d)}


def positions(army):
    pegs, out = frozenset(army[0]), [frozenset(army[0])]
    for m in army[1]:
        pegs = jump(pegs, m)
        out.append(pegs)
    return out


def distance(hole, r):
    return abs(hole[0]) + abs(r - hole[1])


def weight(pegs, r, x=X):
    return sum(x ** distance(h, r) for h in pegs)


def army_weight(r, size=80):
    """The weight of a large square part of the endless army, with the goal in row r."""
    return sum(X ** (abs(c) + r + k) for c in range(-size, size + 1) for k in range(size))


WHOLE = {r: X ** (r - 5) for r in range(1, 6)}

if __name__ == '__main__':
    assert isclose(X + X * X, 1) and round(X, 3) == .618
    assert [round(X ** d, 3) for d in range(7)] == [1, .618, .382, .236, .146, .09, .056]
    assert .5 + .25 == .75 and isclose(.6 + .36, .96) and isclose(.62 + .62 ** 2, 1.0044)
    for army, r in ((ROW2, 2), (ROW3, 3), (ROW4, 4)):
        assert len(army[0]) == len(set(army[0])) == NEEDED[r] and all(y <= 0 for _, y in army[0])
        steps = positions(army)
        assert steps[-1] == {(0, r)} and len(army[1]) == NEEDED[r] - 1
        w = [weight(p, r) for p in steps]
        assert all(b <= a + 1e-12 for a, b in zip(w, w[1:], strict=False)) and isclose(w[-1], 1)
    # the three kinds of jumps, on all jumps near the goal
    kinds = set()
    for c in range(-6, 7):
        for y in range(-6, 12):
            for dc, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                a, m, b = (c, y), (c + dc, y + dy), (c + 2 * dc, y + 2 * dy)
                da, dm, db = (distance(h, 5) for h in (a, m, b))
                change = X ** db - X ** da - X ** dm
                if db < dm < da:
                    kinds.add('nearer')
                    assert abs(change) < 1e-12
                elif da < dm < db:
                    kinds.add('farther')
                    assert change < 0
                else:
                    kinds.add('across')
                    assert da == db == dm + 1 and isclose(change, -X ** dm)
    assert kinds == {'nearer', 'farther', 'across'}
    # a jump straight away from the goal keeps x³ of the weight of its two pegs, so about three quarters are lost
    for d in range(1, 6):
        assert isclose(X ** (d + 2) / (X ** d + X ** (d + 1)), X ** 3)
    assert round(X ** 3, 3) == .236
    # the endless sums
    assert isclose(sum(X ** d for d in range(2, 200)), 1)
    for n in range(2, 9):
        assert isclose(sum(X ** d for d in range(n, 200)), X ** (n - 2))
    assert isclose(X ** 3 + 2 * X ** 2, 1)
    for r in range(1, 6):
        assert isclose(army_weight(r), WHOLE[r], rel_tol=1e-9)
    assert [round(WHOLE[r], 3) for r in range(1, 6)] == [6.854, 4.236, 2.618, 1.618, 1]
    # backwards from one peg at the goal: how many pegs are the fewest for the rows 1, 2 and 3
    for r in (1, 2, 3):
        layer, n = {frozenset([(0, r)])}, 1
        while not any(all(y <= 0 for _, y in p) for p in layer):
            new = set()
            for p in layer:
                for c, y in p:
                    for dc, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        a, b = (c + dc, y + dy), (c + 2 * dc, y + 2 * dy)
                        # a peg that would have to start too far above the line cannot be part of a shortest way
                        if a not in p and b not in p and b[1] <= r:
                            new.add((p - {(c, y)}) | {a, b})
            layer, n = new, n + 1
        assert n == NEEDED[r], (r, n)
