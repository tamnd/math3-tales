"""The numbers of F1 10.4. Rooms for many houses, and one key number for each finite row of numbers."""
from itertools import product

PRIMES = [2, 3, 5, 7, 11, 13, 17]


def before(d):
    return d * (d + 1) // 2


def pair(m, n):
    """The room of guest n of house m, when there is a house for each number."""
    return before(m + n) + n


def unpair(r):
    d = 0
    while before(d + 1) <= r:
        d += 1
    n = r - before(d)
    return d - n, n


def hundred(house, room):
    """The new room when there are a hundred houses 0 to 99."""
    return 100 * room + house


def key(row):
    """The key number of a finite row: the k-th prime to the power (entry + 1)."""
    out = 1
    for p, a in zip(PRIMES, row, strict=False):
        out *= p ** (a + 1)
    return out


def bad_key(row):
    """The same without the + 1."""
    out = 1
    for p, a in zip(PRIMES, row, strict=False):
        out *= p ** a
    return out


def read(number):
    """The row of a key number, or None."""
    row = []
    for p in PRIMES:
        a = 0
        while number % p == 0:
            number //= p
            a += 1
        if a == 0:
            break
        row.append(a - 1)
    return tuple(row) if number == 1 else None


def letters(word):
    return tuple('abc'.index(c) for c in word)


ROOMS = [[pair(k, n) for n in range(5)] for k in range(5)]
WORDS = [(2, 0, 1), (1,), (1, 0), (0, 1, 0)]

if __name__ == '__main__':
    assert 2 ** 99 == 633825300114114700748351602688 and len(str(2 ** 99)) == 30
    assert hundred(7, 9) == 907 and hundred(7, 42) == 4207 and hundred(30, 2) == 230 and hundred(0, 1) == 100 and hundred(0, 0) == 0 and hundred(99, 0) == 99
    assert divmod(4207, 100) == (42, 7) and divmod(1250, 100) == (12, 50)
    assert len({hundred(k, n) for k in range(100) for n in range(50)}) == 5000 == max(hundred(k, n) for k in range(100) for n in range(50)) + 1
    assert ROOMS[0] == [0, 2, 5, 9, 14] and ROOMS[1][:4] == [1, 4, 8, 13] and ROOMS[2][:3] == [3, 7, 12] and ROOMS[3][:3] == [6, 11, 17] and ROOMS[4][0] == 10
    assert pair(3, 2) == 17 and before(5) == 15
    assert before(9) == 45 and before(10) == 55 and unpair(50) == (4, 5)
    assert all(pair(*unpair(r)) == r for r in range(3000))
    # three numbers
    assert pair(1, 2) == 8 == before(3) + 2 and pair(8, 3) == 69 == before(11) + 3 and before(11) == 66
    assert unpair(69) == (8, 3) and unpair(8) == (1, 2)
    # finite rows
    assert letters('cab') == (2, 0, 1) and letters('aba') == (0, 1, 0)
    assert [key(w) for w in WORDS] == [600, 4, 12, 90] and key(()) == 1
    assert bad_key((2, 0, 1)) == 20 == bad_key((2, 0, 1, 0))
    assert read(600) == (2, 0, 1) and read(90) == (0, 1, 0) and read(10) is None and read(1) == ()
    seen = {}
    for length in range(5):
        for row in product(range(5), repeat=length):
            assert key(row) not in seen and read(key(row)) == row
            seen[key(row)] = row
    # exercises
    assert hundred(58, 3) == 358 and pair(2, 6) == 42 and before(8) == 36 and unpair(30) == (5, 2) and before(7) == 28
    assert key((0, 0, 0)) == 30 and read(1620) == (1, 3, 0) and 1620 == 4 * 81 * 5 and read(42) is None
    print('ok')
