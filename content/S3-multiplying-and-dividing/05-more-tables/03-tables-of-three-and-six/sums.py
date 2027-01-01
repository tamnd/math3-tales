"""The numbers of S3 5.3: eight stools, one more leg for each, and the same again upside down."""


def legs(stools, each):
    """Count the legs one by one."""
    return sum(1 for _ in range(stools) for _ in range(each))


if __name__ == '__main__':
    assert legs(8, 2) == 8 * 2 == 16
    assert legs(8, 2) + 1 == 17                                 # one leg more, and only one stool stands
    assert legs(8, 3) == 16 + 8 == 8 * 3 == 24
    assert legs(8, 6) == 24 + 24 == 8 * 6 == 48
    assert legs(8, 1) == 8 and legs(5, 3) == 10 + 5 == 15       # question 1
    assert legs(8, 4) == 24 + 8 == 16 + 16 == 32                # question 3
    assert legs(7, 3) == 14 + 7 == 21 and legs(7, 6) == 42      # the help for the adult
    assert legs(6, 3) == 12 + 6 == 18 and legs(6, 6) == 36      # tomorrow: six people with a fork, a knife and a spoon
    assert all(n * 3 == n * 2 + n and n * 6 == n * 3 + n * 3 for n in range(1, 11))
