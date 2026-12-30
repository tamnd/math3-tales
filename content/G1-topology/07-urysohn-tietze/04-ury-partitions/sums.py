"""The numbers of tale 7.4. The wall is the interval from 0 to 12, one unit is the 3 m from pillar to pillar."""
from fractions import Fraction as F

WALL = 12
CENTRES = (1, 3, 5, 7, 9, 11)
REACH = F(14, 5)  # painter i can work at all places that are nearer to his pillar than this
FULL, OUT = F(1), F(5, 2)  # his brush is full up to the distance 1 and 0 from the distance 5/2 on
SHOW = [F(1), F(2), F(5, 2), F(3), F(7, 2)]
SEAM = [F(9, 2), F(5), F(11, 2), F(6), F(13, 2), F(7), F(15, 2)]
FAIR = [F(41, 10), F(43, 10), F(57, 10), F(59, 10), F(61, 10), F(63, 10), F(77, 10), F(79, 10)]

PAINTER2 = [(.2, 5.8), (1.2, 4), (1.5, 3.6)]  # his large, middle and small region after both rounds


def near(x):
    """The painters whose region contains x."""
    return [i for i, c in enumerate(CENTRES) if abs(x - c) < REACH]


def fair_green(x):
    """The green part if all painters who can reach x get equal shares. Painters 4, 5 and 6 have green."""
    who = near(x)
    return F(sum(i >= 3 for i in who), len(who))


def brush(i, x):
    return min(F(1), max(F(0), (OUT - abs(x - CENTRES[i])) / (OUT - FULL)))


def shares(x):
    all_ = [brush(i, x) for i in range(6)]
    return [b / sum(all_) for b in all_]


def green(x):
    return sum(shares(x)[3:])


def phi(x):
    """Handbook, 04-ury-partitions: X = [0, 3], U_1 = [0, 2), U_2 = (1, 3]."""
    return min(F(1), max(F(0), F(7, 2) - 2 * x))


if __name__ == '__main__':
    grid = [F(k, 100) for k in range(100 * WALL + 1)]
    assert WALL * 3 == 36
    assert all(1 <= len(near(x)) <= 3 for x in grid)
    assert [near(x) for x in FAIR] == [[1, 2], [1, 2, 3], [1, 2, 3], [2, 3], [2, 3], [2, 3, 4], [2, 3, 4], [3, 4]]
    assert [fair_green(x) for x in FAIR] == [0, F(1, 3), F(1, 3), F(1, 2), F(1, 2), F(2, 3), F(2, 3), 1]
    # the brushes: at each place at least one is full, and the shares add up to 1
    assert all(max(brush(i, x) for i in range(6)) == 1 and sum(shares(x)) == 1 for x in grid)
    # each brush stops before the edge of its region: the closed set |x - c| <= 5/2 lies in |x - c| < 14/5
    assert OUT < REACH and all(brush(i, x) == 0 for i in range(6) for x in grid if abs(x - CENTRES[i]) >= OUT)
    assert [[brush(i, x) for i in range(3)] for x in SHOW] == [
        [1, F(1, 3), 0], [1, 1, 0], [F(2, 3), 1, 0], [F(1, 3), 1, F(1, 3)], [0, 1, F(2, 3)]]
    assert [[shares(x)[i] for i in range(3)] for x in SHOW] == [
        [F(3, 4), F(1, 4), 0], [F(1, 2), F(1, 2), 0], [F(2, 5), F(3, 5), 0], [F(1, 5), F(3, 5), F(1, 5)], [0, F(3, 5), F(2, 5)]]
    # the seam at pillar 6
    assert [green(x) for x in SEAM] == [0, F(1, 5), F(2, 5), F(1, 2), F(3, 5), F(4, 5), 1]
    # a share that is 0 at the edge of the region only: share t, paint 1/t, product 1 for each t > 0
    assert all(F(1, k) * k == 1 for k in range(1, 100))
    # both rounds: middle regions [0, 2), (1.2, 4), (3.2, 6), then painter 1 stops at 1.8, so painter 2 must keep 1.8 to 3.2
    assert .2 < 1.2 < 1.5 < 1.8 < 3.2 < 3.6 < 4 < 5.8
    # only painter 1 reaches the places from 0 to 0.2. If he stops at 2, only painter 2 reaches the places from 2 to 2.2
    assert CENTRES[1] - REACH == F(1, 5) and CENTRES[2] - REACH == F(11, 5)
    # question 1 and question 3
    assert phi(F(3, 2)) == F(1, 2) and phi(F(5, 4)) == 1 and phi(F(7, 4)) == 0
    # the evenly spaced brushes of the history note: 1 - |x - k|
    assert all(sum(max(F(0), 1 - abs(x - k)) for k in range(-1, WALL + 2)) == 1 for x in grid)
    print('ok')
