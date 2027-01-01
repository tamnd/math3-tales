"""The numbers of D11 2.2: cups that are turned two at a time, or three at a time. True is an upright cup."""
from itertools import combinations

N = 7
OLIVER = [(1, 2), (3, 4), (5, 6), (7, 6), (6, 2)]  # the cups that Oliver turns, from the left
TRICK = [(2, 3), (4, 5), (6, 7)]  # cup 1 stands upright at the start
THREE7 = [(1, 2, 3), (1, 4, 5), (1, 6, 7)]
THREE8 = [(1, 2, 3), (1, 2, 4), (1, 2, 5), (6, 7, 8)]
SHAKES = [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C')]  # of five guests A to E


def play(n, moves, up=()):
    """All rows of a game. up are the cups that stand upright at the start."""
    rows = [tuple(c in up for c in range(1, n + 1))]
    for move in moves:
        rows.append(tuple(v != (c in move) for c, v in enumerate(rows[-1], 1)))
    return rows


def reach(n, hands, start=None):
    """Each state that one can reach, with the least number of moves."""
    start = start or (False,) * n
    found, edge = {start: 0}, [start]
    while edge:
        new = []
        for state in edge:
            for move in combinations(range(n), hands):
                after = tuple(v != (c in move) for c, v in enumerate(state))
                if after not in found:
                    found[after] = found[state] + 1
                    new.append(after)
        edge = new
    return found


def odd_guests(shakes, guests='ABCDE'):
    count = {g: sum(g in pair for pair in shakes) for g in guests}
    return count, [g for g in guests if count[g] % 2]


if __name__ == '__main__':
    assert [sum(r) for r in play(N, OLIVER)] == [0, 2, 4, 6, 6, 6]
    assert [play(N, OLIVER)[k].index(False) + 1 for k in (3, 4, 5)] == [7, 6, 2]  # the one cup that is still down
    assert [sum(r) for r in play(N, TRICK, {1})] == [1, 3, 5, 7]
    for a in (False, True):  # the kinds of moves
        for b in (False, True):
            assert (not a) + (not b) - a - b == {0: 2, 1: 0, 2: -2}[a + b]
    two = reach(N, 2)
    assert len(two) == 64 == 2 ** 7 // 2 and {sum(s) for s in two} == {0, 2, 4, 6}
    assert len(reach(3, 2)) == 4 == len(reach(3, 2, (True, False, False)))
    for n in range(2, 11):
        best = reach(n, 2).get((True,) * n)
        assert best == (n // 2 if n % 2 == 0 else None)
    # three at a time
    assert all(play(7, THREE7)[-1]) and all(play(8, THREE8)[-1])
    assert [sum(r) for r in play(7, THREE7)] == [0, 3, 4, 7] and [sum(r) for r in play(8, THREE8)] == [0, 3, 2, 5, 8]
    least = {n: reach(n, 3).get((True,) * n) for n in range(3, 11)}
    assert least[7] == 3 and least[8] == 4 and least[4] == 4 and least[5] == 3 and least[9] == 3 and least[10] == 4 and least[6] == 2
    assert len(reach(7, 3)) == 128
    assert (True,) * 5 not in reach(5, 4) and reach(6, 4)[(True,) * 6] == 3
    # handshakes: for every set of handshakes of five guests the number of odd guests is even
    assert odd_guests(SHAKES) == ({'A': 3, 'B': 2, 'C': 2, 'D': 1, 'E': 0}, ['A', 'D'])
    pairs = list(combinations('ABCDE', 2))
    for k in range(len(pairs) + 1):
        assert all(len(odd_guests(some)[1]) % 2 == 0 for some in combinations(pairs, k))
    print('ok')
