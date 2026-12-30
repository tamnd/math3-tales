"""What G1 9.5 says about the road: the shades of three paintings, the lists that are found on the road and one that is not, and the even and odd ends."""
from itertools import chain, combinations
from math import cos, floor, pi

PLACES = (0, 1, 2, 100, 101)


def fade(x):
    """Black in the far west, white in the far east."""
    return .5 + x / (2 * (1 + abs(x)))


def waves(x):
    """White at each even milestone, black at each odd one."""
    return (1 + cos(pi * x)) / 2


def grey(x):
    return .5


PAINTINGS = (fade, waves, grey)
EVEN_END, ODD_END, NOWHERE = (1, 1, .5), (1, 0, .5), (.5, 0, .5)


def found(wanted, error, places):
    """Is there a place on the road that has nearly these shades in the three paintings?"""
    return any(all(abs(u(x) - c) < error for u, c in zip(PAINTINGS, wanted, strict=True)) for x in places)


def subsets(points):
    points = list(points)
    return [frozenset(c) for c in chain.from_iterable(combinations(points, n) for n in range(len(points) + 1))]


if __name__ == '__main__':
    assert [round(fade(x), 3) for x in PLACES] == [.5, .75, .833, .995, .995] and [round(waves(x)) for x in PLACES] == [1, 0, 1, 1, 0]
    assert abs(fade(9) - .95) < 1e-12 and abs(fade(-9) - .05) < 1e-12 and abs(fade(99) - .995) < 1e-12
    # no colour is near to both ends of the fading wall: a colour within 0.4 of black is not within 0.4 of white
    assert not any(abs(c / 100) < .4 and abs(c / 100 - 1) < .4 for c in range(101))
    stones = range(-3000, 3001)
    fine = [k / 1000 for k in range(-3000, 3001)]
    for error in (.1, .01, .001):
        assert found(EVEN_END, error, stones) and found(ODD_END, error, stones)
    assert not found(NOWHERE, .05, [*stones, *fine]) and all(waves(x) > .9 for x in fine if abs(fade(x) - .5) < .05)
    # the voice of milestone 6 among the milestones 1 to 8 keeps the three rules, and every set is told yes or its rest is
    all_stones = frozenset(range(1, 9))
    sets = subsets(all_stones)
    yes = {a for a in sets if 6 in a}
    assert all((a in yes) != (all_stones - a in yes) for a in sets) and all(a & b in yes for a in yes for b in yes)
    # even and divisible by 3 together are divisible by 6; the remainders by 3 cut the milestones in three parts
    assert all((n % 2 == 0 and n % 3 == 0) == (n % 6 == 0) for n in range(1, 1000))
    assert {floor(n % 3) for n in range(1, 100)} == {0, 1, 2}
    # the question at the end: a wall whose shades run through 1, 0.5, 0, 0.5 again and again
    assert [round((1 + cos(pi * n / 2)) / 2, 6) for n in range(8)] == [1, .5, 0, .5] * 2
    # The compactification is thm:tych-stone-cech, the ends of the milestones are thm:tych-beta-n, their number is prop:tych-beta-n-size
