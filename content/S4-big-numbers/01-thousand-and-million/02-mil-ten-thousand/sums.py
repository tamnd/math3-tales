"""Each number of S4 1.2."""


def moved(n, wheels=6):
    """How many wheels turn when one more visitor comes."""
    return sum(a != b for a, b in zip(f'{n:0{wheels}d}', f'{(n + 1) % 10 ** wheels:0{wheels}d}', strict=True))


if __name__ == '__main__':
    assert 9999 + 1 == 10000 == 10 * 1000 and moved(9999) == 5 and f'{9999:06d}' == '009999' and f'{10000:06d}' == '010000'
    assert 9990 < 9999                                                              # one more visitor cannot make the number smaller
    assert (10, 100, 1000, 10000) == (10 * 1, 10 * 10, 10 * 100, 10 * 1000)
    assert 99999 + 1 == 100000 == 10 * 10000 and moved(99999) == 6 and 100000 - 10000 == 90000
    people = [10000 + n for n in range(1, 6)]
    assert people == [10001, 10002, 10003, 10004, 10005] and 10046 - people[-1] == 41
    assert moved(98) == 1 and moved(99) == 3 and 999 + 1 == 1000 and moved(9999, 5) == 5
    assert moved(199) == moved(4099) == moved(9099) == 3 and 9099 + 1 == 9100
    assert 10 ** 6 - 1 == 999999 and moved(999999) == 6 and len(str(999999 + 1)) == 7
