"""The numbers of A1 1.3: the three lamps, the yellow lamp, the net of (2, 1) and (1, 3)."""
from itertools import product

RED, GREEN, BLUE_LAMP, YELLOW = (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0)
SKY, VIOLET, ORANGE_LIGHT = (7, 3, 9), (5, 0, 9), (10, 4, 0)
U, V, GOAL, STEPS = (2, 1), (1, 3), (8, 9), (3, 2)
P, Q, LOST = (1, 2), (2, 4), (4, 3)


def mix(weights, vectors):
    return tuple(sum(w * v[i] for w, v in zip(weights, vectors, strict=True)) for i in range(len(vectors[0])))


if __name__ == '__main__':
    lamps = RED, GREEN, BLUE_LAMP
    assert mix(SKY, lamps) == SKY and mix((10, 4, 0), lamps) == ORANGE_LIGHT and mix(VIOLET, lamps) == VIOLET
    assert len({mix(w, lamps) for w in product(range(11), repeat=3)}) == 11 ** 3 == 1331 and 2 ** 3 == 8
    assert mix((1, 1), (RED, GREEN)) == YELLOW
    assert mix((6, 0, 4), (RED, GREEN, YELLOW)) == mix((10, 4), (RED, GREEN)) == ORANGE_LIGHT
    assert all(mix(w, (RED, GREEN, YELLOW))[2] == 0 for w in product(range(11), repeat=3))
    assert mix((10, 0, 10), (RED, GREEN, YELLOW)) == (20, 10, 0)
    assert mix(STEPS, (U, V)) == GOAL and mix((3,), (U,)) == (6, 3) and mix((2,), (V,)) == (2, 6)
    assert U[0] * V[1] != U[1] * V[0] and P[0] * Q[1] == P[1] * Q[0] and P[0] * LOST[1] != P[1] * LOST[0]
    assert mix((2, -1), (U, V)) == (3, -1)
    assert all(mix(w, (RED, BLUE_LAMP, (1, 0, 1)))[1] == 0 for w in product(range(11), repeat=3))
    print('ok')
