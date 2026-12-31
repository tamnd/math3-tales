"""The numbers of tale 7.5. The names are for figs.py; run this file to test all of them."""
from math import factorial


def moves(n, a='A', b='B', c='C'):
    """The list of moves that note n gives: (shade, from, to). The stack goes from post a to post b."""
    return [] if n == 0 else moves(n - 1, a, c, b) + [(n, a, b)] + moves(n - 1, c, b, a)


def play(n):
    """Do the moves and make sure that no shade ever stands on a smaller one."""
    posts = {'A': list(range(n, 0, -1)), 'B': [], 'C': []}
    for k, a, b in moves(n):
        assert posts[a].pop() == k and (not posts[b] or posts[b][-1] > k)
        posts[b].append(k)
    return posts


def ways(n):
    """The ways up n steps, by one or by two at a time, all written out."""
    return [[]] if n == 0 else [w + [1] for w in ways(n - 1)] + ([w + [2] for w in ways(n - 2)] if n > 1 else [])


def opened(n):
    """How many notes are opened if one follows them to the letter."""
    return 1 if n < 2 else 1 + opened(n - 1) + opened(n - 2)


MOVES = [2 ** n - 1 for n in range(9)]
CLIMB = [1, 1]
while len(CLIMB) < 31:
    CLIMB.append(CLIMB[-1] + CLIMB[-2])

if __name__ == '__main__':
    assert MOVES == [0, 1, 3, 7, 15, 31, 63, 127, 255] == [len(moves(n)) for n in range(9)]
    assert all(play(n) == {'A': [], 'B': list(range(n, 0, -1)), 'C': []} for n in range(9))
    assert moves(8)[127][0] == 8                            # line 128 of the long list is the largest shade
    assert 255 == 4 * 60 + 15
    assert CLIMB[:11] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89] == [len(ways(n)) for n in range(11)]
    assert all(opened(n) == 2 * CLIMB[n] - 1 for n in range(20))
    assert opened(5) == 15 and opened(10) == 177 and 2 * CLIMB[30] - 1 == 2692537 and CLIMB[30] == 1346269
    assert sorted(map(tuple, ways(4))) == sorted([(1, 1, 1, 1), (2, 1, 1), (1, 2, 1), (1, 1, 2), (2, 2)])
    assert [factorial(n) for n in range(7)] == [1, 1, 2, 6, 24, 120, 720]
    assert 1 + 4 + 9 + 16 == 30
    assert sum(2 ** i for i in range(8)) == 255 and 2 ** 7 == 128
    assert [sum(k == n for k, _, _ in moves(8)) for n in range(8, 0, -1)] == [2 ** i for i in range(8)]
    assert CLIMB[1:5] == [1, 2, 3, 5] and CLIMB[13] == 377        # the rabbits: month 0 is CLIMB[1], month 12 is CLIMB[13]
    # the bad rule x(n) = x(2n) - n fits many rows: n, n + 1, n + 2 ...
    for c in range(5):
        assert all(n + c == (2 * n + c) - n for n in range(100))
    assert 2 ** 64 - 1 == 18446744073709551615
    f = [0, 1, 1, 2, 3, 5, 8, 13]
    assert sum(x * x for x in f[:7]) == 104 == 8 * 13
    x = [2]
    for _ in range(5):
        x.append(3 * x[-1] - 2)
    assert x == [2, 4, 10, 28, 82, 244] == [3 ** n + 1 for n in range(6)]
    print('ok')
