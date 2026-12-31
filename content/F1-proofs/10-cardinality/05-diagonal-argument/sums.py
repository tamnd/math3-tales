"""The numbers of F1 10.5: the drummer's book, the new pattern, and the same trick on the fractions."""
from itertools import product
from math import gcd

BEATS = 8


def prime(n):
    return n > 1 and all(n % p for p in range(2, int(n ** .5) + 1))


RULES = [lambda n: 1, lambda n: 0, lambda n: n % 2 == 0, lambda n: n % 3 == 0, prime, lambda n: n % 4 < 2, lambda n: n % 3 == 1, lambda n: n == 0]
BOOK = [[int(rule(n)) for n in range(BEATS)] for rule in RULES]


def flip(book):
    """The pattern that differs from page k at beat k."""
    return [1 - page[k] for k, page in enumerate(book)]


NEW = flip(BOOK)
MOVED = [NEW, *BOOK[:-1]]
SECOND = flip(MOVED)


def proper(count):
    """The fractions between 0 and 1 in the order of the cat's walk of 10.3, without repeats."""
    out, total = [], 2
    while len(out) < count:
        out += [(total - b, b) for b in range(1, total) if total - b < b and gcd(total - b, b) == 1]
        total += 1
    return out[:count]


def digit(a, b, k):
    """Digit k after the point of a/b, k = 1, 2, 3 and so on."""
    return a * 10 ** k // b % 10


def changed(fractions):
    """4 where the digit on the diagonal is 5, and 5 in all other cases."""
    return [4 if digit(a, b, k) == 5 else 5 for k, (a, b) in enumerate(fractions, 1)]


SIX = proper(6)

if __name__ == '__main__':
    assert BOOK == [[1] * 8, [0] * 8, [1, 0] * 4, [1, 0, 0, 1, 0, 0, 1, 0], [0, 0, 1, 1, 0, 1, 0, 1], [1, 1, 0, 0] * 2, [0, 1, 0, 0, 1, 0, 0, 1], [1] + [0] * 7]
    assert [BOOK[k][k] for k in range(8)] == [1, 0, 1, 1, 0, 1, 0, 0]
    assert NEW == [0, 1, 0, 0, 1, 0, 1, 1]
    assert all(NEW[k] != BOOK[k][k] for k in range(8))
    assert [i for i in range(8) if NEW[i] == BOOK[6][i]] == [0, 1, 2, 3, 4, 5, 7] and NEW[6] != BOOK[6][6]
    assert SECOND == [1, 0, 1, 1, 1, 0, 1, 0] and SECOND != NEW
    # the fractions
    assert SIX == [(1, 2), (1, 3), (2, 3), (1, 4), (1, 5), (3, 4)]
    assert [''.join(str(digit(a, b, k)) for k in range(1, 7)) for a, b in SIX] == ['500000', '333333', '666666', '250000', '200000', '750000']
    assert changed(SIX) == [4, 5, 5, 5, 5, 5]
    many = proper(2700)
    row = changed(many)
    assert row[:29] == [4] + [5] * 27 + [4]
    assert many[2600] == (41, 90) and [digit(41, 90, k) for k in range(1, 5)] == [4, 5, 5, 5] and digit(41, 90, 2601) == 5 and row[2600] == 4
    assert 41 * 10 == 9 * 45 + 5  # 41/90 = 0.4 + 5/90
    assert [divmod(10 * r, 7) for r in (1, 3, 2, 6, 4, 5)] == [(1, 3), (4, 2), (2, 6), (8, 4), (5, 5), (7, 1)]
    # exercise 1
    assert flip([[1, 1, 0, 0], [0, 0, 0, 0], [1, 0, 1, 1], [0, 1, 1, 0]]) == [0, 1, 0, 1]
    # finite cases: every list of n patterns with n beats misses its own diagonal
    for n in range(1, 4):
        patterns = list(product((0, 1), repeat=n))
        assert all(tuple(flip(book)) not in book for book in product(patterns, repeat=n))
    print('ok')
