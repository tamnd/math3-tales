"""The numbers of tale 2.4: three stamps for the 27 maps of the doll's house, a wire, and the squares."""
from fractions import Fraction as F
from itertools import product

ROOMS = 'abc'
OPEN = [frozenset(), frozenset('a'), frozenset('ab'), frozenset('abc')]
CLOSED = [frozenset(ROOMS) - u for u in OPEN]
WIRE = (F(1), F(1, 2), F(1, 10), F(1, 100))
SHOWN = ('abc', 'aab', 'ccc', 'bbb', None, 'aba', 'cbc', 'bac')   # one map for each compartment


def image(m, s):
    return frozenset(m[ROOMS.index(p)] for p in s)


def inverse(m, s):
    return frozenset(p for p in ROOMS if m[ROOMS.index(p)] in s)


def stamps(m):
    """Continuous, open, closed."""
    return (all(inverse(m, u) in OPEN for u in OPEN), all(image(m, u) in OPEN for u in OPEN), all(image(m, k) in CLOSED for k in CLOSED))


BOX = {key: [] for key in product((True, False), repeat=3)}
for _m in product(ROOMS, repeat=3):
    BOX[stamps(''.join(_m))].append(''.join(_m))


def height(x):
    """The wire xy = 1."""
    return 1 / F(x)


if __name__ == '__main__':
    assert [len(v) for v in BOX.values()] == [1, 3, 3, 3, 0, 1, 1, 15] and sum(map(len, BOX.values())) == 27
    assert BOX[True, True, True] == ['abc'] and BOX[True, True, False] == ['aaa', 'aab', 'abb']
    assert BOX[True, False, True] == ['bbc', 'bcc', 'ccc'] and BOX[True, False, False] == ['aac', 'acc', 'bbb']
    assert BOX[False, True, False] == ['aba'] and BOX[False, False, True] == ['cbc'] and 'bac' in BOX[False, False, False]
    for key, m in zip(BOX, SHOWN, strict=True):
        assert m is None or m in BOX[key]
    # the image of a complement need not be the complement of the image, but inverse images keep complements
    assert image('aaa', 'a') & image('aaa', 'bc') and not set('a') & set('bc')
    assert all(inverse(m, set(ROOMS) - u) == frozenset(ROOMS) - inverse(m, u) for v in BOX.values() for m in v for u in OPEN)
    assert [height(x) for x in WIRE] == [1, 2, 10, 100] and all(height(x) * x == 1 for x in WIRE)
    # squares of the numbers between -1 and 1: 0 is reached, 1 is not, and nothing is below 0
    line = [F(k, 100) for k in range(-99, 100)]
    assert min(x * x for x in line) == 0 and max(x * x for x in line) < 1
    # These sets are infinite, so no program can go through them: that x -> x^2 is closed, that the projection of the plane is open,
    # and that a continuous bijection is a homeomorphism exactly when it is open,
    # are proved in the handbook, section 2.4 (prop:tmap-open-bijection and ex:tmap-projection).
    # the smallest map with the stamps open and closed only: two points, first with {} and both, then with {}, {1} and both
    lamp = [set(), {1}, {0, 1}]
    dark = [set(), {0, 1}]
    assert all(u in lamp for u in dark) and any(u not in dark for u in lamp) and all({0, 1} - u in [{0, 1} - v for v in lamp] for u in dark)
    # question 3: two open maps in a row are open
    opens = [m for v in BOX.values() for m in v if stamps(m)[1]]
    assert all(stamps(''.join(g[ROOMS.index(f[i])] for i in range(3)))[1] for f in opens for g in opens)
    print('ok')
