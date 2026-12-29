"""Every number of N1 4.6 that a reader can check. The two sheets, the pieces of Alice, the slips of Oliver, the puzzles and the cards."""
from fractions import Fraction as F
from itertools import accumulate, islice
from math import isclose, log


def shepherd():
    """The years in the order of the shepherd: one of the valley, and then two of the mason."""
    k = 1
    while True:
        yield from (2*k-1, 4*k-2, 4*k)
        k += 1


pay = lambda n: F(100, n) if n % 2 else F(-100, n)
hers, his = list(range(1, 30001)), list(islice(shepherd(), 30000))
A, B = [list(accumulate(float(pay(n)) for n in years)) for years in (hers, his)]
two = lambda xs: [round(float(x), 2) for x in xs]
assert two(map(pay, hers[:6])) == [100, -50, 33.33, -25, 20, -16.67] and two(A[:6]) == [100, 50, 83.33, 58.33, 78.33, 61.67]
assert two(map(pay, his[:6])) == [100, -50, -25, 33.33, -16.67, -12.5] and two(B[:6]) == [100, 50, 25, 58.33, 41.67, 29.17]
assert round(100*log(2), 2) == 69.31 and round(50*log(2), 2) == 34.66
assert abs(A[-1]-100*log(2)) < .01 and abs(B[-1]-50*log(2)) < .01
line = {n: i for i, n in enumerate(his, 1)}
assert [line[n] for n in (3, 8, 20, 99, 100)] == [4, 6, 15, 148, 75]
assert len(line) == len(his) and all(n in line for n in range(1, 20001))      # each year stands there, and only once
# scissors
for k in range(1, 2000):
    a, b, c = (pay(n) for n in his[3*k-3:3*k])
    assert a+b == a/2 == pay(2*k-1)/2 and c == pay(2*k)/2
assert two([50, 25, F(100, 3)-F(50, 3), 12.5, 10, F(25, 3)]) == [50, 25, 16.67, 12.5, 10, 8.33]
assert [sum(n % 2 for n in his[:m]) for m in (30, 3000)] == [10, 1000]


def slips(goal, n):
    """The rule of Oliver, as a row of ups and downs, and the total after n slips."""
    total, i, j, row = 0., 0, 0, ''
    for _ in range(n):
        if total <= goal: total, i, row = total+100/(2*i+1), i+1, row+'+'
        else: total, j, row = total-50/(j+1), j+1, row+'-'
    return row, total


assert slips(150, 15)[0] == '+++-+++++-+++++' and slips(0, 50)[0] == '+----'*10
assert all(abs(slips(goal, 200000)[1]-goal) < .02 for goal in (0, 50, 150))
assert isclose(log(2)+log(1/4)/2, 0, abs_tol=1e-12)                           # one up and four down comes to nothing exactly
assert 12+12 == 24 and 90-1 == 89
# the puzzles
assert line[51] == 3*25+1 == 76 and line[50] == 38 and 51 == 2*26-1 and 50 == 2*25
halves = [100*(-1)**k/2**k for k in range(60)]
assert isclose(sum(halves), 200/3) and isclose(sum(map(abs, halves)), 200)
assert sum(100/n for n in range(1, 10**6, 2)) > 700
# where the story is not quite true
assert round(A[99], 2) == 68.82
# the play
up, down = [100/4**i for i in range(30)], [50/4**i for i in range(30)]
assert isclose(sum(up), 400/3) and isclose(sum(down), 200/3) and 100-sum(down) > 0 and sum(up) < 150 and 100-50+25-sum(down[1:]) > 50
assert [round(60/n, 2) for n in (1, 3, 5, 7, 9)] == [60, 20, 12, 8.57, 6.67] and [60/n for n in (2, 4, 6, 8, 10)] == [30, 15, 10, 7.5, 6]
# the cards: with 100 dollars, one payment falls short in the one order and ten in the other
short = lambda bills: sum(100-t < 0 for t in accumulate(bills))
assert short([9.9]*10+[100]) == 1 and short([100]+[9.9]*10) == 10 and 1837-1827 == 10
print('4.6: all sums are right')
