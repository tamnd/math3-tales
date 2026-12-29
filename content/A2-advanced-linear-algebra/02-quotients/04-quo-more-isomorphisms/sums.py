"""The sums of A2 2.4: the ring over the table, the two curtains, and what each of them forgets."""
from itertools import product


def first(x, y, z):
    """The shadow of the ring on the first curtain: across and up."""
    return x-2*y, z


def second(p, q):
    """The mark behind the second curtain, for a pin in the hole (p, q)."""
    return p-2*q


def both(x, y, z):
    return second(*first(x, y, z))


RINGS = list(product(range(10), range(6), range(4)))
SMALL = [w for w in product(range(-4, 5), repeat=3) if w != (0, 0, 0)]

if __name__ == '__main__':
    # nine o'clock: the pumps want seven open, the furnace four closed, which is the ring two notches up
    assert first(9, 1, 2) == (7, 2) and second(7, 2) == 3 == 7-4
    # the pumps' seven has two holes on the table
    assert [(x, y) for x, y, z in RINGS if z == 0 and x-2*y == 7] == [(7, 0), (9, 1)]
    # the walks of Alice: two right and one back; two right and one up
    assert first(2, 1, 0) == (0, 0) and first(2, 0, 1) == (2, 1) and both(2, 1, 0) == both(2, 0, 1) == 0
    # from (5, 0, 0): to (7, 1, 0) no curtain sees it; to (7, 0, 1) only the first one sees it
    assert first(5, 0, 0) == first(7, 1, 0) == (5, 0) and first(7, 0, 1) == (7, 1) and both(5, 0, 0) == both(7, 1, 0) == both(7, 0, 1) == 5
    # what the first forgets is a line; what both forget is a plane that contains it
    one = [w for w in SMALL if first(*w) == (0, 0)]
    two = [w for w in SMALL if both(*w) == 0]
    assert all(x == 2*y and z == 0 for x, y, z in one) and set(one) < set(two)
    assert all((x, y, z) == (2*(y+z), y, z) for x, y, z in two)
    # sizes: 3 - 1 = 2, 2 - 1 = 1, 3 - 2 = 1, and the wrong sum 3 - 1 - 2 = 0
    assert (3-1, (3-1)-(2-1), 3-2, 3-1-2) == (2, 1, 1, 0)
    # no pair of rings has the same first shadow and different second ones
    assert not any(first(*a) == first(*b) and both(*a) != both(*b) for a in RINGS for b in RINGS)
    # puzzle 1: the ring (8, 1, 1)
    assert first(8, 1, 1) == (6, 1) and both(8, 1, 1) == 4
    # puzzle 2: 4836 to 48 in one step or in two
    assert 4836//100 == 4836//10//10 == 48
    # puzzle 3: two planes in space, 2 + 2 - 1 = 3
    planes = [w for w in SMALL if both(*w) == 0 and w[2] == 0]
    assert all(x == 2*y for x, y, z in planes) and 2+2-1 == 3
    print('sums of 2.4: ok')
