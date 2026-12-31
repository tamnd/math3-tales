"""The numbers of P1 2.3: a book of 100 evenings, two coins and three lamps on the stairs. All chances are exact, and the coins are tried in all cases."""
from fractions import Fraction as F
from itertools import product

# (cat on the wall, lamp on): evenings
SUMMER = {(1, 1): 18, (1, 0): 12, (0, 1): 42, (0, 0): 28}
WINTER = {(1, 1): 28, (1, 0): 2, (0, 1): 32, (0, 0): 38}
LAMP = F(9, 10)


def cat(book):
    return F(book[1, 1] + book[1, 0], sum(book.values()))


def lamp(book):
    return F(book[1, 1] + book[0, 1], sum(book.values()))


def lamp_if(book, c):
    return F(book[c, 1], book[c, 1] + book[c, 0])


COINS = [a + b for a, b in product('HT', repeat=2)]
EVENTS = {'alice': {c for c in COINS if c[0] == 'H'}, 'oliver': {c for c in COINS if c[1] == 'H'}, 'agree': {c for c in COINS if c[0] == c[1]}}


def chance(*names):
    return F(sum(all(c in EVENTS[n] for n in names) for c in COINS), 4)


if __name__ == '__main__':
    for book in (SUMMER, WINTER):
        assert sum(book.values()) == 100 and cat(book) == F(3, 10) and lamp(book) == F(6, 10)
    assert lamp_if(SUMMER, 1) == lamp_if(SUMMER, 0) == F(6, 10) and F(18, 60) == F(3, 10) and F(6, 10) * F(3, 10) == F(18, 100)
    for c, l in SUMMER:  # each of the four fields follows the product rule
        assert F(SUMMER[c, l], 100) == (cat(SUMMER) if c else 1 - cat(SUMMER)) * (lamp(SUMMER) if l else 1 - lamp(SUMMER))
    assert round(float(lamp_if(WINTER, 1)), 2) == .93 and round(float(lamp_if(WINTER, 0)), 2) == .46 and F(28, 100) != F(18, 100)
    assert F(6, 10) * F(4, 10) == F(24, 100)  # lamp on and lamp off: together 0, the product is not
    # the coins
    assert all(chance(n) == F(1, 2) for n in EVENTS)
    assert chance('alice', 'oliver') == chance('alice', 'agree') == chance('oliver', 'agree') == F(1, 4)
    assert chance('alice', 'oliver', 'agree') == F(1, 4) != F(1, 8)
    # the stairs: all eight cases of three separate lamps
    weight = {k: LAMP ** sum(k) * (1 - LAMP) ** (3 - sum(k)) for k in product((0, 1), repeat=3)}
    assert sum(weight.values()) == 1 and weight[1, 1, 1] == F(729, 1000) and weight[0, 0, 0] == F(1, 1000) and 1 - weight[0, 0, 0] == F(999, 1000)
    assert F(1, 10) / F(1, 1000) == 100  # one pipe for all three
    # think about it: 0.4, 0.5 and 0.7 for "at least one"
    assert F(4, 10) + F(5, 10) - F(7, 10) == F(2, 10) == F(4, 10) * F(5, 10)
    assert F(1, 6) == F(3, 18) and F(5, 36) != F(3, 18)  # two dice: sum 7 and sum 8, first die even
