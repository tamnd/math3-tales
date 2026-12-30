"""Every number of G1 9.1 that a reader can check: the rugs over the palace of lamps, and the walk that leaves a box."""
from fractions import Fraction as F
from itertools import product

SLEEPER_READS = 4            # the postman reads doors 1 to 4 of the sleeper's address
DISTRICT = {1: ('0.4', '0.6'), 3: 'bed', 7: 'left half'}
WALK = F(3, 10)              # the walker is at the mark 0.3 behind each door
WAYS = {(1, 2): 3, (1,): 1}


def first_lamp(word):
    """The number of the first door with a burning lamp, or None for the sleeper."""
    return word.index(1) + 1 if 1 in word else None


def rugs_needed(read, doors):
    """How many rugs do the work: the sleeper's rug (all doors in read are dark) and rug n (the first lamp is at door n), in a corridor with that many doors."""
    bare = [w for w in product((0, 1), repeat=doors) if any(w[d - 1] for d in read)]
    return 1 + len({first_lamp(w) for w in bare})


def leaves(t):
    """The first door n at which the mark t is not below 1/n."""
    n = 1
    while t < F(1, n):
        n += 1
    return n


if __name__ == '__main__':
    for doors in (4, 6, 9):                                              # however long the corridor is, five rugs are enough
        assert rugs_needed(range(1, SLEEPER_READS + 1), doors) == 5
    assert rugs_needed(range(1, 10), 9) == 10                            # who reads all nine doors needs ten rugs, one for each door and one more
    assert first_lamp((0, 1, 1, 0)) == 2 and first_lamp((0, 0, 0, 0)) is None
    # the palace with n lamps has 2^n residents, and each of them has exactly one rug: rug 1, ..., rug n or the sleeper's rug
    for n in (2, 3, 5):
        words = list(product((0, 1), repeat=n))
        assert len(words) == 2**n and {first_lamp(w) for w in words} == {None, *range(1, n + 1)}
    # two doors: the box topology and the product topology have the same basic sets, and each single address is open in both
    subsets = [(), (0,), (1,), (0, 1)]
    boxes = {frozenset(product(a, b)) for a in subsets for b in subsets}
    assert all(frozenset([w]) in boxes for w in product((0, 1), repeat=2))
    # the walk: 0.3 is below 1, 1/2 and 1/3 and not below 1/4. The mark 0.01 leaves at door 100
    assert [WALK < F(1, n) for n in (1, 2, 3, 4)] == [True, True, True, False] and leaves(WALK) == 4
    assert leaves(F(1, 100)) == 100 and all(leaves(F(1, k)) == k for k in range(1, 200))
    # Tychonoff's theorem is thm:tych-tychonoff, and the box topology is ex:tych-box in section 9.1 of the handbook
