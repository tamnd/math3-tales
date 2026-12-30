"""The numbers of tale 2.1: two postmen on a street, and all maps of a house with three rooms."""
from fractions import Fraction as F
from itertools import product

# ---- the street. A day is a list of straight pieces (start, end, place at the start, speed). The end of a piece is the start of the next one.
HONEST = [(F(0), F(2), F(0), F(1)), (F(2), F(3), F(2), F(0)), (F(3), F(5), F(2), F(2))]
QUICK = [(F(0), F(2), F(0), F(1)), (F(2), F(4), F(4), F(1))]


def place(day, t):
    for a, b, start, speed in reversed(day):
        if t >= a:
            return start + speed * (t - a)
    raise ValueError(t)


def lands(day, low, high):
    """The times at which the postman is strictly between the places low and high: a list of (a, a is in, b, b is in)."""
    out = []
    for a, b, start, speed in day:
        last = b == day[-1][1]
        if speed == 0:
            if low < start < high:
                out.append((a, True, b, last))
            continue
        s, e = max(a, a + (low - start) / speed), min(b, a + (high - start) / speed)
        if s < e:
            out.append((s, low < place(day, s) < high, e, last and e == b and low < start + speed * (b - a) < high))
    joined = out[:1]
    for piece in out[1:]:
        if piece[0] == joined[-1][2] and piece[1]:
            joined[-1] = joined[-1][:2] + piece[2:]
        else:
            joined.append(piece)
    return joined


# ---- the house: kitchen a, landing b, attic c, and the sets of rooms that one can rent
ROOMS = 'abc'
RENT = [frozenset(''), frozenset('a'), frozenset('ab'), frozenset('abc')]
ORDERS = {'swap': 'bac', 'down': 'aab', 'over': 'acc'}   # where the doll of a, b, c sleeps tonight


def back(order, target):
    return frozenset(r for r, bed in zip(ROOMS, order, strict=True) if bed in target)


def continuous(order, source=RENT, target=RENT):
    return all(back(order, v) in source for v in target)


if __name__ == '__main__':
    assert lands(HONEST, F(1, 2), F(3, 2)) == [(F(1, 2), False, F(3, 2), False)]
    assert lands(HONEST, F(3, 2), F(5, 2)) == [(F(3, 2), False, F(13, 4), False)]
    assert lands(HONEST, F(7, 2), F(9, 2)) == [(F(15, 4), False, F(17, 4), False)]
    assert lands(QUICK, F(1, 2), F(3, 2)) == [(F(1, 2), False, F(3, 2), False)]
    assert lands(QUICK, F(3, 2), F(5, 2)) == [(F(3, 2), False, F(2), False)]
    assert lands(QUICK, F(7, 2), F(9, 2)) == [(F(2), True, F(5, 2), False)]           # the fault: 2 is in, and nothing before it
    assert lands(QUICK, F(3, 2), F(9, 2)) == [(F(3, 2), False, F(5, 2), False)]       # a larger set hides the fault
    assert place(HONEST, 5) == place(QUICK, 4) == 6
    assert {place(HONEST, F(9, 4)), place(HONEST, F(11, 4))} == {2}                   # lunch: an open piece of time goes to one point
    # the house
    assert back('bac', 'a') == {'b'} and not continuous('bac')
    assert back('aab', 'a') == {'a', 'b'} and back('aab', 'ab') == set('abc') and continuous('aab')
    assert back('acc', 'a') == {'a'} == back('acc', 'ab') and continuous('acc')
    good = [''.join(o) for o in product(ROOMS, repeat=3) if continuous(''.join(o))]
    assert len(good) == 10 and good == [''.join(o) for o in product(ROOMS, repeat=3) if list(o) == sorted(o)]
    every = [frozenset(x for x, k in zip(ROOMS, bits, strict=True) if k) for bits in product((0, 1), repeat=3)]
    two = [frozenset(''), frozenset('abc')]
    assert all(continuous(''.join(o), source=every) and continuous(''.join(o), target=two) for o in product(ROOMS, repeat=3))
    # question 2: the shop with a lamp has the rooms 0 and 1 and the open sets {}, {1}, {0, 1}
    lamp = [frozenset(), frozenset({1}), frozenset({0, 1})]
    ok = [f for f in product((0, 1), repeat=2) if all(frozenset(x for x in (0, 1) if f[x] in v) in lamp for v in lamp)]
    assert ok == [(0, 0), (0, 1), (1, 1)]
    print('ok')
