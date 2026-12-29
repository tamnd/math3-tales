"""The numbers of N1 1.8: the cuts, the answers on two ropes, the strips, the puzzles, the ledger and the stake."""
from fractions import Fraction as F
from math import isqrt


def landing(q):
    """Is the fraction q in the cut of the landing?"""
    return q <= 0 or q*q < 2


# The pile: 7/5 and 41/29 are in it, 17/12 and 99/70 are not.
assert [landing(F(*x)) for x in ((7, 5), (41, 29), (17, 12), (99, 70), (3, 2), (5, 4), (1, 1))] == [True, True, False, False, False, True, True]
# It has no largest one: q -> (2q+2)/(q+2) goes up and stays in it, and on the other side it goes down and stays outside.
some = [F(p, q) for q in range(1, 40) for p in range(1, 3*q)]
for q in some:
    r = (2*q+2)/(q+2)
    assert (landing(r) and r > q) if landing(q) else (not landing(r) and r < q)

# The search of Alice: behind 1, before 3/2, behind 5/4. After ten questions between 1 and 2 ten centimetres are left, after seventeen less than a millimetre.
lo, hi, asked = F(1), F(2), []
for _ in range(17):
    m = (lo+hi)/2
    asked.append((m, landing(m)))
    lo, hi = (m, hi) if landing(m) else (lo, m)
assert asked[0] == (F(3, 2), False) and asked[1] == (F(5, 4), True)
assert 9 < 100*100*F(1, 2**10) < 10 and 100*1000*F(1, 2**17) < 1

# The sum of the cuts of 1/2 and 1/3: each q < 5/6 is a sum of two that are too small, and 5/6 is not.
for q in some:
    if q < F(5, 6):
        gap = (F(5, 6)-q)/2
        assert F(1, 2)-gap < F(1, 2) and F(1, 3)-gap < F(1, 3) and (F(1, 2)-gap)+(F(1, 3)-gap) == q
assert F('0.499')+F('0.331') == F('0.83') and F('0.331') < F(1, 3) and F('0.83') < F(5, 6)

# The union: the threads 1/2, 2/3, 3/4 as cuts, put together, are the cut of 1.
for q in some:
    if q < 1: assert any(q < F(n, n+1) for n in range(1, 200))
    else: assert not any(q < F(n, n+1) for n in range(1, 200))

# Puzzle 1: (c) misses -2 but has -1, and (d) has all the smaller ones.
assert (-1)**2 < 2 < (-2)**2 and (-2)**3 < 2
# Puzzle 3: 1.41425 is behind the landing and before 99/70, and the two gloves are 7 millimetres apart.
x = F('1.41425')
assert x*x == F('2.0001030625') and not landing(x) and x < F(99, 70)
root = F(isqrt(2*10**40), 10**20)
assert 7 < (F(99, 70)-root)*100*1000 < F(15, 2)

# The strips: seven questions, 20 and 30 centimetres.
assert F(300, 128) < F(24, 10) and F(200, 128) < F(300, 128) and F(7, 20)*30 == F('10.5')

# The play: the pairs in the second part.
assert root < F('1.415') < F(17, 12) and F(1, 2) < F(3, 5) < F(3, 4)
# The book, the cups and the stake.
assert 11+3 == 14 and 65536 == 2**16 and 1858+14 == 1872 and 1858-1831 == 27
print('N1 1.8 ok')
