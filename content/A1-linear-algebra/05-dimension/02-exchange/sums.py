"""The numbers of A1 5.2: the swaps on the board with three hooks, and the paint mixtures."""
from fractions import Fraction as F

E1, E2, E3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)  # one square east, one square north, one step up
W1, W2, W3 = (2, 1, 0), (1, 1, 1), (0, 1, 1)  # the keys of the three customers
BAD = (0, 1, 2)                               # the key that is a combination of the first two new keys
FOURTH = (7, -4, 9)                           # the key that Oliver invents
PLACE = (3, 5, 1)
ORANGE, GREEN, VIOLET, BROWN = (1, 1, 0), (0, 1, 1), (1, 0, 1), (1, 1, 1)  # parts of red, yellow and blue


def mix(weights, keys):
    return tuple(sum(c * k[i] for c, k in zip(weights, keys, strict=True)) for i in range(3))


def det(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - b[0] * (a[1] * c[2] - a[2] * c[1]) + c[0] * (a[1] * b[2] - a[2] * b[1]))


def recipe(target, keys):
    """The one list of weights that makes the target from three keys, by the rule of Cramer."""
    d = det(*keys)
    return tuple(F(det(*(target if j == i else k for j, k in enumerate(keys))), d) for i in range(3))


if __name__ == '__main__':
    # the first swap: which old key can be made again?
    assert recipe(W1, (E1, E2, E3)) == (2, 1, 0)
    assert mix((F(1, 2), F(-1, 2)), (W1, E2)) == E1 and mix((1, -2), (W1, E1)) == E2
    assert det(W1, E2, E3) and det(E1, W1, E3) and not det(E1, E2, W1)  # without the up key the three lie in one plane
    assert recipe(PLACE, (E1, E2, E3)) == (3, 5, 1) and recipe(PLACE, (E1, W1, E3)) == (-7, 5, 1)
    # the second swap: the up key goes
    assert recipe(W2, (E1, W1, E3)) == (-1, 1, 1) and det(E1, W1, W2)
    # the third swap: a key that is made of new keys only finds no place, the other one drives out the east key
    assert recipe(BAD, (E1, W1, W2)) == (0, -1, 2)
    assert recipe(W3, (E1, W1, W2)) == (-1, 0, 1) and det(W1, W2, W3)
    # the fourth key
    assert recipe(FOURTH, (W1, W2, W3)) == (-13, 33, -24)
    # four mixtures from three pots
    assert mix((F(1, 2),) * 3, (ORANGE, GREEN, VIOLET)) == BROWN and det(ORANGE, GREEN, VIOLET)
    print('ok')
