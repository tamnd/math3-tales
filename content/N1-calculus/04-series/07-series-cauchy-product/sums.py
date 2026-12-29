"""The sums of N1 4.7: the hay of all the evenings, three ways through the table, the puzzles and the two cards."""
from fractions import Fraction as F
from math import isclose, sqrt


def evening(a, b, n):
    """The slanted line number n, counted from 1: lot i begins with a^i, and each evening is b times the one before."""
    return sum(a**i*b**(n-1-i) for i in range(n))


H, T = F(1, 2), F(1, 3)

# Oliver multiplies line by line
assert [H**k*H**k for k in range(4)] == [1, F(1, 4), F(1, 16), F(1, 64)]
assert 1/(1-F(1, 4)) == F(4, 3) and isclose(sum(.25**k for k in range(40)), 4/3)

# the lots of sheep and of hay
assert sum((20, 10, 5, 2.5)) == 37.5 and sum(40*H**k for k in range(1, 40)) < 40 and 20+10+5+2.5+1.25 < 40
assert 1+19 == 20 and 6-4 == 2 and 2**13 == 8192 == 16384//2

# the table, evening by evening
hay = [evening(H, H, n) for n in range(1, 12)]
assert hay[:7] == [1, 1, F(3, 4), H, F(5, 16), F(3, 16), F(7, 64)] and all(v == n*H**(n-1) for n, v in enumerate(hay, 1))
totals = [sum(hay[:n]) for n in range(1, 12)]
assert totals[:3] == [1, 2, F(11, 4)] and [round(float(v), 2) for v in totals[3:7]] == [3.25, 3.56, 3.75, 3.86] and round(float(totals[6]), 3) == 3.859
assert all(v == 4-F(n+2)/2**(n-1) for n, v in enumerate(totals, 1)) and max(totals) < 4
assert [hay[k+1]/hay[k] for k in range(1, 4)] == [F(3, 4), F(2, 3), F(5, 8)]

# row by row, with the place of each row, and in squares
rows = [H**i/(1-H) for i in range(4)]
assert rows == [2, 1, H, F(1, 4)] and rows[0]/(1-H) == 4 == 2*2
square = sum(H**(i+j) for i in range(20) for j in range(20))
assert 0 < 4-square < F(1, 10**5)

# puzzle 1
assert hay[7] == F(8, 128) == F(1, 16) and round(float(totals[7]), 2) == 3.92

# puzzle 2: lots 1/2, evenings 1/3
assert [evening(H, T, n) for n in (1, 2, 3)] == [1, F(5, 6), F(19, 36)] and 1/(1-H) == 2 and 1/(1-T) == F(3, 2) and 2*F(3, 2) == 3
assert isclose(float(sum(evening(H, T, n) for n in range(1, 60))), 3)

# puzzle 3: every second lot brings hay
assert [evening(-H, H, n) for n in range(1, 7)] == [1, 0, F(1, 4), 0, F(1, 16), 0] and 1/(1+H) == F(2, 3) and F(2, 3)*2 == F(4, 3)

# the play: the number of the whole table and the number of the stair
for a, b, whole, stair in ((H, H, '4.00', '1.33'), (H, T, '3.00', '1.20'), (-H, H, '1.33', '0.80')):
    assert f'{float(1/(1-a)/(1-b)):.2f}' == whole and f'{float(1/(1-a*b)):.2f}' == stair

# the play on paper, six slanted lines with 64 in the corner
paper = [64*v for v in hay[:6]]
assert paper == [64, 64, 48, 32, 20, 12] and sum(paper) == 240 and 64*4 == 256

# not absolutely: the slanted lines of (1 - 1/sqrt 2 + 1/sqrt 3 - ...) with itself do not get small
assert all(sum(1/sqrt((i+1)*(n-i+1)) for i in range(n+1)) >= 1 for n in range(300))

# the cards
assert 1617+50 == 1667
print('4.7: all sums are right')
