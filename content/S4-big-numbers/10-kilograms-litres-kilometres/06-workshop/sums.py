"""The numbers of the workshop of S4 Chapter 10: the cat, the cards of the play, the game, the box of one litre and the puzzles."""
import random
from itertools import combinations_with_replacement

START, BAGS = 1600, (5, 100, 250, 500, 750)


def g(large, small=0):
    """Kilograms and grams in grams, kilometres and metres in metres, litres and millilitres in millilitres."""
    assert 0 <= small < 1000
    return 1000 * large + small


def fewest(goal):
    """All ways with the smallest number of bags from START to the goal."""
    for n in range(1, 12):
        if ways := [w for w in combinations_with_replacement(BAGS, n) if START + sum(w) == goal]:
            return ways
    raise ValueError(goal)


if __name__ == '__main__':
    assert g(82, 400) - g(78) == g(4, 400)                                  # Euclid, as in 10.2
    assert START % 1000 + 500 == 1100 and START + 500 == g(2, 100)          # the still picture
    table = {g(2, 600): (500, 500), g(3, 200): (100, 750, 750), g(3, 50): (100, 100, 500, 750), g(2, 5): (5, 100, 100, 100, 100),
             g(3): (100, 100, 100, 100, 500, 500)}
    assert all(way in fewest(goal) for goal, way in table.items()) and [len(way) for way in table.values()] == [2, 3, 4, 5, 6]
    assert fewest(g(2, 600)) == [(250, 750), (500, 500)]
    rng = random.Random(10)
    for _ in range(2000):                                                   # the drawers: in and out again, with the carry and the kilogram that comes back
        kg, small, taken = 1, 600, []
        for _ in range(4):
            bag = rng.choice(BAGS)
            taken.append(bag)
            small += bag
            kg, small = kg + small // 1000, small % 1000
            assert 0 <= small <= 999 and g(kg, small) == START + sum(taken)
        while taken:
            bag = taken.pop()
            if bag > small:                                                 # only then a kilogram has to come back
                kg, small = kg - 1, small + 1000
            small -= bag
            assert 0 <= small <= 999 and g(kg, small) == START + sum(taken)
        assert (kg, small) == (1, 600)
    assert (abs(500 - 800), abs(1000 - 800)) == (300, 200)                  # the bread
    assert 6 * 2 == 12                                                      # beans: at most two for each of six things
    assert 10 * 10 == 100 and 100 * 10 == 1000                              # tiny cubes of 1 mL in the box
    assert 1000 // 4 == 250 and g(3) + 3 * 250 == 3750 == g(3, 750)         # the melon
    assert (400 + 1000) // 200 == 7 and (400 + 1000) % 200 == 0 and (400 // 200, 1000 // 200) == (2, 5)
    assert sorted([g(1, 50), 950, 1500, g(1, 5)]) == [950, 1005, 1050, 1500]
    assert g(1, 150) - 300 == 850                                           # the kitten
    assert 850 + g(1, 400) == g(2, 250) and 2 * g(2, 250) == g(4, 500)      # the round of the post
    assert g(5, 40) == 5040 and 540 < g(5)
    assert g(2, 980) + g(1, 10) == g(3, 990)                                # the note on the counter
    assert 1000 // 5 == 200                                                 # nails of 5 g in one kilogram
    print('The numbers of the workshop are right.')
