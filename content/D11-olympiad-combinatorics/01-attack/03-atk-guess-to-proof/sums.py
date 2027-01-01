"""The numbers of D11 1.3: children on a ring of stools, and each second one has to go."""


def play(n, each=2):
    """Play the game with n children. It gives the order in which they go and the one who stays."""
    ring, at, out = list(range(1, n + 1)), 0, []
    while len(ring) > 1:
        at = (at + each - 1) % len(ring)
        out.append(ring.pop(at))
        at %= len(ring)
    return out, ring[0]


def last(n, each=2):
    return play(n, each)[1]


def extra(n):
    """How many children there are above the largest power of two that fits into n."""
    return n - 2 ** (n.bit_length() - 1)


TABLE = [last(n) for n in range(1, 17)]
OLIVER = [(10, 5), (9, 3), (8, 1), (7, 7), (6, 5)]  # children in the game, and the stool that stays
THIRD = [last(n, 3) for n in range(1, 11)]

if __name__ == '__main__':
    assert play(10) == ([2, 4, 6, 8, 10, 3, 7, 1, 9], 5)
    assert TABLE == [1, 1, 3, 1, 3, 5, 7, 1, 3, 5, 7, 9, 11, 13, 15, 1]
    assert all(last(n) == stool for n, stool in OLIVER)
    for n in range(1, 1000):
        assert last(2 * n) == 2 * last(n) - 1 and last(2 * n + 1) == 2 * last(n) + 1
        assert last(n) == 2 * extra(n) + 1
        k = extra(n)
        assert play(n)[0][:k] == [2 * i for i in range(1, k + 1)]  # the children who go until a power of two is left
    assert last(100) == 73 and last(99) == 71 and extra(100) == 36 and last(12) == 9 and last(13) == 11 and last(6) == 5 and last(25) == 19 and last(50) == 37
    assert play(10, 3) == ([3, 6, 9, 2, 7, 1, 8, 5, 10], 4) and THIRD == [1, 2, 2, 1, 4, 1, 4, 7, 1, 4]
    assert last(41, 3) == 31 and play(41, 3)[0][-1] == 16
    print('ok')
