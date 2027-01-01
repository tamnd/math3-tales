"""The two pairs of tale A2 11.2, and the endless ledger over the clock with two hours."""
from fractions import Fraction as F
from itertools import product

OLIVER, ALICE = ((2, 4), (3, 1)), ((1, 2), (6, 2))
FEES = ((1, 4), (2, 5))


def table(v, w):
    return tuple(tuple(a * b for b in w) for a in v)


def bill(card, t):
    return sum(c * n for a, b in zip(card, t, strict=True) for c, n in zip(a, b, strict=True))


def turn(t):
    return tuple(zip(*t, strict=True))


def add(v, w):
    return tuple(a + b for a, b in zip(v, w, strict=True))


def scale(c, v):
    return tuple(c * a for a in v)


def column(t):
    """The way in which the office upstairs keeps a ticket."""
    return tuple(n for line in t for n in line)


TICKET = table(*OLIVER)


def rank2(rows):
    """The rank over the field with the numbers 0 and 1. A row is a whole number whose bits are its entries."""
    seen = {}
    for r in rows:
        while r and (top := r.bit_length()) in seen:
            r ^= seen[top]
        if r:
            seen[r.bit_length()] = r
    return len(seen)


def ledger():
    """Pages and slips for V = W = pairs of numbers from the clock with two hours."""
    bags = list(product((0, 1), repeat=2))
    page = {p: 1 << k for k, p in enumerate(product(bags, bags))}

    def plus(a, b):
        return tuple((x + y) % 2 for x, y in zip(a, b, strict=True))
    slips = [page[plus(a, b), w] ^ page[a, w] ^ page[b, w] for a in bags for b in bags for w in bags]
    slips += [page[v, plus(a, b)] ^ page[v, a] ^ page[v, b] for a in bags for b in bags for v in bags]
    slips += [page[(0, 0), w] for w in bags] + [page[v, (0, 0)] for v in bags]   # the number 0 moved out of a bag
    return len(page), rank2(slips)


if __name__ == '__main__':
    assert TICKET == table(*ALICE) == ((6, 2), (12, 4))
    assert sum(OLIVER[0]) * sum(OLIVER[1]) == sum(ALICE[0]) * sum(ALICE[1]) == sum(column(TICKET)) == 24
    assert scale(2, ALICE[0]) == OLIVER[0] and scale(2, OLIVER[1]) == ALICE[1]
    assert scale(2, table(ALICE[0], OLIVER[1])[0]) == TICKET[0] and table((1, 2), (3, 1)) == ((3, 1), (6, 2))
    assert [add(*p) for p in (OLIVER, ALICE)] == [(5, 5), (7, 4)]
    assert bill(FEES, TICKET) == 58 == 6 + 8 + 24 + 20
    assert table((3, 1), (2, 4)) == table((6, 2), (1, 2)) == turn(TICKET) == ((6, 12), (2, 4))
    assert table((-1, -2), (-6, -2)) == TICKET
    assert table((F(1, 2), 1), (12, 4)) == table((20, 40), (F(3, 10), F(1, 10))) == TICKET
    assert table((5, 10), (F(6, 5), F(2, 5))) == TICKET
    # the rules, tried on many bags
    small = list(product(range(-2, 3), repeat=2))
    for a, b, w in product(small, repeat=3):
        assert table(add(a, b), w) == tuple(add(p, q) for p, q in zip(table(a, w), table(b, w), strict=True))
    pages, slips = ledger()
    assert (pages, slips, pages - slips) == (16, 12, 4) and 2 ** 16 == 65536 and 2 ** 4 == 16
    # orders divided by the size of the slips: the tickets are the 16 tables with four entries 0 or 1
    assert 2 ** pages // 2 ** slips == len(set(product((0, 1), repeat=4))) == 16
    # a number and an arrow
    assert table((3,), (1, 2)) == table((1,), (3, 6)) == ((3, 6),)
    assert column(TICKET) == (6, 2, 12, 4)
    # exercises
    assert table((2, 1), (1, -1)) == ((2, -2), (1, -1))
    assert table((-2, -1), (-1, 1)) == ((2, -2), (1, -1))
    print('ok')
