"""Each number of S3 7.5."""


def bags(eggs, bag=4):
    """Full bags for the shop, bags to carry all eggs, and the eggs that are left."""
    full, left = divmod(eggs, bag)
    return full, full + (left > 0), left


if __name__ == '__main__':
    assert bags(26) == (6, 7, 2) and 6 * 4 + 2 == 26
    assert 7 * 4 >= 26 > 6 * 4
    assert bags(24) == (6, 6, 0) and bags(27) == (6, 7, 3) and bags(28) == (7, 7, 0)   # at home, with the same small things
    assert bags(30) == (7, 8, 2)
    assert bags(14) == (3, 4, 2)                       # teams, benches, and the children on the last bench
    assert divmod(1128, 36) == (31, 12) and 32 * 36 >= 1128 > 31 * 36                 # the soldiers and the buses
    assert 29 > 25 and 23 < 25                         # in a hundred: wrote 31 remainder 12, and wrote 32
