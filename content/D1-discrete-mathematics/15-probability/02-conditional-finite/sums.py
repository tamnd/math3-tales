"""The sums of D1 15.2: the book of 1000 mornings with the needle, three places, and the ends of a tree."""
from fractions import Fraction as F
from itertools import product

BOOK = {('rain', 'fallen'): 90, ('rain', 'high'): 10, ('dry', 'fallen'): 180, ('dry', 'high'): 720}
FALLEN = sum(n for (_, needle), n in BOOK.items() if needle == 'fallen')
HIGH = 1000 - FALLEN
RAIN, BEFORE_RAIN, BEFORE_DRY = F(1, 10), F(9, 10), F(2, 10)
PLACES = {'desert': F(1, 100), 'city': RAIN, 'sea': F(1, 2)}


def ends(rain):
    """The two ends at which the needle has fallen: with rain, and dry."""
    return rain * BEFORE_RAIN, (1 - rain) * BEFORE_DRY


def after_fall(rain):
    wet, dry = ends(rain)
    return wet / (wet + dry)


if __name__ == '__main__':
    assert sum(BOOK.values()) == 1000 and FALLEN == 270 and HIGH == 730
    assert F(90, 100) == BEFORE_RAIN and F(180, 900) == BEFORE_DRY
    assert F(BOOK['rain', 'fallen'], FALLEN) == F(1, 3) == F('0.09') / F('0.27')
    assert F(BOOK['rain', 'high'], HIGH) == F(1, 73) and round(1 / 73, 3) == .014
    assert BOOK['rain', 'fallen'] + BOOK['dry', 'high'] == 810
    tree = [RAIN * BEFORE_RAIN, RAIN * (1 - BEFORE_RAIN), (1 - RAIN) * BEFORE_DRY, (1 - RAIN) * (1 - BEFORE_DRY)]
    assert tree == [F('0.09'), F('0.01'), F('0.18'), F('0.72')] and sum(tree) == 1 and tree[0] + tree[2] == F('0.27')
    assert ends(F(1, 2)) == (F('0.45'), F('0.10')) and after_fall(F(1, 2)) == F(9, 11) and round(9 / 11, 2) == .82
    assert ends(F(1, 100)) == (F('0.009'), F('0.198')) and after_fall(F(1, 100)) == F(1, 23) and round(1 / 23, 2) == .04
    assert [round(float(after_fall(p)), 2) for p in PLACES.values()] == [.04, .33, .82]
    # Think about it
    assert F(720, 730) == F(72, 73) and round(72 / 73, 3) == .986
    pairs = list(product(range(1, 7), repeat=2))
    ten, six = [p for p in pairs if sum(p) >= 10], [p for p in pairs if 6 in p]
    both = [p for p in ten if p in six]
    assert (len(both), len(ten), len(six)) == (5, 6, 11)
    print('ok')
