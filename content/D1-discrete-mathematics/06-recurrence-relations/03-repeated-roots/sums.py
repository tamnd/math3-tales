"""The numbers of D1 6.3: all paths with stones of any length, all their stones, and the double root 2."""
from fractions import Fraction


def boards(n):
    """All paths of n metres with stones of 1, 2, 3, ... metres, in the order of the last stone."""
    if n == 0:
        return [()]
    return [w + (last,) for last in range(1, n + 1) for w in boards(n - last)]


def children(path):
    """The two paths of one metre more: a new stone of one metre, or the last stone one metre longer."""
    return [path + (1,), path[:-1] + (path[-1] + 1,)]


S = [None, 1, 3]                       # S[n]: the stones in all paths of n metres together
while len(S) < 13:
    S.append(4 * S[-1] - 4 * S[-2])
SHARES = [None] + [Fraction(S[n], 2**n) for n in range(1, 13)]


def near(n):
    """Two roots close together, 2 and 2.1: the difference of the powers, divided by the distance."""
    return (Fraction(21, 10)**n - 2**n) / Fraction(1, 10)


if __name__ == '__main__':
    assert S[1:7] == [1, 3, 8, 20, 48, 112] and S[10] == 2816 == 11 * 2**8
    for n in range(1, 11):
        all_paths = boards(n)
        assert len(set(all_paths)) == len(all_paths) == 2**(n - 1) and sum(map(len, all_paths)) == S[n]
        assert Fraction(S[n], 2**(n - 1)) == Fraction(n + 1, 2) and S[n] * 4 == (n + 1) * 2**n
        if n < 10:
            made = [c for p in all_paths for c in children(p)]
            assert sorted(made) == sorted(boards(n + 1)) and S[n + 1] == 2 * S[n] + 2**(n - 1)
    assert [str(x) for x in SHARES[1:7]] == ['1/2', '3/4', '1', '5/4', '3/2', '7/4']
    # One amount of 2**n cannot give 1 and 3.
    assert Fraction(1, 2) != Fraction(3, 4) and 4 * Fraction(1, 2) == 2
    # n * 2**n keeps the rule of the double root, and not the rule of 6.2.
    row = [n * 2**n for n in range(1, 9)]
    assert row[:4] == [2, 8, 24, 64] and all(row[i] == 4 * row[i - 1] - 4 * row[i - 2] for i in range(2, 8))
    assert row[2] == 24 and row[1] + 2 * row[0] == 12
    assert [float(near(n)) for n in range(1, 5)] == [1, 4.1, 12.61, 34.481] and [n * 2**(n - 1) for n in range(1, 5)] == [1, 4, 12, 32]
    assert Fraction(1, 4) * (1 + 1) * 2 == 1 and Fraction(1, 4) * 3 * 4 == 3
    # Puzzles: 6a - 9b from 3 and 18; root 1 twice; root 2 three times.
    three = [3, 18]
    while len(three) < 8:
        three.append(6 * three[-1] - 9 * three[-2])
    assert three[:3] == [3, 18, 81] and three == [n * 3**n for n in range(1, 9)]
    steps = [5, 8]
    while len(steps) < 6:
        steps.append(2 * steps[-1] - steps[-2])
    assert steps == [5, 8, 11, 14, 17, 20]
    square = [n * n * 2**n for n in range(1, 10)]
    assert all(square[i] == 6 * square[i - 1] - 12 * square[i - 2] + 8 * square[i - 3] for i in range(3, 9))
    print('6.3: all numbers are right')
