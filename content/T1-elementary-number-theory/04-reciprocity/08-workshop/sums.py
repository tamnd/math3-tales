"""The workshop of T1 Chapter 4: beans below and above a thread, mud and bell on a plate, straws, and the puzzles."""
from cmath import exp, pi
from math import gcd, isqrt


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def squares(n):
    return {x * x % n for x in range(1, n) if gcd(x, n) == 1}


def field(p, q):
    """(p-1)/2 columns and (q-1)/2 rows, thread from (0, 0) to (p, q): beans below, on and above it."""
    d = [q * x - p * y for x in range(1, (p + 1) // 2) for y in range(1, (q + 1) // 2)]
    return sum(v > 0 for v in d), sum(v == 0 for v in d), sum(v < 0 for v in d)


def walks(a, p):
    """The (p-1)/2 walks with steps of a: (steps, taps of the spoon, stop)."""
    return [(k, k * a // p, k * a % p) for k in range(1, (p + 1) // 2)]


def mud(a, p):
    return sum(stop > p // 2 for _, _, stop in walks(a, p))


def taps(a, p):
    return sum(t for _, t, _ in walks(a, p))


def chord(p):
    z = exp(2j * pi / p)
    return sum((1 if a in squares(p) else -1) * z ** a for a in range(1, p))


FIELDS = [(p, q, *field(p, q)) for p, q in ((11, 7), (13, 7), (7, 3), (11, 9))]
PLATE = [(a, mud(a, 13), taps(a, 13), a in squares(13)) for a in range(2, 8)]

if __name__ == '__main__':
    assert FIELDS == [(11, 7, 7, 0, 8), (13, 7, 9, 0, 9), (7, 3, 1, 0, 2), (11, 9, 10, 0, 10)]
    assert field(15, 9) == (13, 1, 14) and 14 + 15 == 29 and 7 * 4 == 28
    odd = range(3, 16, 2)
    for p in odd:
        for q in odd:
            below, on, above = field(p, q)
            assert below + on + above == (p - 1) // 2 * ((q - 1) // 2) and on == (gcd(p, q) - 1) // 2
            assert taps(q, p) == below + on and taps(p, q) == above + on
            if prime(p) and prime(q) and p != q:
                assert (below % 2 == 0) == (q % p in squares(p)) and (above % 2 == 0) == (p % q in squares(q))
    assert max((p - 1) * (q - 1) // 4 for p in range(3, 16, 2) for q in range(3, 16, 2) if p != q) == 42 == 7 * 6
    assert 7 not in squares(11) and 11 % 7 in squares(7)
    assert walks(3, 13) == [(1, 0, 3), (2, 0, 6), (3, 0, 9), (4, 0, 12), (5, 1, 2), (6, 1, 5)]
    assert PLATE == [(2, 3, 0, False), (3, 2, 2, True), (4, 4, 3, True), (5, 3, 5, False), (6, 3, 6, False), (7, 3, 9, False)]
    assert all((mud(a, 13) % 2 == 0) == (a in squares(13)) for a in range(1, 13)) and 4 * 4 == 3 + 13
    assert all((taps(a, 13) % 2 == 0) == (a in squares(13)) for a in range(1, 13, 2))
    assert abs(chord(5) - 5 ** .5) < 1e-9 and round(10 * abs(chord(5)), 1) == 22.4
    assert abs(chord(3) - 1j * 3 ** .5) < 1e-9 and round(10 * abs(chord(3)), 1) == 17.3
    assert round(10 * 7 ** .5, 1) == 26.5 and abs(chord(7) - 1j * 7 ** .5) < 1e-9
    assert all((mud(a, 13) + taps(a, 13)) % 2 == 1 for a in range(2, 13, 2))
    # the puzzles
    assert prime(1009) and 1009 % 5 == 4 and 5 in squares(1009) and prime(1019) and (1009 % 4, 1019 % 4) == (1, 3)
    assert round(1009 ** .5, 2) == 31.76 and round(1019 ** .5, 2) == 31.92
    pairs = [(p, q) for p in range(3, 30) for q in range(p + 1, 30) if prime(p) and prime(q) and (p - 1) * (q - 1) == 48]
    assert pairs == [(5, 13)] and 13 % 5 == 3 and 3 not in squares(5) and 5 not in squares(13)
    assert field(35, 21)[1] == 3 and [(x, y) for x in range(1, 18) for y in range(1, 11) if 21 * x == 35 * y] == [(5, 3), (10, 6), (15, 9)]
    assert 10 == 13 - 3 and 10 in squares(13) and 6 * 6 % 13 == 10
    assert 91 == 7 * 13 and 91 % 8 == 3 and pow(2, 12, 91) == 1 and pow(2, 45, 91) == 2 ** 9 % 91 == 57 and 4096 == 45 * 91 + 1
    assert [p for p in range(2, 41) if prime(p) and p % 12 == 1] == [13, 37]
    assert [p for p in range(2, 41) if prime(p) and (p == 2 or p % 4 == 1) and p % 3 == 2] == [2, 5, 17, 29]
    least = {p: min(set(range(1, p)) - squares(p)) for p in range(3, 2000) if prime(p)}
    assert (least[7], least[23], least[71], least[311]) == (3, 5, 7, 11) and all(prime(v) for v in least.values())
    print('ok')
