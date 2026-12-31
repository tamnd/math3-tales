"""The numbers of 5.4: ways to give n different letters to k people so that nobody is left out."""
from itertools import product
from math import comb, factorial, perm


def onto(n, k):
    """Take away the ways with a named empty tray, give back those with two, and so on."""
    return sum((-1) ** j * comb(k, j) * (k - j) ** n for j in range(k + 1))


WAYS = list(product(range(3), repeat=4))  # four letters, and for each of them the person who gets it


def full(way, k=3):
    return len(set(way)) == k


def parts(n):
    """All the divisions of the letters 1 to n into three parcels without names, none empty."""
    seen = {frozenset(frozenset(i + 1 for i in range(n) if w[i] == p) for p in range(3)) for w in product(range(3), repeat=n) if full(w)}
    return sorted(sorted(sorted(b) for b in d) for d in seen)


def sizes(way):
    return tuple(sorted((way.count(p) for p in range(3)), reverse=True))


if __name__ == '__main__':
    for n in range(1, 8):
        for k in range(1, 5):
            assert onto(n, k) == sum(full(w, k) for w in product(range(k), repeat=n))
            assert (onto(n, k) == 0) if n < k else True
        assert onto(n, n) == factorial(n)
    assert len(WAYS) == 81 == 3 ** 4 and 81 - 48 + 3 == onto(4, 3) == 36 == 3 * 6 * 2 and 3 * 2 ** 4 == 48
    assert 3 ** 7 == 2187 and 2 ** 7 == 128 and 2187 - 384 + 3 == onto(7, 3) == 1806
    assert [3 ** n for n in range(3, 8)] == [27, 81, 243, 729, 2187]
    assert [onto(n, 3) for n in range(3, 8)] == [6, 36, 150, 540, 1806]
    assert [f'{onto(n, 3) / 3 ** n:.2f}' for n in range(3, 8)] == ['0.22', '0.44', '0.62', '0.74', '0.83']
    # who is left out with seven letters: exactly one person, two people, and one named person
    seven = [len(set(w)) for w in product(range(3), repeat=7)]
    assert [seven.count(m) for m in (3, 2, 1)] == [1806, 378, 3] and 3 * (128 - 2) == 378 and 1806 + 378 + 3 == 2187
    assert f'{381 / 2187:.3f}' == '0.174' and 378 + 3 == 381
    # the professor alone: his tray empty, whatever the others get; three times that counts the 3 ways with two empty trays twice
    assert sum(2 not in w for w in product(range(3), repeat=7)) == 128 and f'{128 / 2187:.3f}' == '0.059' and 3 * 128 == 384 == 381 + 3
    # one each first, then the rest: too many
    assert perm(4, 3) * 3 == 72 and perm(5, 3) * 9 == 540 and perm(7, 3) * 3 ** 4 == 17010 > 2187
    five = [sizes(w) for w in product(range(3), repeat=5)]
    assert five.count((3, 1, 1)) == 60 == 3 * 10 * 2 and five.count((2, 2, 1)) == 90 == 3 * 5 * 6 and 60 + 90 == 150 == onto(5, 3)
    assert 60 * 3 == 180 and 90 * 4 == 360 and 180 + 360 == 540
    # too few letters, and just enough
    assert 9 - 12 + 3 == onto(2, 3) == 0 and 27 - 24 + 3 == onto(3, 3) == 6
    # parcels without names
    assert len(parts(4)) == 6 and len(parts(7)) == 301 == 1806 // 6 and 1806 % 6 == 0 and 2187 % 6 == 3
    # the questions: five letters for two people, six for three, two parcels
    assert onto(5, 2) == 30 == 2 ** 5 - 2 and 30 // 2 == 15 == 2 ** 4 - 1 and onto(4, 4) == 24 == 256 - 4 * 81 + 6 * 16 - 4
    print('ok')
