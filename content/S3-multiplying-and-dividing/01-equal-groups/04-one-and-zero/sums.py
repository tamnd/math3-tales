"""The numbers of S3 1.4: one nest with five eggs, five nests with one egg, four empty nests, and no new nest."""
MONDAY, TUESDAY, WEDNESDAY = [0, 0, 5, 0, 0], [1] * 5, [0] * 4

if __name__ == '__main__':
    assert sum(MONDAY) == 1 * 5 == 5 and sum(TUESDAY) == 5 * 1 == 5 and len(MONDAY) == len(TUESDAY) == 5
    assert sum(WEDNESDAY) == 4 * 0 == 0 and len(WEDNESDAY) == 4 != 0
    assert sum([3] * 0) == 0 * 3 == 0
    assert 250 * 1 == 1 * 250 == 250 and 9 * 0 == 0 and 100 * 0 < 1 * 1
    print('S3 1.4: the numbers are right')
