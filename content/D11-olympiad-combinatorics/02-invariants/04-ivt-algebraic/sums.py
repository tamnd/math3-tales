"""The numbers of D11 2.4: the box with the crank, the dots on the saucer, the hidden sum, and the stands of the play."""
from fractions import Fraction as F
from itertools import permutations


def crank(a, b):
    """Two cards go in, two others come out."""
    return F(3, 5)*a-F(4, 5)*b, F(4, 5)*a+F(3, 5)*b


def squares(s):
    return sum(x*x for x in s)


def shown(x):
    """A number as it stands on a card."""
    return str(int(x)) if x == int(x) else f'{float(x):.4f}'.rstrip('0')


def reach(s, turns):
    """All stands (without order) after at most so many turns, with the smallest number of turns."""
    s = tuple(sorted(map(F, s))); seen, now = {s: 0}, [s]
    for n in range(1, turns+1):
        new = []
        for t in now:
            for i, j in permutations(range(3), 2):
                u = list(t); u[i], u[j] = crank(t[i], t[j]); u = tuple(sorted(u))
                if u not in seen: seen[u] = n; new.append(u)
        now = new
    return seen


DOTS = [(F(5), F(0))]
for _ in range(5): DOTS.append(crank(*DOTS[-1]))
assert [tuple(map(shown, d)) for d in DOTS] == [('5', '0'), ('3', '4'), ('-1.4', '4.8'), ('-4.68', '1.76'), ('-4.216', '-2.688'), ('-0.3792', '-4.9856')]
assert all(squares(d) == 25 for d in DOTS)

if __name__ == '__main__':
    # What Oliver gets: 3 and 4, then 4 and 3, then 3 and 12, always with fresh cards.
    assert [tuple(map(shown, crank(*p))) for p in ((3, 4), (4, 3), (3, 12))] == [('-1.4', '4.8'), ('0', '5'), ('-7.8', '9.6')]
    stands = [(3, 4, 12), (*crank(3, 4), 12), (*crank(4, 3), 12), (*crank(3, 12), 4), (4, 6, 12)]
    assert [shown(sum(s)) for s in stands] == ['19', '15.4', '17', '5.8', '22'] and [squares(s) for s in stands] == [169]*4+[196]
    # The new label: 5, 10, 12 becomes 2, 11, 12, if the 10 goes in first.
    assert crank(5, 10) == (-5, 10) and crank(10, 5) == (2, 11) and squares((5, 10, 12)) == squares((2, 11, 12)) == 269
    assert F('60.84')+16+F('92.16') == 169 and F('7.8')**2 == F('60.84') and F('9.6')**2 == F('92.16')
    # Puzzles
    assert crank(15, 5) == (5, 15) and squares((15, 5)) == 250
    assert [squares(s) for s in ((1, 5, 12), (2, 6, 11), (0, 5, 12))] == [170, 161, 169]
    row = [1, 2, 3, 4]
    while len(row) > 1: a, b, *row = row; row.append(a+b+a*b)
    assert row == [119] and 2*3*4*5 == 120
    # The digits: after n turns from 5 and 0 the numbers have n-1 places after the point.
    x = (F(5), F(0))
    for n in range(1, 12):
        x = crank(*x)
        assert all((v*10**(n-1)).denominator == 1 for v in x) and (n == 1 or all((v*10**(n-2)).denominator > 1 for v in x))
    # Cards: the box of 3, 4 and 12, and the box of Halcke
    assert 3**2+4**2+12**2 == 13**2 and [a*a+b*b for a, b in ((44, 117), (44, 240), (117, 240))] == [125**2, 244**2, 267**2]
    assert int(squares((44, 117, 240))**.5)**2 != squares((44, 117, 240))
    # The stands of the play: from, to, turns (None: the squares say no)
    stands = [((3, 4, 12), (0, 5, 12), 1), ((3, 4, 12), (4, 6, 12), None), ((0, 0, 25), (9, 12, 20), 2), ((0, 5, 10), (5, 5, 5), None),
              ((5, 10, 12), (2, 11, 12), 1)]
    for a, b, n in stands:
        assert reach(a, 3).get(tuple(sorted(map(F, b)))) == n and (squares(a) == squares(b)) == (n is not None)
    assert sum((0, 5, 10)) == sum((5, 5, 5)) and [squares((0, 5, 10)), squares((5, 5, 5)), squares((0, 0, 25))] == [125, 75, 625]
