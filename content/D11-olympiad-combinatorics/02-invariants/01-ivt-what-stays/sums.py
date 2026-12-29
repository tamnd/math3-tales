"""The numbers of D11 2.1: the slate from 1 to 10, the games of Oliver, the sugar, and the four slates of the play."""
from collections import Counter


def step(row, a, b):
    rest = Counter(row)
    assert all(rest[x] >= n for x, n in Counter((a, b)).items())
    rest = rest-Counter((a, b))
    return sorted([*rest.elements(), abs(a-b)])


def play(row, moves):
    seen = [sorted(row)]
    for a, b in moves: seen.append(step(seen[-1], a, b))
    return seen


def ends(row):
    """All numbers that can be left at the end."""
    now = {tuple(sorted(row))}
    while len(next(iter(now))) > 1:
        now = {tuple(step(r, r[i], r[j])) for r in now for i in range(len(r)) for j in range(i)}
    return sorted(r[0] for r in now)


TEN = range(1, 11)
OTHERS = [(1, 2), (4, 5), (6, 7), (8, 9), (1, 1), (1, 1), (0, 0)]
assert play(TEN, [(10, 3), *OTHERS, (7, 0)])[-1] == [7]
assert play(TEN, [(10, 1), (2, 3), *OTHERS[1:], (9, 0)])[-1] == [9]
# The third game keeps 10 - 2 = 8. It ends with 8 and 1.
THIRD = play(TEN, [(10, 2), (4, 5), (6, 7), (8, 9), (1, 3), (1, 1), (2, 1), (1, 0), (8, 1)])
SUMS = [sum(r) for r in THIRD]
assert THIRD[4] == [1, 1, 1, 1, 3, 8] and THIRD[5] == [1, 1, 1, 2, 8] and THIRD[-2] == [1, 8] and THIRD[-1] == [7]
assert SUMS == [55, 51, 43, 31, 15, 13, 11, 9, 9, 7] and all((a-b) % 2 == 0 for a, b in zip(SUMS, SUMS[1:], strict=False))
# With 9 - 1 instead there can be a three beside the eight.
assert play(TEN, [(9, 1), (10, 6), (2, 3), (4, 5), (7, 8), (4, 1), (1, 1), (3, 0)])[-1] == [3, 8]
assert sum(TEN) == 55 and 55-8 == 47 == 2*23+1

if __name__ == '__main__':
    assert ends(range(1, 7)) == [1, 3, 5] and ends(range(1, 8)) == [0, 2, 4, 6] and ends(range(1, 9)) == [0, 2, 4, 6, 8]
    # Each odd number up to 9 can be left from 1 to 10.
    four = [(1, 1), (1, 1), (0, 0)]
    assert play(TEN, [(10, 5), (1, 2), (3, 4), (6, 7), (8, 9), *four, (5, 0)])[-1] == [5]
    assert play(TEN, [(10, 7), (1, 2), (3, 4), (5, 6), (8, 9), *four, (3, 0)])[-1] == [3]
    assert play(TEN, [(10, 9), (1, 2), (3, 4), (5, 6), (7, 8), *four, (1, 0)])[-1] == [1]
    # Puzzle 2: from 1 to 12 an eight can be left.
    assert sum(range(1, 13)) == 78
    assert play(range(1, 13), [(12, 4), (1, 3), (2, 5), (6, 7), (8, 9), (10, 11), (3, 2), *four, (8, 0)])[-1] == [8]
    # The rule of the secret, for all pairs up to 20.
    assert all((a+b)-abs(a-b) == 2*min(a, b) and abs(a-b) <= max(a, b) for a in range(21) for b in range(21))
