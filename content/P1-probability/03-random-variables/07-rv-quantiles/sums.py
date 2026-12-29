"""The numbers of P1 3.7: heights are thrown, and the two curves are read backwards. Marks 1 to 100 on the lid."""
import random
from fractions import Fraction as F
from math import comb, exp, isclose, log

BACK = F(29, 6)                                         # hours from 4.10 to nine o'clock
STAIRS = [F(sum(comb(8, j) for j in range(k + 1)), 256) for k in range(9)]


def rope(t):
    return F(0) if t < 0 else min((1 + F(t)) / 4, F(1))


def ship(mark):
    """Hours after 4.10, read backwards from the height mark/100."""
    return max(F(0), 4 * F(mark, 100) - 1)


def people(mark):
    return next(n for n, h in enumerate(STAIRS) if h >= F(mark, 100))


def trips(n, room):
    return max(1, -(-n // room))


def home(mark, crowd, room):
    """Hours after 4.10 at which the last lamp is back."""
    return ship(mark) + trips(people(crowd), room)


def clock(hours):
    m = 250 + int(hours * 60 + F(1, 2))
    return f'{m//60}.{m%60:02d}'


def evenings(seed):
    r = random.Random(seed)
    return [(70, 78), (90, 88)] + [(r.randint(1, 100), r.randint(1, 100)) for _ in range(18)]


SEED = 567                                              # chosen by the writer: a list like many others, with three late evenings
MARKS = evenings(SEED)                                  # twenty evenings: mark for the ship, mark for the people
LATE = {room: [i for i, (a, b) in enumerate(MARKS) if home(a, b, room) > BACK] for room in (2, 4)}


def gap(marks):
    """The largest distance between the stairs of the sample and the rope."""
    xs, n = sorted(ship(m) for m in marks), len(marks)
    at = [abs(F(sum(x <= y for x in xs), n) - rope(y)) for y in xs]
    before = [abs(F(sum(x < y for x in xs), n) - rope(y)) for y in xs if y > 0]
    return max(at + before)


def late(room):
    """The exact chance to be back after nine."""
    total = F(0)
    for n in range(9):
        w = F(comb(8, n), 256)
        total += w * (1 - rope(BACK - trips(n, room)))
    return total


if __name__ == '__main__':
    assert len(MARKS) == 20 and len(LATE[2]) == 3 and LATE[4] == [] and sum(a <= 25 for a, _ in MARKS) == 5 and MARKS[-1][0] == 25
    # the evenings that the tale tells
    a, b = MARKS[0]
    assert (clock(ship(a)), people(b), clock(home(a, b, 2)), clock(home(a, b, 4))) == ('5.58', 5, '8.58', '7.58')
    a, b = MARKS[1]
    assert (clock(ship(a)), people(b), clock(home(a, b, 2)), clock(home(a, b, 4))) == ('6.46', 6, '9.46', '8.46')
    assert clock(ship(19)) == clock(ship(13)) == clock(ship(25)) == '4.10' and clock(ship(26)) == '4.12' and clock(ship(100)) == '7.10'
    assert [clock(home(*MARKS[i], 2)) for i in LATE[2]] == ['9.46', '9.58', '9.41'] and [clock(home(*MARKS[i], 4)) for i in LATE[2]] == ['8.46', '8.58', '8.41']
    # the exact chances
    assert round(float(late(2)), 3) == .135 and round(float(late(4)), 3) == .015 and round(20 * float(late(2)), 1) == 2.7
    # the real evening: 4.10 and three people
    assert clock(F(trips(3, 2))) == '6.10' and clock(F(trips(3, 4))) == '5.10'
    # the marks of the stairs; nobody can never come on this lid, eight only at mark 100
    counts = [sum(people(k) == n for k in range(1, 101)) for n in range(9)]
    assert counts == [0, 3, 11, 22, 27, 22, 11, 3, 1] and [round(100 * float(h), 1) for h in STAIRS] == [.4, 3.5, 14.5, 36.3, 63.7, 85.5, 96.5, 99.6, 100]
    # the switching rule on a grid
    for k in range(1, 101):
        for m in range(-30, 200, 3):
            t = F(m, 60)
            assert (ship(k) <= t) == (F(k, 100) <= rope(t)) or (k <= 25 and t < 0 and ship(k) > t and F(k, 100) > rope(t))
        for n in range(9):
            assert (people(k) <= n) == (F(k, 100) <= STAIRS[n])
    # medians, and the fourth power of nothing: exponential wait
    assert ship(50) == 1 and people(50) == 4 and isclose(1 - exp(log(1 - .3)), .3) and round(log(2), 3) == .693
    # the sample against the rope
    assert float(gap([a for a, _ in MARKS])) == .09
    # puzzles: mark 45 and mark 10; a die; the fee of 3.6
    assert clock(ship(45)) == '4.58' and clock(ship(10)) == '4.10' and people(37) == 4 and people(36) == 3
    die = [F(k, 6) for k in range(7)]
    assert [next(k for k in range(1, 7) if die[k] >= u) for u in (F(1, 2), F(51, 100))] == [3, 4]
    assert isclose(10 * .3 ** 2, .9) and isclose((.9 / 10) ** .5, .3)
    # the play
    assert [ship(k) * 60 for k in (55, 80, 15, 25)] == [72, 132, 0, 0] and people(70) == 5
    print('P1 3.7: all numbers agree')
