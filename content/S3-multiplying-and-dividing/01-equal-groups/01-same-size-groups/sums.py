"""The numbers of S3 1.1: four nests, what Oliver sees, what the kitchen expects, and the egg that Alice moves."""
NESTS = [2, 4, 3, 3]
SEEN = NESTS[0]                          # Oliver looks into the first nest only
EXPECTED = [SEEN] * len(NESTS)
LEFT = sum(NESTS) - sum(EXPECTED)        # eggs without a cup
MOVED = [NESTS[0] + 1, NESTS[1] - 1, *NESTS[2:]]
BOWLS = [5, 1, 2, 4]                     # the spoons at home

if __name__ == '__main__':
    assert sum(EXPECTED) == 8 and sum(NESTS) == 12 and LEFT == 4
    assert MOVED == [3, 3, 3, 3] and sum(MOVED) == sum(NESTS) == 3 + 3 + 3 + 3
    assert SEEN != MOVED[0]
    assert sum(BOWLS) == 12 and len(BOWLS) == 4 and sum(BOWLS) % len(BOWLS) == 0
    assert sum(b - 3 for b in BOWLS if b > 3) == 3       # three spoons move
    assert 5 - 2 == 1 + 2 == 3                           # question 2: two eggs move from the nest with 5 to the nest with 1
    assert 4 * 20 + 7 == 87                              # the history note
    print('S3 1.1: the numbers are right')
