"""The numbers of D1 2.5: dinners at a round table, two captains with one pair of glasses, and four lamps on a turning tray."""
from itertools import permutations, product
from math import factorial

GUESTS = 'ABCDEF'


def turn(plan, k=1):
    """Everybody moves on by k places. The guest of place 1 is then at place 1 + k."""
    k %= len(plan)
    return plan[-k:] + plan[:-k] if k else plan


def piles(plans, mirror=False):
    """The plans in piles. Two plans are in one pile if one becomes the other by a turn (or, with mirror, also by a mirror)."""
    seen, out = set(), []
    for plan in plans:
        if plan in seen:
            continue
        pile = {turn(p, k) for p in ([plan, plan[::-1]] if mirror else [plan]) for k in range(len(plan))}
        seen |= pile
        out.append(sorted(pile))
    return out


def together(plan, a='B', b='C'):
    """True if a and b sit side by side."""
    i, j = plan.index(a), plan.index(b)
    return (i - j) % len(plan) in (1, len(plan) - 1)


def words(letters):
    return [''.join(p) for p in permutations(letters)]


PLANS = words(GUESTS)
DINNERS = piles(PLANS)
SMALL = piles(words('ABCD'))
PATTERNS = [''.join(p) for p in product('wr', repeat=4)]
RINGS = sorted(piles(PATTERNS), key=lambda pile: (pile[0].count('r'), -len(pile)))
KEPT = [[p for p in PATTERNS if turn(p, k) == p] for k in range(4)]

if __name__ == '__main__':
    assert len(PLANS) == factorial(6) == 720
    assert len(DINNERS) == 120 == 720 // 6 == factorial(5)
    assert all(len(pile) == 6 for pile in DINNERS)
    for n in range(1, 8):
        rings = piles(words('ABCDEFG'[:n]))
        assert all(len(pile) == n for pile in rings)
        assert len(rings) == factorial(n - 1)
        both = piles(words('ABCDEFG'[:n]), mirror=True)
        assert len(both) == (1 if n < 3 else factorial(n - 1) // 2)
    assert [factorial(n) for n in range(1, 7)] == [1, 2, 6, 24, 120, 720]
    assert len(SMALL) == 6
    assert sorted(p[0] for p in SMALL) == ['ABCD', 'ABDC', 'ACBD', 'ACDB', 'ADBC', 'ADCB']
    side = sum(together(pile[0]) for pile in DINNERS)
    assert side == 48 == 2 * factorial(4)
    assert len(DINNERS) - side == 72
    assert len(PATTERNS) == 16
    assert sorted(len(p) for p in RINGS) == [1, 1, 2, 4, 4, 4]
    assert len(RINGS) == 6 != 16 // 4
    assert [len(k) for k in KEPT] == [16, 2, 4, 2]
    assert sum(len(k) for k in KEPT) == 24 == 4 * len(RINGS)
    for pile in RINGS:
        assert sum(p in k for p in pile for k in KEPT) == 4
    for n in range(1, 9):
        for colours in ('wr', 'wrg') if n < 7 else ('wr',):
            all_ = [''.join(p) for p in product(colours, repeat=n)]
            groups = piles(all_)
            assert len(groups) * n == sum(turn(p, k) == p for p in all_ for k in range(n))
            assert all(n % len(g) == 0 for g in groups)
            for g in groups:
                for p in g:
                    back = min(d for d in range(1, n + 1) if turn(p, d) == p)
                    assert back == len(g) and n // back == sum(turn(p, k) == p for k in range(n))
    # the questions
    assert sum(together(p[0]) for p in piles(words('ABCDE'))) == 12 == 2 * factorial(3)
    opposite = [p[0] for p in DINNERS if (p[0].index('A') - p[0].index('D')) % 6 == 3]
    assert len(opposite) == 24 == factorial(4)
    three = piles([''.join(p) for p in product('wr', repeat=3)])
    assert len(three) == 4 == (8 + 2 + 2) // 3
    assert sorted(len(p) for p in three) == [1, 1, 3, 3]
    print('ok')
