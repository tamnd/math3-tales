"""Each number of S5 2.5."""
from fractions import Fraction as F

CAKE = 60


def where(top, bottom):
    """Before the cat, under him or behind him: only by comparing the number above with one and two times the number below."""
    return 'before' if top < bottom else 'under' if bottom < top < 2 * bottom else 'behind' if top > 2 * bottom else 'nail'


if __name__ == '__main__':
    assert [where(3, 5), where(3, 2), where(7, 3)] == ['before', 'under', 'behind']
    assert [F(*p) * CAKE for p in ((3, 5), (3, 2), (7, 3))] == [36, 90, 140]
    assert (1 - F(99, 100)) * CAKE * 10 == 6 and where(99, 100) == 'before' and F(300, 100) == 3
    home = [(5, 2), (2, 3), (7, 4), (99, 100), (3, 2), (1, 4), (7, 3), (5, 4)]
    lie = [sorted(F(*p) for p in home if where(*p) == w) for w in ('before', 'under', 'behind')]
    assert lie == [[F(1, 4), F(2, 3), F(99, 100)], [F(5, 4), F(3, 2), F(7, 4)], [F(7, 3), F(5, 2)]]
    assert where(5, 6) == 'before' and 1 - F(5, 6) == F(1, 6) and where(100, 99) == 'under' and F(100, 99) - 1 == F(1, 99)
    assert 5 - 2 == 3 and 5 - 8 == -3
