"""Every number of N1 3.3 that a reader can check, and the gull of the play. The gull lands near 64/3 metres and near 16/3 metres again and again."""
from fractions import Fraction as F
from math import sqrt

CRACK, STUD, LAST = 64 / 3, 16 / 3, 118


def gull(n):
    """The place of landing n in the play, in metres from the left end."""
    r, k = n % 6, n // 6 + 1
    way = (-1) ** k
    if n <= LAST and r in (1, 3, 4, 5):
        return 36 + n * 377 % 610 / 610 * 14 + n / 10000        # the crusts of the baker, and then no more
    if r == 0:
        return CRACK + way * 10 / k
    if r == 2:
        return STUD + way * 5 / k
    return STUD + way * 4.6 / sqrt(k + .4) if r == 4 else CRACK - way * 9 / sqrt(k + r / 7)


def halves(crack):
    """The pieces that hold the crack: seven cuts of the wall."""
    a, b, out = F(0), F(64), []
    for _ in range(7):
        m = (a + b) / 2
        a, b = (a, m) if crack < m else (m, b)
        out.append((a, b))
    return out


KEPT = halves(CRACK)
assert KEPT == [(0, 32), (16, 32), (16, 24), (20, 24), (20, 22), (21, 22), (21, F(43, 2))] and round(CRACK, 3) == 21.333
assert F(64, 2 ** 7) == F(1, 2) and halves(STUD)[-1] == (5, F(11, 2)) and halves(STUD)[1] == (0, 16)
number = [11204, 11310, 11466, 11702, 11815, 11940, 11987]
red = [29.870, 17.406, 23.115, 20.482, 21.790, 21.121, 21.341]
assert number == sorted(set(number)) and all(a <= x <= b for x, (a, b) in zip(red, KEPT, strict=True))   # each later than the one before, each in its piece
assert 4100 + 7900 == 12000 and 7900 / 4100 > 1.9 and number[-1] <= 12000
assert 11 * 365 * 3 > 12000 > 11 * 365 * 2.9                # a good three landings a day
assert 4 * 365 * 3 < 6400 < 12000 < 64000                   # centimetres and millimetres on the wall
assert -(-64 // 5) == 13                                    # five metres a day
assert (24 * 2 + 19) - (24 * 1 + 3) == 40                   # from Tuesday at three in the morning to Wednesday at seven in the evening
land = [gull(n) for n in range(1, 3001)]
assert len(set(land)) == len(land) and all(0 < x < 64 for x in land)                         # never twice at the same place
assert all(x < 32 for x in land[LAST:]) and sum(x > 32 for x in land[:LAST]) > LAST / 2      # many on the right, and then over
for a, b in KEPT + halves(STUD):
    assert sum(a <= x <= b for x in land[2000:]) > 100                                       # in each of these pieces it goes on
assert [F((-1) ** n * (n + 1), n) for n in (2, 4, 6)] == [F(3, 2), F(5, 4), F(7, 6)]
