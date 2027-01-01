"""The numbers of D11 12.1: one pile, and a move takes one, three or four pebbles. Who takes the last one wins."""
from functools import lru_cache

TAKE = (1, 3, 4)
START = 12


@lru_cache(None)
def bad(n, take=TAKE):
    """Bad for the person who has to move: no move leads to a bad pile."""
    return not any(bad(n - k, take) for k in take if k <= n)


def winning(n, take=TAKE):
    """All moves from n that leave a bad pile."""
    return [k for k in take if k <= n and bad(n - k, take)]


@lru_cache(None)
def games(n):
    """In how many ways can a game with n pebbles go?"""
    return 1 if n == 0 else sum(games(n - k) for k in TAKE if k <= n)


BAD = [n for n in range(15) if bad(n)]
MEND = {1: 1, 3: 1, 4: 4, 5: 3, 6: 4}   # remainder by seven: how many pebbles one takes


def careful(n):
    """The plan of the tale: what one takes from a good pile."""
    return MEND[n % 7]


def plan_wins(n):
    """The plan leaves n. It wins against each answer."""
    if n == 0:
        return True
    return all(n - k == 0 or plan_wins(n - k - careful(n - k)) for k in TAKE if k <= n) and all(n - k > 0 for k in TAKE if k <= n)


def forward(depth=2):
    """The piles after each number of moves, if one reads forward from twelve."""
    level, out = [(START,)], []
    for _ in range(depth):
        level = [way + (way[-1] - k,) for way in level for k in TAKE]
        out.append(level)
    return out


if __name__ == '__main__':
    assert BAD == [0, 2, 7, 9, 14]
    assert winning(12) == [3] and 12 - 3 == 9 and 12 % 7 == 5
    assert winning(8) == [1] and winning(10) == [1, 3] and winning(3) == [1, 3] and winning(5) == [3]
    assert [games(n) for n in range(13)] == [1, 1, 1, 2, 4, 6, 9, 15, 25, 40, 64, 104, 169]
    # the game that Oliver loses: 12, 8, 7, 3, 0
    assert winning(8) == [1] and 7 - 4 == 3 and 3 in winning(3)
    one, two = forward()
    assert [w[-1] for w in one] == [11, 9, 8] and [w[-1] for w in two] == [10, 8, 7, 8, 6, 5, 7, 5, 4]
    assert [w[-1] for w in one + two].count(8) == 3
    # the remainders by seven, and the proof move by move
    for n in range(2000):
        assert bad(n) == (n % 7 in (0, 2))
    for r in (0, 2):
        assert all((r - k) % 7 not in (0, 2) for k in TAKE)
    assert [(0 - k) % 7 for k in TAKE] == [6, 4, 3] and [(2 - k) % 7 for k in TAKE] == [1, 6, 5]
    assert all((r - k) % 7 in (0, 2) and k <= r for r, k in MEND.items()) and set(MEND) == {1, 3, 4, 5, 6}
    assert plan_wins(9) and not bad(12) and 100 % 7 == 2 and bad(100) and 30 % 7 == 2 and bad(30)
    # one, two or three pebbles: the bad piles are the multiples of four. One, three or five: the even piles
    assert all(bad(n, (1, 2, 3)) == (n % 4 == 0) for n in range(200))
    assert winning(7, (1, 2, 3)) == [3] and all(bad(n, (1, 3, 5)) == (n % 2 == 0) for n in range(200))
    # who takes the last one loses, with one, three or four pebbles: 0 is good, because the other one took the last pebble
    lost = lambda n: n > 0 and not any(lost(n - k) for k in TAKE if k <= n)
    assert [n for n in range(15) if lost(n)] == [1, 3, 8, 10]
    print('12.1 ok')
