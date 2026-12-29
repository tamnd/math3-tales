"""Every number of N1 1.7 that a reader can check. Places are parts of the first length, which is 100 metres."""
from fractions import Fraction as F
from itertools import count, islice
from math import gcd


def thirds(a, b):
    h = (b-a)/3
    return [(a, a+h), (a+h, a+2*h), (a+2*h, b)]


def run(places):
    """The boxes of Alice: always the first third from the left without the place."""
    box, out = (F(0), F(1)), []
    for x in places:
        free = [t for t in thirds(*box) if not t[0] <= x <= t[1]]
        assert free                                                      # at most two of the three can be hit
        box = free[0]; out.append(box)
    return out


def queue():
    """The fractions between 0 and 1 as they stood at the hotel."""
    for q in count(2):
        for p in range(1, q):
            if gcd(p, q) == 1: yield F(p, q)


mine = [F('0.2'), F('0.5'), F('0.35'), F('0.39')]
four = run(mine)
assert four == [(F(1, 3), F(2, 3)), (F(1, 3), F(4, 9)), (F(10, 27), F(11, 27)), (F(30, 81), F(31, 81))]
assert thirds(0, F(1))[0][0] < mine[0] < F(1, 3) and thirds(*four[0])[1][0] < mine[1] < thirds(*four[0])[1][1]
assert thirds(*four[1])[0][0] < mine[2] < thirds(*four[1])[0][1] and thirds(*four[2])[1][0] < mine[3] < thirds(*four[2])[1][1]
assert 3.5 < 100*(four[2][1]-four[2][0]) < 4                             # centimetres on the tape measure

first = list(islice(queue(), 40))
assert first[:5] == [F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4)]
assert 4+2*first.index(F(3, 7))+1 < 39 and 4+2*first.index(F(1, 2))+2 < 10  # page one: 3/7, and the root of 1/2 near the top

digits = ['2000', '5000', '3500', '3900']                                # the trick of the drummer
new = [(int(d[i])-1) % 10 for i, d in enumerate(digits)]
assert new == [1, 9, 9, 9] and F(1, 10)+F(1, 10) == mine[0]                # 0.1 and then nines is 0.2

many = list(islice(queue(), 300))
last = run(many)[-1]
assert all(not last[0] <= x <= last[1] for x in many) and last[1]-last[0] == F(1, 3**300)
half = [(F(0), F(1, 2)), (F(1, 2), F(1))]
assert all(a <= F(1, 2) <= b for a, b in half)                           # two halves are not enough

assert run([*mine, F('0.38')])[-1] == (F(90, 243), F(91, 243)) and 92 < F('0.38')*243 == F('92.34') < 93   # puzzle 1
assert run([F(1, n) for n in range(1, 30)])[:2] == [(0, F(1, 3)), (0, F(1, 9))]                              # puzzle 2
assert all(a == 0 for a, _ in run([F(1, n) for n in range(1, 30)]))

slope = ['314159', '271828', '145092', '577215', '161803', '500005']       # figure 5
free = ''.join('6' if d[i] == '5' else '5' for i, d in enumerate(slope))
assert free == '556556' and all(free[i] != d[i] for i, d in enumerate(slope))
assert free not in slope and not set(free) & set('09')
assert [i for i in range(1, 121) if i in (1, 2, 6, 24, 120)] == [1, 2, 6, 24, 120]
