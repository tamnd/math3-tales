"""The numbers of tale 2.1. All places are in metres from the bank of the inn."""
from fractions import Fraction as F

MIDDLE = 20
LEFT, RIGHT = 12, 28  # the two lights in the arms of the channel
PRIMES = (2, 3, 5, 7)


def lamp(n):
    """The first lamplighter: a formula."""
    return 20 + F(20, n)


def steps(count):
    """The second lamplighter: half of the last number, and 10 more."""
    row = [F(36)]
    while len(row) < count:
        row.append(row[-1] / 2 + 10)
    return row


def prime_lamp(n):
    """The third lamplighter: 12 for a prime number, 28 for all others."""
    return LEFT if n > 1 and all(n % d for d in range(2, n)) else RIGHT


def north(n):
    return 20 + 8 * (-1) ** n


def south(n):
    return LEFT if n == 1 else RIGHT


if __name__ == '__main__':
    assert [round(float(lamp(n)), 1) for n in range(1, 7)] == [40, 30, 26.7, 25, 24, 23.3]
    assert lamp(10) == 22 and lamp(100) == F(202, 10)
    assert steps(6) == [36, 28, 24, 22, 21, F(41, 2)]
    assert [prime_lamp(n) for n in range(1, 11)] == [28, 12, 12, 28, 12, 28, 12, 28, 28, 28]
    assert [north(n) for n in range(1, 7)] == [12, 28] * 3
    assert [south(n) for n in range(1, 7)] == [12] + [28] * 5
    assert {north(n) for n in range(1, 99)} == {south(n) for n in range(1, 99)}
    for goal in (20, 15, 0):  # each lamp is nearer to all three marks than the lamp before
        gaps = [lamp(n) - goal for n in range(1, 200)]
        assert all(b < a for a, b in zip(gaps, gaps[1:], strict=False))
        assert all(gap > 20 - goal for gap in gaps)
    # the notes: Heron's step for 720
    assert F(720, 27) == 26 + F(2, 3) and (F(720, 27) + 27) / 2 == 26 + F(5, 6) and (26 + F(5, 6)) ** 2 == 720 + F(1, 36)
    print('ok')
