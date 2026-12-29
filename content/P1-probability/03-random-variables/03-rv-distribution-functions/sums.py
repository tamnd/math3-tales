"""Checks each number of P1 3.3: forty lines of the ferry book, the rope on seven pegs, the windows and the puzzles."""
from fractions import Fraction as F

BOOK = [0] * 10 + [6 * k for k in range(1, 31)]        # minutes late: ten times on time, then one every six minutes
PEGS = [30 * k for k in range(7)]                      # minutes after 4.10


def by(m): return sum(t <= m for t in BOOK)


def rope(t):
    """The chance that the ship is in at most t hours after 4.10."""
    return F(0) if t < 0 else F(1) if t >= 3 else (1 + F(t)) / 4


def before(t): return F(0) if t <= 0 else rope(t) if t <= 3 else F(1)


def window(a, b): return rope(b) - before(a)           # both ends belong to it


def clock(m): return f'{(250 + m) // 60}.{(250 + m) % 60:02d}'


if __name__ == '__main__':
    assert len(BOOK) == 40 and max(BOOK) == 180 and [clock(p) for p in PEGS] == ['4.10', '4.40', '5.10', '5.40', '6.10', '6.40', '7.10']
    assert [by(p) for p in PEGS] == [10, 15, 20, 25, 30, 35, 40] and all(F(by(p), 40) == rope(F(p, 60)) for p in PEGS)
    # Oliver's list of minutes: thirty lonely ones, and nothing else beside 4.10
    assert sum(BOOK.count(m) == 1 for m in range(181)) == 30 and sum(BOOK.count(m) == 0 for m in range(181)) == 150
    # seven moments make 21 windows
    assert 7 * 6 // 2 == 21
    # the people at the window
    assert rope(1) == F(1, 2) and 1 - rope(2) == F(1, 4) and rope(2) - rope(1) == F(1, 4) and rope(F(5, 2)) - rope(1) == F(3, 8)
    assert rope(F(1, 2)) == F(3, 8)
    # the jump
    assert before(0) == 0 and rope(0) == F(1, 4) == window(0, 0) and window(1, 1) == 0 and window(0, 1) == F(1, 2) != rope(1) - rope(0) == F(1, 4)
    # the shirts: half at 5.10, and then two fifths
    assert F(2, 5) < rope(1) < rope(F(5, 4)) == F(9, 16)
    # puzzles: the noon guests of 3.1; the largest of two dice; which rope is possible
    stairs = [F(1, 8), F(4, 8), F(7, 8), F(1)]
    assert stairs[1] == F(1, 2) and stairs[1] - stairs[0] == F(3, 8)
    big = [F(k * k, 36) for k in range(1, 7)]
    assert big == [F(sum(max(a, b) <= k for a in range(1, 7) for b in range(1, 7)), 36) for k in range(1, 7)] and big[3] - big[2] == F(7, 36)
    assert rope(F(7, 5)) == F(3, 5) and clock(84) == '5.34'
    # the play, in steps of a quarter of an hour
    q = {(a, b): window(F(a, 4), F(b, 4)) for a in range(13) for b in range(a, 13)}
    assert [k for k, v in q.items() if k[0] == 0 and v == F(1, 2)] == [(0, 4)]
    assert all(b - a == 6 for (a, b), v in q.items() if v == F(3, 8) and a > 0) and q[0, 2] == F(3, 8)
    assert min(b - a for (a, b), v in q.items() if v == F(3, 8)) == 2
    assert [k for k, v in q.items() if v == F(1, 4) and k[1] - k[0] < 4] == [(0, 0)]
    print('P1 3.3: all numbers agree')
