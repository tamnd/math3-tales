"""The numbers of A1 7.6: the turf, the two gates and the chains of gates."""
from fractions import Fraction

A = [[2, 0], [0, 3]]
B = [[1, 1], [0, 2]]
MIRROR = [[-1, 0], [0, 1]]
SWAP = [[0, 1], [1, 0]]
NARROW = [[1, 0, 0], [0, 1, 0]]
WIDE = [[1, 0], [0, 1], [0, 0]]
HALL = 32


def times(m, n):
    return [[sum(a * b for a, b in zip(row, col, strict=True)) for col in zip(*n, strict=True)] for row in m]


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def scaled(m, s):
    return [[s * a for a in r] for r in m]


BA, AB = times(B, A), times(A, B)

if __name__ == '__main__':
    assert (det(A), det(B), BA, AB) == (6, 2, [[2, 3], [0, 6]], [[2, 2], [0, 6]])
    assert det(BA) == det(AB) == 12 != 6 + 2
    assert 12 - 8 == 4
    back = [[Fraction(1, 2), 0], [0, Fraction(1, 3)]]
    assert times(A, back) == [[1, 0], [0, 1]] and det(back) == Fraction(1, 6)
    # the number does not depend on the map: S, then A, then the way back of S
    S, home = [[3, 1], [1, 2]], [[Fraction(2, 5), Fraction(-1, 5)], [Fraction(-1, 5), Fraction(3, 5)]]
    assert times(S, home) == [[1, 0], [0, 1]]
    assert det(S) == 5 and det(times(home, times(A, S))) == 6
    assert det(MIRROR) == det(SWAP) == -1
    assert times(SWAP, MIRROR) == [[0, 1], [-1, 0]] and det(times(SWAP, MIRROR)) == 1
    # the garden of 7.1 goes through B, and the neighbour's map has the two directions exchanged
    garden = [[3, 1], [1, 2]]  # the sides are the columns
    assert times(B, garden) == [[4, 3], [2, 4]] and det(garden) == 3 * 2 - 1 * 1 == 5 and det(times(B, garden)) == 6 * 2 - 1 * 2 == 4 * 4 - 2 * 3 == 10
    assert times(SWAP, times(A, SWAP)) == [[3, 0], [0, 2]] and -1 * 6 * -1 == 6
    assert 2 ** 10 == 1024 == HALL ** 2 and 2 * 10 == 20
    assert 100 / HALL == 3.125
    # the third gate doubles one direction and makes a quarter turn
    third, power, sizes = [[0, -2], [1, 0]], [[1, 0], [0, 1]], []
    for _ in range(10):
        power = times(third, power)
        sizes.append(det(power))
    assert det(third) == 2 and power == [[-32, 0], [0, -32]] and (sizes[4], sizes[7], sizes[9]) == (32, 256, 1024)
    assert det(times(NARROW, WIDE)) == 1 and det(times(WIDE, NARROW)) == 0
    total = [[a + b for a, b in zip(r, q, strict=True)] for r, q in zip(A, B, strict=True)]
    assert total == [[3, 1], [0, 5]] and det(total) == 15
    # think about it: size 4 with determinants 3 and -2
    P = [[3, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    Q = [[-2, 5, 0, 1], [0, 1, 0, 0], [0, 0, 1, 7], [0, 0, 0, 1]]
    assert (det(P), det(Q), det(times(P, Q)), det(scaled(P, 2))) == (3, -2, -6, 48)
    turn = [[0, -1], [1, 0]]
    assert times(turn, turn) == [[-1, 0], [0, -1]]
    assert det([[-1, 0, 0], [0, -1, 0], [0, 0, -1]]) == -1
    print('all sums agree')
