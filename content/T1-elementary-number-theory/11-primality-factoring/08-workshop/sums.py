"""The numbers of the workshop of T1 Chapter 11: folded strips, 91 beans, walks over cups, the puzzles and the slip for the next door."""
from math import gcd, isqrt

VISITORS = (2047, 1729, 577, 1105)
ASK = (2, 3, 5)


def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def strip(n, a):
    """The exponents and the remainders from the odd part of n - 1 up to n - 1."""
    d = n - 1
    while d % 2 == 0:
        d //= 2
    out = []
    while d < n:
        out.append((d, pow(a, d, n)))
        d *= 2
    return out


def passes(n, a):
    row = [r for _, r in strip(n, a)]
    return row[0] == 1 or n - 1 in row[:-1]


def tiles(n):
    """The first square above n that is too large by a square."""
    x = isqrt(n - 1) + 1
    while isqrt(x * x - n) ** 2 != x * x - n:
        x += 1
    return x, isqrt(x * x - n)


def walk(n, k):
    """The places of the walk 'times k' from 1, until a place comes again."""
    seen, x = [], 1
    while x not in seen:
        seen.append(x)
        x = x * k % n
    return seen


SLIP = [(n, pow(2, n, n)) for n in range(3, 36, 2)]

if __name__ == '__main__':
    assert [n for n in VISITORS if prime(n)] == [577]
    assert all(strip(n, 2)[-1][1] == 1 for n in VISITORS)
    assert [r for _, r in strip(2047, 2)] == [1, 1] and [r for _, r in strip(2047, 3)] == [1565, 1013]
    assert [r for _, r in strip(1729, 2)][:4] == [645, 1065, 1, 1] and strip(1729, 2)[0][0] == 27
    assert [r for _, r in strip(1105, 2)] == [967, 259, 781, 1, 1]
    assert [r for _, r in strip(577, 2)] == [512, 186, 553, 576, 1, 1, 1]
    assert [r for _, r in strip(577, 3)][3] == 576 and [r for _, r in strip(577, 5)][5] == 576
    assert {n: passes(n, 2) for n in VISITORS} == {2047: True, 1729: False, 577: True, 1105: False}
    assert not any(passes(n, a) for n in (2047, 1729, 1105) for a in (3, 5)) and passes(577, 3) and passes(577, 5)
    assert strip(1729, 3)[-1][1] == 1 == strip(1105, 3)[-1][1] and strip(1105, 5)[-1][1] != 1 == strip(1729, 5)[-1][1]
    assert [r for _, r in strip(1105, 3)] == [1093, 144, 846, 781, 1] and [r for _, r in strip(1729, 3)][:2] == [664, 1] and strip(577, 3)[0][1] == 65
    assert gcd(1064, 1729) == 133 and 133 * 13 == 1729 and gcd(780, 1105) == 65 and 65 * 17 == 1105
    assert not any(passes(n, 3) for n in range(9, 5000, 2) if not prime(n) and passes(n, 2))

    assert tiles(91) == (10, 3) and tiles(77) == (9, 2) and tiles(119) == (12, 5) and tiles(97) == (49, 48)
    assert 10 * 7 + 3 * 7 == 7 * 13 == 91 and 7 * 11 == 77 and 7 * 17 == 119
    for n in range(3, 400, 2):
        x, y = tiles(n)
        assert ((n + 1) // 2) ** 2 - ((n - 1) // 2) ** 2 == n and (x - y == 1) == prime(n)
        assert all(2 * x <= a + n // a for a in range(3, isqrt(n) + 1, 2) if n % a == 0)

    assert {k: len(walk(7, k)) for k in range(2, 7)} == {2: 3, 3: 6, 4: 3, 5: 6, 6: 2}
    assert walk(7, 3) == [1, 3, 2, 6, 4, 5] and walk(9, 2) == [1, 2, 4, 8, 7, 5] and walk(9, 3) == [1, 3, 0]
    assert max(len([x for x in walk(9, k) if x]) for k in range(1, 9)) == 6
    assert len(walk(11, 2)) == 10 and pow(2, 5, 11) == 10 and pow(2, 2, 11) == 4
    for n in range(3, 120):
        assert any(len(walk(n, k)) == n - 1 and k * walk(n, k)[-1] % n == 1 for k in range(2, n)) == prime(n)

    # 97 beans: with three rows or more the square is at most 17 by 17
    assert 97 // 3 == 32 and (3 + 32) // 2 == 17 and [x * x - 97 for x in range(10, 18)] == [3, 24, 47, 72, 99, 128, 159, 192]
    assert all(isqrt(x * x - 97) ** 2 != x * x - 97 for x in range(10, 18)) and 49 ** 2 == 2401
    assert 1104 == 16 * 69 and strip(1105, 2)[0][0] == 69 and 2 ** 10 == 1024 == 93 * 11 + 1
    assert [r for _, r in strip(1729, 2)] == [645, 1065, 1, 1, 1, 1, 1] and [r for _, r in strip(1729, 3)] == [664, 1, 1, 1, 1, 1, 1]
    assert [r for _, r in strip(577, 3)] == [65, 186, 553, 576, 1, 1, 1]

    # the puzzles
    assert bin(100) == '0b1100100' and 64 + 32 + 4 == 100 and pow(3, 100, 101) == 1
    assert pow(4, 14, 15) == 1 and pow(2, 14, 15) == 4 and 2 ** 14 == 16384 == 1092 * 15 + 4
    assert pow(2, 90, 91) == 64 and pow(90, 90, 91) == 1 and pow(1, 90, 91) == 1
    assert 4 ** 10 == 1048576 and 4 ** 9 < 10 ** 6
    assert walk(13, 2) == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7] and pow(2, 6, 13) == 12 and pow(2, 4, 13) == 3 and pow(2, 12, 13) == 1
    assert tiles(8633) == (93, 4) and 89 * 97 == 8633 and 93 ** 2 == 8649
    assert 97 * 101 == 9797 and gcd(8633, 9797) == 97
    assert 9797 - 8633 == 1164 and 8633 == 7 * 1164 + 485 and 1164 == 2 * 485 + 194 and 485 == 2 * 194 + 97 and 194 == 2 * 97
    assert pow(2, 3, 15) == 8 and pow(8, 3, 15) == 2 and 3 * 3 % 8 == 1
    assert all(e * e % 8 == 1 for e in range(1, 8, 2))
    assert pow(4, 7, 33) == 16 and pow(16, 3, 33) == 4 and 16 ** 3 == 4096 == 124 * 33 + 4 and 4 ** 5 == 1024 == 31 * 33 + 1
    assert all(pow(pow(m, 7, 33), 3, 33) == m for m in range(33)) and pow(5, 3, 33) != 16

    # the next door
    assert SLIP[:7] == [(3, 2), (5, 2), (7, 2), (9, 8), (11, 2), (13, 2), (15, 8)]
    assert all(r == 2 for n, r in SLIP if prime(n)) and all(r != 1 for _, r in SLIP)
    assert all(pow(2, n, n) != 1 for n in range(2, 5000))
    print('T1 11 workshop: all numbers are right')
