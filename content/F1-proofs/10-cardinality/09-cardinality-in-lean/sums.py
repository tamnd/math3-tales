"""Rules on one line, the list f of patterns and the opposite pattern, and five things in four places, for F1 10.9."""
from itertools import product

PAGES, PER_PAGE = 100, 50
BOOK = ['10110100', '10101010', '01101101', '00110101', '10010010', '11111111', '00000000', '10000000']


def f(page, beat):
    """The drummer's book as a rule with two slots. The pages here are an example."""
    return BOOK[page][beat] == '1'


def opposite(n):
    return not f(n, n)


def surjective(rows, n):
    """Does each pattern with n beats stand among the rows?"""
    return set(product((False, True), repeat=n)) <= set(rows)


if __name__ == '__main__':
    evens = [2 * n for n in range(PAGES * PER_PAGE)]
    assert evens[-1] == 9998 and evens[500] == 1000
    assert 900 % 3 == 0 and 901 % 3 != 0
    for k in range(8):
        assert opposite(k) != f(k, k)
    # small copies of the theorem: n rows with n beats never contain each pattern
    for n in (1, 2, 3):
        for rows in product(product((False, True), repeat=n), repeat=n):
            assert not surjective(rows, n)
            assert tuple(not rows[k][k] for k in range(n)) not in rows
    # five things in four places always share, four in five need not
    assert all(len(set(g)) < 5 for g in product(range(4), repeat=5))
    assert any(len(set(g)) == 4 for g in product(range(5), repeat=4))
    print('ok')
