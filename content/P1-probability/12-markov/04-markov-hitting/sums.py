"""The numbers of tale 12.4: how long one waits for the garden, and how many children get to the cake."""
import random
from fractions import Fraction as F

PLACES = ('garden', 'tea', 'kite', 'orchard', 'ferry')
RING = PLACES[1:]
RULE = {'garden': {p: F(1, 2) if p == 'garden' else F(1, 8) for p in PLACES}}
for i, a in enumerate(RING):
    near = {p: F(1, 3) for p in ('garden', RING[(i + 1) % 4], RING[i - 1])}
    RULE[a] = near | {p: F(0) for p in PLACES if p not in near}
WAIT = [F(1, 3) * F(2, 3) ** (n - 1) for n in range(1, 13)]     # the chance to wait exactly n nights, from a place on the ring
BOARD = {'gate': {'stairs': F(1, 2), 'pond': F(1, 2)}, 'stairs': {'gate': F(1, 3), 'stairs': F(1, 3), 'cake': F(1, 3)},
         'pond': {'boat': F(1)}, 'boat': {'pond': F(1, 2), 'boat': F(1, 2)}, 'cake': {'cake': F(1)}}


def solved(water):
    """The numbers of the board if pond and boat both get the number water: (gate, stairs)."""
    water = F(water)
    stairs = (F(1, 2) * water + 1) / F(3, 2)       # from 2 s = g + 1 and g = s/2 + water/2
    return stairs / 2 + water / 2, stairs


def within(n):
    """The chances to be at the cake after at most n steps."""
    h = {p: F(p == 'cake') for p in BOARD}
    for _ in range(n):
        h = {p: sum(x * h[q] for q, x in BOARD[p].items()) for p in BOARD}
    return h


def book(seed=24, nights=1200):
    """The book of tale 12.1 once more."""
    r, w = random.Random(seed), ['garden']
    for _ in range(nights):
        row = {b: float(x) for b, x in RULE[w[-1]].items() if x}
        w.append(r.choices(list(row), list(row.values()))[0])
    return w


def waits(w):
    """The nights from each morning to the next garden, for mornings outside the garden and for mornings in it."""
    out, home, following = [], [], None
    for i in range(len(w) - 1, -1, -1):
        if following is not None:
            (home if w[i] == 'garden' else out).append(following - i)
        if w[i] == 'garden':
            following = i
    return out, home


if __name__ == '__main__':
    assert WAIT[:4] == [F(1, 3), F(2, 9), F(4, 27), F(8, 81)] and [sum(WAIT[:n]) for n in (1, 2, 3, 4)] == [F(1, 3), F(5, 9), F(19, 27), F(65, 81)]
    assert 3 == 1 + F(2, 3) * 3 and 1 + F(1, 2) * 3 == F(5, 2)
    assert abs(sum(n * F(1, 3) * F(2, 3) ** (n - 1) for n in range(1, 200)) - 3) < 1e-9     # the long way: add up all the waits
    assert all(3 - sum(F(2, 3) ** k for k in range(n)) == 3 * F(2, 3) ** n for n in range(1, 20))     # nights counted one by one: the gap to 3 is 2, 4/3, 8/9
    assert round(float(F(2, 3) ** 10), 3) == .017 and round(float(WAIT[2]), 2) == .15
    out, home = waits(book())
    assert (len(out), sum(out), max(out)) == (730, 2181, 19) and round(sum(out) / len(out), 2) == 2.99
    assert (len(home), sum(home)) == (470, 1200) and round(sum(home) / len(home), 2) == 2.55
    assert solved(0) == (F(1, 3), F(2, 3)) and solved(F(1, 2)) == (F(2, 3), F(5, 6)) and solved(1) == (1, 1)
    for c in (0, F(1, 2), 1):                      # all three satisfy each equation
        g, s = solved(c)
        x = {'gate': g, 'stairs': s, 'pond': F(c), 'boat': F(c), 'cake': F(1)}
        assert all(x[p] == sum(y * x[q] for q, y in BOARD[p].items()) for p in BOARD)
        assert all(within(n)[p] <= x[p] for n in range(30) for p in BOARD)
    assert [(within(n)['gate'], within(n)['stairs']) for n in range(4)] == [(0, 0), (0, F(1, 3)), (F(1, 6), F(4, 9)), (F(2, 9), F(29, 54))]
    assert abs(within(80)['gate'] - F(1, 3)) < 1e-12 and within(80)['pond'] == 0 and 36 * solved(0)[0] == 12
    # from the garden to two heads and so on: the third question
    k = 1 + F(1, 2) * 0 + F(1, 2) * 2
    assert k == 2
    print('ok')
