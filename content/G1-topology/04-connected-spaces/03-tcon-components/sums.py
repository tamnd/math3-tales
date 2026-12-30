"""The islands, the ribbon and the fence of 4.3, counted by a program."""
from fractions import Fraction as F

ISLANDS = 'ABCDE'
HILLTOPS = {'A': 2, 'B': 1, 'C': 1, 'D': 2, 'E': 1}
BRIDGES = [('A', 'B'), ('B', 'C'), ('A', 'C'), ('D', 'E'), ('C', 'D')]
STEPS = (0, 1, 2, 3, 5, 10)  # the rows of the table of the ribbon


def pieces(bridges):
    """The islands that hang together: begin with one island and add all that a bridge joins to it."""
    left, found = set(ISLANDS), []
    while left:
        piece = {min(left)}
        while more := {y for a, b in bridges for x, y in ((a, b), (b, a)) if x in piece} - piece:
            piece |= more
        left -= piece
        found.append(piece)
    return found


def ribbon(n):
    """The pieces that are left after n rounds of cutting, each with its two ends."""
    todo = [(F(0), F(1))]
    for _ in range(n):
        todo = [half for a, b in todo for half in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))]
    return todo


def address(x, n):
    """The first n letters of the address of x: left third or right third. None if x was cut out."""
    word = ''
    for _ in range(n):
        if x <= F(1, 3):
            word, x = word + 'L', 3 * x
        elif x >= F(2, 3):
            word, x = word + 'R', 3 * x - 2
        else:
            return None
    return word


def components(points, opens):
    """Components of a finite space. The largest connected set that contains x."""
    def connected(a):
        traces = [a & o for o in opens]
        return not any(t and t != a and a - t in traces for t in traces)

    sets = [frozenset(p for i, p in enumerate(sorted(points)) if k >> i & 1) for k in range(1, 2 ** len(points))]
    return {max((s for s in sets if x in s and connected(s)), key=len) for x in points}


if __name__ == '__main__':
    assert sum(HILLTOPS.values()) == 7
    assert [len(pieces(BRIDGES[:n])) for n in range(6)] == [5, 4, 3, 3, 2, 1]
    for n in range(8):
        left = ribbon(n)
        assert len(left) == 2 ** n and all(b - a == F(1, 3 ** n) for a, b in left) and sum(b - a for a, b in left) == F(2, 3) ** n
    assert [round(float(F(2, 3) ** n), 3) for n in STEPS] == [1, .667, .444, .296, .132, .017]
    assert 2 ** 10 == 1024 and 3 ** 10 == 59049 and 3 ** 5 == 243
    # the quarter is never cut out, and it is no end of a piece: the ends have denominators 1, 3, 9, 27 and so on
    assert address(F(1, 4), 12) == 'LR' * 6 and address(F(1, 2), 1) is None
    assert 3 * F(1, 4) == F(3, 4) and 3 * F(3, 4) - 2 == F(1, 4)
    assert all(3 ** 8 % e.denominator == 0 for piece in ribbon(8) for e in piece)
    assert address(F(1, 3), 5) == 'LRRRR' and address(F(2, 3), 5) == 'RLLLL'
    # no grain is alone: in each piece the two ends survive, and they are as near as one likes
    assert all(address(a, 12) and address(b, 12) for a, b in ribbon(6))
    # the country with three rooms from 4.1
    opens = [frozenset(o) for o in ((), (1,), (3,), (1, 2), (1, 3), (1, 2, 3))]
    assert components({1, 2, 3}, opens) == {frozenset({1, 2}), frozenset({3})}
    # Answer 3: the points 0, 1, 1/2, 1/3 and so on; only 0 is not alone
    assert min(abs(F(1, n) - F(1, m)) for n in (4,) for m in range(1, 50) if m != 4) == F(1, 20)
    # Components are closed, and in a compact Hausdorff space components and quasi-components agree: handbook 4.3.
    print('ok')
