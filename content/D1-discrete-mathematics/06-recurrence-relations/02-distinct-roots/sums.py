"""The numbers of D1 6.2: paths with long stones in two colours, the powers that fit the rule, and their mixture."""
from fractions import Fraction


def paths(n):
    """All paths of n metres: s is a short stone, b and o are long stones in blue and orange."""
    if n < 0:
        return []
    if n == 0:
        return ['']
    return [w + 's' for w in paths(n - 1)] + [w + c for w in paths(n - 2) for c in 'bo']


A = [None, 1, 3]                      # A[n] is the number of paths of n metres
while len(A) < 33:
    A.append(A[-1] + 2 * A[-2])
B, C = Fraction(2, 3), Fraction(1, 3)  # how much of each power
TWOS = [2**n for n in range(33)]
ONES = [(-1)**n for n in range(33)]


def fits(row, one=1, two=2):
    """Does the row keep the rule: each number is one times the number before it and two times the number before that?"""
    return all(row[i] == one * row[i - 1] + two * row[i - 2] for i in range(2, len(row)))


if __name__ == '__main__':
    assert A[1:11] == [1, 3, 5, 11, 21, 43, 85, 171, 341, 683]
    assert all(len(set(paths(n))) == A[n] for n in range(1, 13))
    assert [A[n + 1] - 2 * A[n] for n in range(1, 10)] == [1, -1] * 4 + [1]
    assert fits(TWOS) and fits(ONES) and fits(A[1:]) and [r for r in range(-50, 51) if r * r == r + 2] == [-1, 2]
    assert not fits([3**n for n in range(5)]) and not fits(list(range(1, 6)))
    assert fits([5 * x for x in TWOS]) and [x + y for x, y in zip(TWOS[1:5], ONES[1:5], strict=True)] == [1, 5, 7, 17] and 7 == 5 + 2 * 1
    assert 2 * B - C == 1 and 4 * B + C == 3
    assert all(B * 2**n + C * (-1)**n == A[n] == (2**(n + 1) + (-1)**n) // 3 == round(Fraction(2**(n + 1), 3)) for n in range(1, 33))
    assert [str(B * 2**n) for n in range(1, 6)] == ['4/3', '8/3', '16/3', '32/3', '64/3']
    assert 2**10 == 1024 and 2**20 == 1048576 and 2**21 == 2097152 and A[20] == 2097153 // 3 == 699051
    # Squares: two rows that keep the rule, and their sum does not.
    assert [2, 4, 16][2] == 4**2 and [3, 9, 81][2] == 9**2 and (4 + 9)**2 == 169 != 16 + 81 == 97
    # Puzzles: 5a - 6b with the roots 2 and 3, and the row that runs in a circle.
    row = [1, 5]
    while len(row) < 8:
        row.append(5 * row[-1] - 6 * row[-2])
    assert row[:4] == [1, 5, 19, 65] and all(3**(n + 1) - 2**(n + 1) == row[n] for n in range(8))
    ring = [1, 1]
    while len(ring) < 14:
        ring.append(ring[-1] - ring[-2])
    assert ring[:8] == [1, 1, 0, -1, -1, 0, 1, 1] and ring[:7] == ring[6:13]
    assert all(r * r != r - 1 for r in range(-50, 51))
    print('6.2: all numbers are right')
