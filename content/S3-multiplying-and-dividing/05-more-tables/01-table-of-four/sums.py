"""The numbers of S3 5.1: nine carts with two wheels, the same again behind, and the other doubles of the page."""


def wheels(wagons, carts=2, pair=2):
    """Count the wheels one by one."""
    return sum(1 for _ in range(wagons) for _ in range(carts) for _ in range(pair))


if __name__ == '__main__':
    assert wheels(9, carts=1) == 9 * 2 == 18
    assert wheels(9) == 18 + 18 == 9 * 4 == 36
    assert wheels(6) == 12 + 12 == 24                           # the covered columns of "Now you"
    assert wheels(5, carts=1) == 10 and wheels(5) == 20         # question 1
    assert wheels(7, carts=1) == 14 and wheels(7) == 28         # question 2
    assert all(n * 4 == n * 2 + n * 2 for n in range(1, 11))
    assert 4 * 5 == 5 * 2 + 5 * 2 == 20 != 12                   # the other Alice
    assert (10 + 10) + (8 + 8) == 36                            # the help for the adult
