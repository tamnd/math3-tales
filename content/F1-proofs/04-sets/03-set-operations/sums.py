"""The ten things in the hall of F1 4.3, two rope rings, a third one, and two pieces of a ruler."""
from fractions import Fraction as F
from itertools import product

HALL = ['teapot', 'tongs', 'stick', 'bell', 'cup', 'cosy', 'strainer', 'boot', 'umbrella', 'globe']
U = set(HALL)
SILVER = {'teapot', 'tongs', 'stick', 'bell'}
TEA = {'teapot', 'tongs', 'cup', 'cosy', 'strainer'}
HANDLE = {'teapot', 'bell', 'cup', 'strainer', 'umbrella'}
BOTH, ANY = SILVER & TEA, SILVER | TEA
PLACES = {p: sorted(x for x in HALL if (x in SILVER, x in TEA, x in HANDLE) == p) for p in product((True, False), repeat=3)}

if __name__ == '__main__':
    assert len(U) == 10 and len(SILVER) == 4 and len(TEA) == 5 and BOTH == {'teapot', 'tongs'} and len(ANY) == 7 == 4 + 5 - 2
    assert SILVER - TEA == {'stick', 'bell'} and TEA - SILVER == {'cup', 'cosy', 'strainer'} and U - ANY == {'boot', 'umbrella', 'globe'}
    assert not (SILVER - TEA) & TEA and len(SILVER - TEA) + len(BOTH) + len(TEA - SILVER) == 2 + 2 + 3 == 7
    assert len(U - SILVER) == 6 == 10 - 4 and SILVER - TEA == SILVER & (U - TEA) and U - (U - SILVER) == SILVER
    # a complement in two halls
    assert F(1, 2) not in range(9)
    # two pieces of the ruler, tested on quarters
    line = [F(k, 4) for k in range(-8, 32)]
    i, j = {x for x in line if 0 <= x <= 3}, {x for x in line if 2 < x < 5}
    assert i | j == {x for x in line if 0 <= x < 5} and i & j == {x for x in line if 2 < x <= 3}
    assert i - j == {x for x in line if 0 <= x <= 2} and j - i == {x for x in line if 3 < x < 5}
    assert 11 % 2 == 1
    # the third ring: all eight places have a thing
    assert len(PLACES) == 8 == 2 * 2 * 2 and all(PLACES.values()) and sum(map(len, PLACES.values())) == 10
    assert PLACES[True, True, True] == ['teapot'] and PLACES[True, True, False] == ['tongs'] and PLACES[True, False, True] == ['bell']
    assert PLACES[True, False, False] == ['stick'] and PLACES[False, True, True] == ['cup', 'strainer'] and PLACES[False, True, False] == ['cosy']
    assert PLACES[False, False, True] == ['umbrella'] and PLACES[False, False, False] == ['boot', 'globe']
    # the questions at the end
    a, b = {1, 2, 3, 4, 5}, {2, 4, 6, 8, 10}
    assert a | b == {1, 2, 3, 4, 5, 6, 8, 10} and a & b == {2, 4} and a - b == {1, 3, 5} and b - a == {6, 8, 10}
    assert set(range(1, 11)) - a == {6, 7, 8, 9, 10}
    assert 12 + 9 - 5 == 16
