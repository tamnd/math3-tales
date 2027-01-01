"""The numbers of S3 5.5: a calendar with seven rows of seven days, and a carrot for each day."""


def days(rows, week=7):
    """Count the boxes one by one."""
    return sum(1 for _ in range(rows) for _ in range(week))


if __name__ == '__main__':
    assert days(3) == 3 * 7 == 14 + 7 == 21                     # a hen sits for 21 days
    assert days(4) == 4 * 7 == 21 + 7 == 28                     # a duck sits for 28 days
    assert days(5) == 35 and days(6) == 42 and days(2) == 14
    assert days(7) == days(5) + days(2) == 7 * 7 == 49 == 42 + 7
    assert days(8) == 8 * 7 == 56 and days(8) - days(7) == 7    # Alice's carrots, and the bundle that is left
    assert 30 + 10 == 40 and 5 + 4 == 9                         # 35 and 14 in two steps
    assert days(6) == days(5) + 7 == 42 and days(3) + 2 == 23   # the home task and question 2
    assert 9 * 7 == 35 + 28 == 63                               # question 3
    known = {2, 3, 4, 5, 6, 8, 9, 10}                           # the other tables: each of these sevens has a twin there
    assert set(range(2, 11)) - known == {7}
    assert 3 * 10 == 30 and 1806 - 1793 == 13                   # the week of ten days
