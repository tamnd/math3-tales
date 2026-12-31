"""The numbers of D1 1.4: handfuls of nails, words of 0 and 1, and nails that are sorted into tins."""
from itertools import chain, combinations, product

NAILS, TINS = 10, 3
SECONDS = 10                    # for one handful on the bench
HAND = (2, 5, 6, 9)             # the handful of Alice


def handfuls(n):
    """All handfuls of the nails 1 to n, made one size after the other, without any word."""
    return [set(c) for c in chain.from_iterable(combinations(range(1, n + 1), k) for k in range(n + 1))]


def word(hand, n):
    return ''.join('1' if i in hand else '0' for i in range(1, n + 1))


if __name__ == '__main__':
    assert [len(handfuls(n)) for n in range(NAILS + 1)] == [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
    assert sorted(word(h, 3) for h in handfuls(3)) == [f'{k:03b}' for k in range(8)]
    assert word(HAND, NAILS) == '0100110010' and len({word(h, NAILS) for h in handfuls(NAILS)}) == 2 ** 10
    # an extra nail doubles: the handfuls of three nails without nail 3 are the handfuls of two nails
    assert [h for h in handfuls(3) if 3 not in h] == handfuls(2) and sum(3 in h for h in handfuls(3)) == 4
    # the time
    s = 2 ** 10 * SECONDS
    assert s == 10240 == 2 * 3600 + 50 * 60 + 40
    assert 2 ** 30 == 1_073_741_824 and round(2 ** 30 * SECONDS / (365.25 * 86400)) == 340
    # two answers are given: nail 1 in, nail 2 out
    assert sum(1 in h and 2 not in h for h in handfuls(NAILS)) == 2 ** 8 == 256
    # tins
    assert [len(list(product(range(TINS), repeat=n))) for n in (1, 2, 3, 10)] == [3, 9, 27, 59049]
    assert 10 ** 3 == 1000 and 10 * 10 == 100
    # questions
    assert 2 ** 6 == 64 and 4 ** 3 == 64 and 3 ** 4 == 81 and 2 ** 10 - 1 == 1023
    assert sum(len(h) == 1 for h in handfuls(NAILS)) == 10 and 1024 - 1 - 10 == 1013 == sum(len(h) > 1 for h in handfuls(NAILS))
    assert sum(2 ** k for k in range(1, 5)) == 30 and sum(2 ** k for k in range(1, 4)) == 14
