"""D1 14, the workshop. Each number of the page is tested here."""
from collections import Counter
from itertools import combinations, product
from math import factorial

# the red lines of three good plans for the end of the page: 5, 6 and 7 guests
RED = {5: 'AB BC CD DE AE', 6: 'AB BC AC DE EF DF', 7: 'AB AC BC AD BE DF DG EF EG FG'}
THROW = 'HHTHTHTTHTTTTHH'  # the fifteen throws of Figure 2, in the order AB, AC, AD and so on
TOWEL = {'first': [1, 2, 4], 'best': [1, 2, 4, 8, 9]}


def lines(n):
    """The lines of n guests as pairs of letters: AB, AC and so on."""
    return [a + b for a, b in combinations('ABCDEFG'[:n], 2)]


def trios(red, n):
    """The trios of a plan: (letters, colour)."""
    pairs = [(t, sum(a + b in red for a, b in combinations(t, 2))) for t in map(''.join, combinations('ABCDEFG'[:n], 3))]
    return [(t, 'r' if k else 'b') for t, k in pairs if k in (0, 3)]


def plans(n):
    """How many plans of n guests have how many trios. A plan is a number whose bits are the lines."""
    line = {p: i for i, p in enumerate(combinations(range(n), 2))}
    marks = [1 << line[a, b] | 1 << line[b, c] | 1 << line[a, c] for a, b, c in combinations(range(n), 3)]
    return Counter(sum(p & m in (0, m) for m in marks) for p in range(1 << len(line)))


def even(places):
    """The even trios in a set of places."""
    return [(a, b, 2 * b - a) for a, b in combinations(sorted(places), 2) if 2 * b - a in places]


def first_fit(last):
    """Go from place 1 to the last one and put a spoon on each place where no even trio comes."""
    some = []
    for n in range(1, last + 1):
        if not even([*some, n]):
            some.append(n)
    return some


def most(last):
    """All largest sets of places from 1 to last without an even trio."""
    for k in range(last, 0, -1):
        if good := [s for s in combinations(range(1, last + 1), k) if not even(s)]:
            return good
    return []


def two_heaps(n):
    """All ways to put the cards 1 to n into two heaps, so that no heap has a, b and a + b with two different cards a and b."""
    return [h for h in product('xy', repeat=n) if not any(h[a - 1] == h[b - 1] == h[a + b - 1] for a, b in combinations(range(1, n), 2) if a + b <= n)]


if __name__ == '__main__':
    five, six = plans(5), plans(6)
    assert five[0] == 12 == factorial(4) // 2 and sum(five.values()) == 2 ** 10 == 1024
    # stamps for three of a kind with five guests: more stamps than cards
    assert 10 * 2 * 2 ** 7 == 2560 > 1024
    # the throws of a coin: how often each number of trios comes, and the mean
    assert sum(six.values()) == 2 ** 15 == 32768 and min(six) == 2
    assert [six[k] for k in range(2, 7)] == [1760, 5760, 7500, 6264, 5040] and sum(v for k, v in six.items() if k > 6) == 6444
    assert sum(k * v for k, v in six.items()) == 20 * 32768 // 4 == 20 * 8192 == 163840 == 5 * 32768
    # the plans of the pictures
    assert [len(trios(RED[n].split(), n)) for n in (5, 6, 7)] == [0, 2, 4]
    red = [p for p, side in zip(lines(6), THROW, strict=True) if side == 'H']
    assert red == ['AB', 'AC', 'AE', 'BC', 'BF', 'DF', 'EF'] and trios(red, 6) == [('ABC', 'r'), ('BDE', 'b'), ('CDE', 'b')]
    # seven guests: at most 9 mixed corners each, 8 for at least one guest, because 21 line ends cannot be
    assert max(r * (6 - r) for r in range(7)) == 9 and 2 * 4 == 8 and (6 * 9 + 8) // 2 == 31 and len(list(combinations(range(7), 3))) - 31 == 4
    # forks on a towel with nine stripes
    assert first_fit(9) == [1, 2, 4, 5] and most(9) == [(1, 2, 4, 8, 9), (1, 2, 6, 7, 9), (1, 2, 6, 8, 9), (1, 3, 4, 8, 9)]
    free = [[n for n in range(1, 10) if n not in s] for s in most(9)]
    assert free == [[3, 5, 6, 7], [3, 4, 5, 8], [3, 4, 5, 7], [2, 5, 6, 7]] and all(even(s) for s in free)
    assert first_fit(14) == [1, 2, 4, 5, 10, 11, 13, 14] and len(most(14)[0]) == 8 and len(most(8)[0]) == 4
    # two heaps of cards without a second helping
    assert [''.join(h) for h in two_heaps(8)] == ['xxyxyyyx', 'yyxyxxxy'] and two_heaps(9) == []
    # the endless list where friends differ by less than ten
    assert max(len(s) for k in range(1, 12) for s in [range(1, k + 1)] if s[-1] - s[0] < 10) == 10 and 5 + 9 == 14
    print('ok')
