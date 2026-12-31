"""The shelf of F1 4.5: three evenings, the boxes (0, 1/n), the nail in the wall, and the cloth."""
from fractions import Fraction as F
from math import ceil

GUESTS = ['baker', 'postman', 'tuner', 'aunt', 'gardener', 'sweep']
EVENINGS = {'Sun': {'baker', 'postman'}, 'Mon': {'postman', 'tuner', 'aunt'}, 'Tue': {'tuner', 'aunt', 'gardener', 'sweep'}}


def inside(x, n):
    """Is the place x in box n, the interval (0, 1/n)?"""
    return 0 < x < F(1, n)


def first_out(x):
    """The first box that does not hold x."""
    return ceil(1 / F(x))


if __name__ == '__main__':
    sun, mon, tue = EVENINGS.values()
    assert sun | mon | tue == set(GUESTS) and not sun & mon & tue and sun & mon == {'postman'} and mon & tue == {'tuner', 'aunt'} and not sun & tue
    free = [{'Mon', 'Tue'}, {'Tue', 'Wed'}, {'Mon', 'Wed'}]
    assert all(a & b for a in free for b in free) and not free[0] & free[1] & free[2]
    # the beads: a place is in the boxes before 1/x, and in none from there on
    for x, n in ((F(3, 10), 4), (F(1, 4), 4), (F(1, 100), 100), (F(1, 10 ** 6), 10 ** 6)):
        assert first_out(x) == n and inside(x, n - 1) and not inside(x, n)
    assert inside(F(1, 100), 1) and all(inside(F(1, 100), n) for n in range(1, 100)) and not any(inside(F(1, 100), n) for n in range(100, 300))
    for q in range(1, 40):
        for p in range(1, q):
            assert not inside(F(p, q), q) and F(1, q) <= F(p, q)
    # each finite part has a common place
    for big in (1, 10, 1000):
        x = F(1, 2 * big)
        assert inside(x, big) and (big > 60 or all(inside(x, n) for n in range(1, big + 1)))
    # box widths in the text
    assert 100 * F(1, 40) == F(5, 2) and 1000 * F(1, 1000) == 1
    # the nail at 0 is in each [0, 1/n], and the cloth (1/n, 1] reaches each x > 0
    assert all(0 <= 0 <= F(1, n) for n in range(1, 100))
    for x in (F(1), F(1, 2), F(1, 50)):
        n = int(1 / x) + 1
        assert F(1, n) < x <= 1
    assert not any(F(1, n) < 0 for n in range(1, 100))
    # the questions at the end
    boxes = {n: {n, n + 1} for n in range(50)}
    assert set().union(*boxes.values()) == set(range(51)) and boxes[3] & boxes[4] == {4} and not boxes[0] & boxes[2]
