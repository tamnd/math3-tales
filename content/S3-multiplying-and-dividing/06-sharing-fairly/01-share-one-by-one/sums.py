"""The numbers of S3 6.1: twenty leaves, four goslings, five rounds."""

LEAVES, BROOD = 20, 4


def rounds(things, people):
    """Deal one by one. Returns the heaps, the full rounds and what is left for a round that is not full."""
    heaps, full = [0] * people, 0
    while things >= people:
        heaps = [h + 1 for h in heaps]
        things, full = things - people, full + 1
    return heaps, full, things


if __name__ == '__main__':
    heaps = [7, 6, 4, 3]                                # Oliver's handfuls
    assert sum(heaps) == LEAVES
    heaps[0], heaps[3] = heaps[0] - 3, heaps[3] + 3     # three leaves from the curl to the smallest
    assert heaps == [4, 6, 4, 6]
    heaps[1], heaps[2] = heaps[1] - 2, heaps[2] + 2     # two leaves from the spots to the plain one
    assert heaps == [4, 4, 6, 6]
    assert rounds(LEAVES, BROOD) == ([5] * 4, 5, 0)
    assert rounds(4 * BROOD, BROOD)[0][3] == 4          # question 1
    assert rounds(LEAVES, 1) == ([20], 20, 0)           # question 3
    assert LEAVES - 2 == 6 + 5 + 4 + 3 and LEAVES - 3 * BROOD == 4 + 3 + 1   # the leaves on Alice's board, pictures 4 and 5
    assert [4 + 1, 6 - 1] * 2 == [5] * 4                # the good idea of a child, for the grown-up
    for things in range(3, 61):                         # the last task at home, and the secret: true for each number of beans
        for people in range(1, 11):
            plates, full, left = rounds(things, people)
            assert set(plates) == {full} and left < people and full * people + left == things
    assert 2 * BROOD + 12 == LEAVES                     # the picture of the plates and the bowl
