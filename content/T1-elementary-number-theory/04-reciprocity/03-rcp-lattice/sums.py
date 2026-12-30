"""T1 4.3: the field between the hills. A tree stands at each pair of whole numbers, and a rope divides them."""
from math import gcd, sqrt


def primes(bound):
    return [p for p in range(2, bound) if all(p % d for d in range(2, int(p ** .5) + 1))]


def sign(a, p):
    return 0 if a % p == 0 else 1 if a % p in {x * x % p for x in range(1, p)} else -1


def strokes(a, n):
    """The strokes of the bell for steps of a on a dial with n marks, walk by walk."""
    return [a * k // n for k in range(1, (n - 1) // 2 + 1)]


def field(p, q):
    """The trees of the field for the dials p (columns) and q (rows): below, on and above the rope from the corner towards (p, q)."""
    trees = [(x, y) for x in range(1, (p - 1) // 2 + 1) for y in range(1, (q - 1) // 2 + 1)]
    return [t for t in trees if q * t[0] > p * t[1]], [t for t in trees if q * t[0] == p * t[1]], [t for t in trees if q * t[0] < p * t[1]]


HERS, ROPE, HIS = field(11, 7)
PAIRS = [(11, 7), (3, 7), (7, 5), (11, 5), (13, 7)]
ROWS = [(p, q, (p - 1) // 2, (q - 1) // 2, sum(strokes(q, p)), sum(strokes(p, q)), sign(q, p), sign(p, q)) for p, q in PAIRS]

if __name__ == '__main__':
    assert strokes(7, 11) == [0, 1, 1, 2, 3] and strokes(11, 7) == [1, 3, 4] and (len(HERS), len(ROPE), len(HIS)) == (7, 0, 8)
    near = min(((abs(7 * x - 11 * y), x, y) for x, y in HERS + HIS))
    assert near == (1, 3, 2) and 7 * 3 == 21 and 11 * 2 == 22 and 15 < 200 * 1 / sqrt(7 ** 2 + 11 ** 2) < 15.5
    assert ROWS == [(11, 7, 5, 3, 7, 8, -1, 1), (3, 7, 1, 3, 2, 1, 1, -1), (7, 5, 3, 2, 3, 3, -1, -1), (11, 5, 5, 2, 4, 6, 1, 1), (13, 7, 6, 3, 9, 9, -1, -1)]
    assert strokes(15, 9) == [1, 3, 5, 6] and strokes(9, 15) == [0, 1, 1, 2, 3, 3, 4] and 15 + 14 == 29 and 4 * 7 == 28
    assert [len(x) for x in field(15, 9)] == [13, 1, 14] and field(15, 9)[1] == [(5, 3)] and 9 * 5 == 15 * 3 == 45
    assert sum(strokes(9, 11)) + sum(strokes(11, 9)) == 20 == 5 * 4
    for p in range(3, 60, 2):
        for q in range(3, 60, 2):
            if gcd(p, q) == 1:
                below, on, above = field(p, q)
                assert not on and len(below) == sum(strokes(q, p)) and len(above) == sum(strokes(p, q)) and len(below) + len(above) == (p - 1) * (q - 1) // 4
                assert ((p - 1) * (q - 1) // 4 % 2 == 1) == (p % 4 == q % 4 == 3)
                if p in primes(60) and q in primes(60):
                    assert sign(q, p) == (-1) ** len(below) and sign(p, q) == (-1) ** len(above)
    # the questions at the end
    assert [len(x) for x in field(5, 3)] == [1, 0, 1] and sign(3, 5) == sign(5, 3) == -1
    assert [len(x) for x in field(15, 5)][1] == 2 and field(15, 5)[1] == [(3, 1), (6, 2)]
    print('ok')
