"""D1 14.6: a row of candles and an endless guest list. Each number of the tale is tested here."""
from itertools import combinations, product

EIGHT = 'rrbbrrbb'
# the second case for nine candles: candles 4 and 5 are red and 6 is blue, then (two candles, the colour of both, the candle that they force)
CHAIN = [(4, 5, 'r', 3), (3, 6, 'b', 9), (5, 9, 'r', 7), (6, 7, 'b', 8), (5, 8, 'r', 2), (2, 3, 'b', 1)]
OTHER = {'r': 'b', 'b': 'r'}


def even(row):
    """All even trios of a row such as 'rrbb': (a, b, c) with one colour and with b halfway between a and c. The first candle is number 1."""
    n = len(row)
    return [(a, a + d, a + 2 * d) for d in range(1, n) for a in range(1, n - 2 * d + 1) if row[a - 1] == row[a + d - 1] == row[a + 2 * d - 1]]


def knows(a, b):
    """The rule of the guest list: the smaller number divides the larger one."""
    return max(a, b) % min(a, b) == 0


def walk(last, choose):
    """Go through the guests 1 to last. choose(guest) says which side is kept, 'r' or 'b'. Gives (guest, letter, guests that are left)."""
    left, steps = list(range(1, last + 1)), []
    while left:
        g, rest = left[0], left[1:]
        c = choose(g)
        left = [x for x in rest if knows(g, x) == (c == 'r')]
        steps.append((g, c, left))
    return steps


def club(g):
    """The club of guest g: club 1 has one guest, club 2 has two, club 3 has three and so on."""
    k = 1
    while g > k:
        g, k = g - k, k + 1
    return k


if __name__ == '__main__':
    assert even(EIGHT) == [] and even(EIGHT + 'r') == [(1, 5, 9)] and even(EIGHT + 'b') == [(7, 8, 9)]
    red = [i for i, c in enumerate(EIGHT, 1) if c == 'r']
    assert red == [1, 2, 5, 6] and [2 * b - a for a, b in combinations(red, 2)] == [3, 9, 11, 8, 10, 7]
    assert [x + 2 for x in red] == [i for i, c in enumerate(EIGHT, 1) if c == 'b']
    assert 2 ** 9 == 512 and all(even(p) for p in product('rb', repeat=9))
    assert sum(not even(p) for p in product('rb', repeat=8)) == 6
    # candles 4 and 6 are alike: 5, 2 and 8 have the other colour
    assert 2 * 5 == 4 + 6 and 2 * 4 == 2 + 6 and 2 * 6 == 4 + 8 and 2 * 5 == 2 + 8
    # candles 4 and 6 differ: the chain
    colour = {4: 'r', 5: 'r', 6: 'b'}
    for a, b, c, n in CHAIN:
        assert colour[a] == colour[b] == c and n not in colour and sorted((a, b, n))[1] * 2 == sum(sorted((a, b, n))[::2])
        colour[n] = OTHER[c]
    assert sorted(colour) == list(range(1, 10)) and (1, 5, 9) in even(''.join(colour[i] for i in range(1, 10)))
    # the guest list with the rule of dividing
    blue = walk(200, lambda g: 'r' if g == 1 else 'b')
    assert [g for g, _, _ in blue][:9] == [1, 2, 3, 5, 7, 11, 13, 17, 19] and all(all(g % p for p in range(2, g)) for g, _, _ in blue[1:])
    assert [g for g, _, _ in walk(200, lambda g: 'r')] == [1, 2, 4, 8, 16, 32, 64, 128]
    for steps in (blue, walk(200, lambda g: 'rb'[g % 3 % 2])):
        assert all(knows(g, h) == (c == 'r') for i, (g, c, _) in enumerate(steps) for h, _, _ in steps[i + 1:])
    assert blue[0][2][:6] == [2, 3, 4, 5, 6, 7] and blue[1][2][:6] == [3, 5, 7, 9, 11, 13] and blue[2][2][:6] == [5, 7, 11, 13, 17, 19]
    assert [x % p for x in (31, 61, 91) for p in (2, 3, 5)] == [1] * 9
    assert 2 * 3 * 5 * 7 == 210 and even('rb' * 4) and all(x not in 'rb' * 50 for x in ('rr', 'bb'))
    # clubs of 1, 2, 3 and so on guests
    assert [next(g for g in range(1, 99) if club(g) == k) for k in range(1, 6)] == [1, 2, 4, 7, 11]
    print('ok')
