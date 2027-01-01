"""The numbers of S3 3.4: the last digits of the numbers that one says when one counts in twos, fives and tens."""

if __name__ == '__main__':
    steps = {n: list(range(n, 101, n)) for n in (2, 5, 10)}
    ends = {n: {m % 10 for m in numbers} for n, numbers in steps.items()}
    assert ends == {2: {0, 2, 4, 6, 8}, 5: {0, 5}, 10: {0}}
    # the end decides: each number with one of these ends gets an egg, and each stripe is whole
    assert all((m in steps[n]) == (m % 10 in ends[n]) for n in steps for m in range(1, 101))
    assert 27 not in steps[2] and 26 in steps[2] and 28 in steps[2]
    # one row down is ten more
    assert all((m + 10) % 10 == m % 10 and (m + 10) // 10 == m // 10 + 1 for m in range(1, 91))
    assert 7 * 2 == 14 and 9 * 5 == 45
    # think about it
    assert 74 in steps[2] and 47 not in steps[2]
    assert set.intersection(*ends.values()) == {0} and set(steps[2]) & set(steps[5]) == set(steps[10])
    # nine nests in a row: the eggs of the twos lie like the dark squares of a chess board
    assert all((m % 2 == 0) == (sum(divmod(m - 1, 9)) % 2 == 1) for m in range(1, 82))
    # the trick fails for three
    assert 13 % 10 == 3 and 13 % 3 != 0
    assert 358 % 2 == 0 and 358 % 5 != 0
    # the lines of Nazca: from 200 BCE to the year 600
    assert 2027 + 200 - 1 == 2226 and 2027 - 600 == 1427
    print('3.4 holds')
