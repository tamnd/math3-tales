"""The numbers of tale 2.6: an ant that halves its way, its shadow on the wall, and the second postman once more."""
from fractions import Fraction as F
from itertools import product

RADII = (F(1, 2), F(1, 10), F(1, 100))


def ant(n):
    """The distance from the sugar at the n-th stop, in metres."""
    return F(1, 2 ** (n - 1))


def first(r):
    """From this stop on the ant is nearer to the sugar than r. It never goes away again, for its distances shrink."""
    n = 1
    while ant(n) >= r:
        n += 1
    return n


def shadow(x):
    """The mark on the wall, in metres. The sugar has its shadow at 3, and the ant is x metres to the left of the sugar."""
    return 3 - 2 * x


def postman(t):
    """The second postman of tale 2.1, t in hours after noon."""
    return t if t < 2 else t + 2


def look(n):
    """The moments 1, 1.5, 1.67, ... just before two o'clock."""
    return 2 - F(1, n)


if __name__ == '__main__':
    assert [first(r) for r in RADII] == [3, 5, 8] and [ant(n) for n in (3, 5, 8)] == [F(1, 4), F(1, 16), F(1, 128)]
    assert ant(4) == F(1, 8) > F(1, 10) and ant(7) == F(1, 64) > F(1, 100)
    assert all(ant(n) > 0 for n in range(1, 200)) and all(ant(n + 1) < ant(n) for n in range(1, 200))
    assert [shadow(ant(n)) for n in (1, 2, 3, 4)] == [1, 2, F(5, 2), F(11, 4)] and shadow(0) == 3
    # the region 2.9 to 3.1 of the shadow comes from the region -0.05 to 0.05 of the ant
    assert shadow(F(1, 20)) == F(29, 10) and shadow(F(-1, 20)) == F(31, 10) and first(F(1, 20)) == 6 and ant(6) == F(1, 32)
    assert all(abs(shadow(ant(n)) - 3) < F(1, 10) for n in range(6, 200)) and abs(shadow(ant(5)) - 3) > F(1, 10)
    assert [look(n) for n in (1, 2, 3, 4)] == [1, F(3, 2), F(5, 3), F(7, 4)] and postman(2) == 4
    assert all(postman(look(n)) == look(n) < 2 for n in range(1, 1000))
    # Oliver's other looks, 3, 2.5, 2.33, ... after two o'clock, go to the right house
    assert all(postman(2 + F(1, n)) - 4 == F(1, n) for n in range(1, 1000))
    # On a finite space sequences are enough, since each point has a smallest open set: every map between two spaces with
    # three points that keeps the limits of the constant sequences is continuous. x, x, x, ... has the limit y if x lies in each open set of y.
    pts = (0, 1, 2)
    subs = [frozenset(p for p, on in zip(pts, bits, strict=True) if on) for bits in product((0, 1), repeat=3)]
    middle = [u for u in subs if u and len(u) < 3]
    tops = []
    for pick in product((0, 1), repeat=len(middle)):
        t = {frozenset(), frozenset(pts)} | {u for u, on in zip(middle, pick, strict=True) if on}
        if all(u & v in t and u | v in t for u in t for v in t):
            tops.append(t)
    assert len(tops) == 29
    limits = lambda t: {(x, y) for x in pts for y in pts if all(x in u for u in t if y in u)}
    for s, t in product(tops, repeat=2):
        for m in product(pts, repeat=3):
            keeps = all((m[x], m[y]) in limits(t) for x, y in limits(s))
            assert keeps == all(frozenset(p for p in pts if m[p] in u) in s for u in t)
    # the doll's house of tale 2.1: whoever stays in the kitchen a arrives everywhere, whoever stays in the attic c arrives only there
    house = {frozenset(), frozenset({0}), frozenset({0, 1}), frozenset(pts)}
    assert {y for x, y in limits(house) if x == 0} == {0, 1, 2} and {y for x, y in limits(house) if x == 2} == {2}
    # That the line with the cocountable list has only the limits of the sequences that stop, and that the identity from it to the line
    # with all sets keeps limits and is not continuous, are ex:tmap-cocountable of the handbook, section 2.6.
    print('ok')
