"""The numbers of D1 1.1: seven lamps, four wrong counts, two orders of tickets, planks and posts."""
from itertools import permutations

LAMPS, HOOKS = 7, 8
FIRST, LAST = 15, 40            # the bad planks
RAIL, STEP = 30, 3              # metres of railing, metres from post to post
ALICE, OLIVER = [1, 2, 3, 4], [3, 1, 4, 2]  # the tickets on four lamps, from left to right


def right_count(tickets, lamps):
    """tickets is a list of pairs (lamp, number). True if each lamp has one number and the numbers are 1, 2, ..., n."""
    return sorted(a for a, _ in tickets) == list(range(lamps)) and sorted(n for _, n in tickets) == list(range(1, lamps + 1))


def swaps(mine, other):
    """Change places of two tickets of `mine` at a time until it is the same as `other`. Returns all the steps."""
    steps, now = [list(mine)], list(mine)
    for k, want in enumerate(other):
        if now[k] != want:
            j = now.index(want)
            now[k], now[j] = now[j], now[k]
            steps.append(list(now))
    return steps


if __name__ == '__main__':
    lamps = range(LAMPS)
    assert HOOKS - LAMPS == 1
    alice = [(i, i + 1) for i in lamps]
    oliver = [(0, 1), *((i, i + 1) for i in range(1, 7)), (0, 8)]                # the lamp in his hand gets 1 and 8
    abel = list(zip(lamps, (1, 2, 3, 4, 6, 7, 8), strict=True))                   # number 5 is under the bench
    forgot = [(i, i + 1) for i in range(6)]                                       # one lamp has no number
    shared = [*((i, i + 1) for i in range(6)), (6, 6)]                            # two lamps have number 6
    assert right_count(alice, 7) and not any(right_count(t, 7) for t in (oliver, abel, forgot, shared))
    assert [max(n for _, n in t) for t in (alice, oliver, abel, forgot, shared)] == [7, 8, 8, 6, 6]
    # two orders, and the swaps between them
    assert swaps(OLIVER, ALICE) == [[3, 1, 4, 2], [1, 3, 4, 2], [1, 2, 4, 3], [1, 2, 3, 4]]
    assert all(swaps(p, ALICE)[-1] == ALICE and all(sorted(s) == ALICE for s in swaps(p, ALICE)) for p in permutations(ALICE))
    # planks
    planks = range(FIRST, LAST + 1)
    assert len(planks) == LAST - FIRST + 1 == 26 and LAST - FIRST == 25
    assert [p - 14 for p in planks] == list(range(1, 27))
    assert len(range(15, 18)) == 3 and 17 - 15 == 2
    white = [p for p in planks if p % 5 == 0]
    assert white == [15, 20, 25, 30, 35, 40] and [w // 5 for w in white] == [3, 4, 5, 6, 7, 8] and 8 - 3 + 1 == len(white) == 6
    # posts
    assert [len(range(0, m + 1, STEP)) for m in (3, 6, 9, RAIL)] == [2, 3, 4, 11] and [m // STEP for m in (3, 6, 9, RAIL)] == [1, 2, 3, 10]
    # questions: ring of posts; multiples of 7 between 100 and 1000; the letters of MISSISSIPPI
    assert len({(3 * k) % 30 for k in range(10)}) == 10
    sevens = [n for n in range(100, 1001) if n % 7 == 0]
    assert sevens[0] == 7 * 15 == 105 and sevens[-1] == 7 * 142 == 994 and len(sevens) == 142 - 15 + 1 == 128
    assert len('MISSISSIPPI') == 11 and len(set('MISSISSIPPI')) == 4
    # the temple of Vitruvius: 6 columns in front have 5 gaps; 11 columns have 10 gaps, and 12 columns have 11
    assert 2 * (6 - 1) == 10 == 11 - 1 and 12 - 1 == 11
