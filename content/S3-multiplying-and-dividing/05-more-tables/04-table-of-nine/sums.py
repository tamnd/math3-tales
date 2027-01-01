"""The numbers of S3 5.4: in each row of ten nests the last egg is of china."""


def real(rows, nests=10, china=1):
    """Count the eggs that are not of china, one by one."""
    return sum(1 for _ in range(rows) for nest in range(1, nests + 1) if nest <= nests - china)


if __name__ == '__main__':
    assert real(6, china=0) == 6 * 10 == 60
    assert 60 - 1 == 59 != real(6)                              # Oliver takes away one egg and not one in each row
    assert real(6) == 60 - 6 == 6 * 9 == 54
    assert real(7) == 54 + 10 - 1 == 7 * 9 == 63
    assert real(8) == 63 + 10 - 1 == 8 * 9 == 72
    assert real(1) == 9 and real(3) == 30 - 3 == 27 and real(4) == 40 - 4 == 36   # the beans and question 1
    assert real(9) == 90 - 9 == 81 and 90 - 1 == 89             # question 2
    assert real(6, china=2) == 60 - 12 == 6 * 8 == 48           # question 3
    assert real(5) == 50 - 5 == 45                              # tomorrow: five people with one thumb folded in
    assert all(real(n) == 10 * n - n == 9 * n for n in range(1, 11))
