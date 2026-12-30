"""T1 4.1: the numbers of the two hills, of the coloured table and of the staircase from 219 down."""


def primes(bound):
    return [p for p in range(2, bound) if all(p % d for d in range(2, int(p ** .5) + 1))]


def squares(p):
    return sorted({x * x % p for x in range(1, p)} - {0})


def sign(a, p):
    """The Legendre symbol, found by a search through all squares."""
    return 0 if a % p == 0 else 1 if a % p in squares(p) else -1


ODD = primes(50)[1:]
TABLE = {(p, q): sign(p, q) for p in ODD for q in ODD if p != q}  # (p, q): is p a square for q
OPPOSITE = {(p, q) for (p, q), s in TABLE.items() if s != TABLE[q, p]}
CLOCK = {p: sign(3, p) for p in primes(100) if p > 3}
SMALL = [3, 5, 7, 11, 13, 17]
TWO, MINUS = {p: sign(2, p) for p in SMALL}, {p: sign(-1, p) for p in SMALL}

if __name__ == '__main__':
    assert squares(7) == [1, 2, 4] and squares(11) == [1, 3, 4, 5, 9] and 11 % 7 == 4
    assert (sign(7, 11), sign(11, 7)) == (-1, 1)
    assert sign(5, 41) == sign(41, 5) == 1 and 13 ** 2 == 5 + 4 * 41 and 41 % 5 == 1
    assert len(ODD) == 14 and len(OPPOSITE) == 2 * 28 and 14 * 13 // 2 == 91
    three = [p for p in ODD if p % 4 == 3]
    assert three == [3, 7, 11, 19, 23, 31, 43, 47] and OPPOSITE == {(p, q) for p in three for q in three if p != q}
    many = primes(120)[1:]
    for p in many:
        for q in many:
            if p != q:
                assert sign(p, q) * sign(q, p) == (-1) ** ((p - 1) // 2 * ((q - 1) // 2)) == (-1 if p % 4 == q % 4 == 3 else 1)
    # the staircase
    assert 219 == 3 * 73 and 383 in primes(400) and 383 % 4 == 3 and 73 % 4 == 1
    assert 383 % 3 == 2 and sign(2, 3) == -1 and sign(3, 383) == 1
    assert 383 % 73 == 18 == 2 * 9 and 73 % 8 == 1 and sign(73, 383) == sign(18, 73) == sign(2, 73) == 1
    assert sign(219, 383) == 1 and [x for x in range(383) if (x * x - 219) % 383 == 0] == [169, 214] and 169 ** 2 == 219 + 74 * 383
    # the clock with 12 hours
    for p in primes(600)[2:]:
        assert (sign(3, p) == 1) == (p % 12 in (1, 11)) and (sign(5, p) == 1) == (p % 5 in (1, 4)) or p == 5
        assert (sign(2, p) == 1) == (p % 8 in (1, 7)) and (sign(-1, p) == 1) == (p % 4 == 1)
    assert len(CLOCK) == 23 and {p % 12 for p in CLOCK} == {1, 5, 7, 11} and 10 ** 2 == 3 + 97 and 101 % 12 == 5 and sign(3, 101) == -1
    assert TWO == {3: -1, 5: -1, 7: 1, 11: -1, 13: -1, 17: 1} and MINUS == {3: -1, 5: 1, 7: -1, 11: -1, 13: 1, 17: 1}
    # the questions at the end
    assert sign(29, 43) == sign(43, 29) == -1 and 43 % 29 == 14 and (sign(2, 29), sign(7, 29)) == (-1, 1) and 6 ** 2 == 7 + 29
    assert sign(23, 47) == -1 and sign(47, 23) == 1 and 47 % 23 == 1
    assert all(sign(15, p) == sign(3, p) * sign(5, p) for p in primes(300)[3:]) and [sign(6, p) for p in (5, 7)] == [1, -1]
    print('ok')
