"""The numbers of N1 10.1: the meadow between the road and the river, measured with boards from inside and with cloths from outside."""
from fractions import Fraction as F
from itertools import pairwise

LONG = 100                                       # metres of road
TRUE = F(16000, 3)                               # square metres. Nobody says it in 10.1
JUGS, PER_JUG = 27, 200                          # jugs of barley, square metres for one jug
PRICE = F(3, 100)                                # crowns for a square metre


def river(x):
    """Metres from the road to the river, x metres from the gate."""
    return 20+F(x)*F(x)/100


def posts(n):
    return [F(LONG*k, n) for k in range(n+1)]


def inside(p, f=river):
    """Boards: each strip is as deep as the meadow at its nearer end. Right for a side that only rises."""
    return sum((b-a)*f(a) for a, b in pairwise(p))


def outside(p, f=river):
    return sum((b-a)*f(b) for a, b in pairwise(p))


if __name__ == '__main__':
    ten = [river(x) for x in posts(10)]
    assert ten == [20, 21, 24, 29, 36, 45, 56, 69, 84, 101, 120]
    assert [b-a for a, b in pairwise(ten)] == list(range(1, 20, 2))                                     # the odd numbers
    assert [river(x) for x in posts(4)] == [20, 26.25, 45, 76.25, 120]
    assert (inside(posts(4)), outside(posts(4))) == (4187.5, 6687.5)
    assert (inside(posts(10)), outside(posts(10))) == (4850, 5850) and sum(ten[:-1]) == 485 and sum(ten[1:]) == 585
    assert (inside(posts(4))+outside(posts(4)))/2 == 5437.5 and (inside(posts(10))+outside(posts(10)))/2 == 5350
    assert JUGS*PER_JUG == 5400 and inside(posts(10)) < 5400 < outside(posts(10)) and 5437.5 > 5400 > 5350
    assert inside(posts(4))*PRICE == F(1005, 8) and outside(posts(4))*PRICE == F(1605, 8) and 500*PRICE == 15   # about 126 and 201 crowns
    assert (inside(posts(5)), outside(posts(5))) == (4400, 6400) and (inside(posts(20)), outside(posts(20))) == (5087.5, 5587.5)
    # the first strip and the last one, with four strips: 156.25 and 1093.75 square metres of cloth too many
    assert [25*(river(b)-river(a)) for a, b in pairwise(posts(4))] == [156.25, 468.75, 781.25, 1093.75]
    for n in (4, 10, 100, 1000):                                                                          # the formulas of the secret
        assert inside(posts(n)) == 2000+10000*(F(1, 3)-F(1, 2*n)+F(1, 6*n*n)) and outside(posts(n)) == 2000+10000*(F(1, 3)+F(1, 2*n)+F(1, 6*n*n))
        assert inside(posts(n)) < TRUE < outside(posts(n))
    sq = [sum(F(k, n)**2 for k in r)/n for n in (4, 10) for r in (range(n), range(1, n+1))]
    assert sq == [F(14, 64), F(30, 64), F(285, 1000), F(385, 1000)]
    slant = lambda x: 20+F(x)                                                                              # noqa: E731  puzzle 2
    assert (inside(posts(4), slant), outside(posts(4), slant)) == (5750, 8250) and (5750+8250)/2 == 7000 == 100*(20+120)/2
    print('ok')
