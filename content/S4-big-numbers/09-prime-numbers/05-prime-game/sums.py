"""Each number of S4 9.5: the board, the columns under the cat, the reasons, and the game for home."""


def prime(n):
    return n > 1 and all(n % k for k in range(2, n))


if __name__ == '__main__':
    fields = [10 * r + c for r in range(1, 7) for c in range(1, 7)]
    under = [n for n in fields if n % 10 in (2, 4, 5, 6)]
    free = [n for n in fields if n not in under]
    primes = [n for n in fields if prime(n)]
    assert len(fields) == 36 and len(under) == 24 and len(free) == 12 and min(fields) == 11
    assert primes == [11, 13, 23, 31, 41, 43, 53, 61] and len(primes) == 8 and not any(prime(n) for n in under)
    assert all(n % 2 == 0 and n // 2 > 1 or n % 5 == 0 and n // 5 > 1 for n in under)
    assert [n for n in free if not prime(n)] == [21, 33, 51, 63] and all(n % 3 == 0 for n in (21, 33, 51, 63))
    assert [31 % k for k in (2, 3, 5)] == [1, 1, 1] and 6 * 6 > 31 and 3 * 11 == 33 and 3 * 21 == 63
    assert (63 % 2, 63 % 5, 63 % 3) == (1, 3, 0) and [61 % k for k in (2, 3, 5, 7)] == [1, 1, 1, 5] and 8 * 8 > 61
    assert [53 % k for k in (2, 3, 5, 7)] == [1, 2, 3, 4] and 5 * 7 == 35 and 3 * 17 == 51 and 3 * 5 == 15
    assert [43 % k for k in (2, 3, 5)] == [1, 1, 3] and 7 * 7 == 49 > 43
    assert [n for n in fields if n % 11 == 0] == [11, 22, 33, 44, 55, 66] and [n for n in fields if n % 11 == 0 and prime(n)] == [11]
    assert all(not prime(n) for n in range(11, 2000) if n % 10 in (0, 2, 4, 5, 6, 8)) and {n % 10 for n in range(11, 200) if prime(n)} == {1, 3, 7, 9}
    assert prime(13) and prime(17)
    assert 3 * 2 < len(primes) and 2 * 2 + 1 < len(primes)  # the game always ends: three players without a winner have at most six buttons
    assert len([n for n in free if n != 31]) == 11 and len([n for n in primes if n != 31]) == 7     # Alice's button lies on 31
    rolls = {(a, b) for a in range(1, 7) for b in range(1, 7) if prime(10 * a + b) or prime(10 * b + a)}
    assert len(rolls) == 13                                                         # 13 of 36 rolls give a prime at the start
