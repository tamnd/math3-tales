"""The numbers of A1 10.2: a plank that is too short, two pairs of rulers, a frog and a duck house."""
from math import cos, radians, sin, sqrt

ALONG = (3, 4)                       # metres along the first ruler and along the second
B1, B2 = (1.0, 0.0), (.5, sqrt(3) / 2)  # the two rulers of William, 60 degrees apart
Q1, Q2 = (3 / 5, 4 / 5), (-4 / 5, 3 / 5)  # the iron corner on the grass
FROG = (2, 1)
SQUARE = ((1, 1, 1), (1, -1, 0), (1, 1, -2))  # orthogonal, but not of length 1
BOX = (1, 2, 2)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def mix(numbers, vectors):
    return tuple(sum(c * v[i] for c, v in zip(numbers, vectors, strict=True)) for i in range(len(vectors[0])))


def plank(angle):
    """The straight way after 3 along the one ruler and 4 along the other."""
    return sqrt(25 + 2 * 12 * cos(radians(angle)))


HOUSE = mix(ALONG, (B1, B2))         # the duck house, seen from the post

if __name__ == '__main__':
    def near(a, b):
        return all(abs(x - y) < 1e-12 for x, y in zip(a, b, strict=True))

    assert [round(plank(a), 2) for a in (60, 90, 120)] == [6.08, 5, 3.61]
    assert round(plank(60) ** 2, 9) == 37 and round(plank(120) ** 2, 9) == 13
    assert round(5 - plank(120), 2) == 1.39 and round(plank(60) - 5, 2) == 1.08
    assert near(B2, (cos(radians(60)), sin(radians(60)))) and abs(dot(B1, B2) - .5) < 1e-12
    # the iron corner
    assert near((dot(Q1, Q1), dot(Q1, Q2), dot(Q2, Q2)), (1, 0, 1))
    assert near((dot(Q1, FROG), dot(Q2, FROG)), (2, -1)) and near(mix((2, -1), (Q1, Q2)), FROG)
    assert 2 ** 2 + (-1) ** 2 == dot(FROG, FROG) == 5
    # the slanted rulers answer 5 and 5.5, and the way 5 and 5.5 goes far past the house
    assert near((dot(B1, HOUSE), dot(B2, HOUSE)), (5, 5.5))
    past = mix((5, 5.5), (B1, B2))
    assert dot(past, past) > dot(HOUSE, HOUSE) + 40
    # orthogonal, not of length 1
    assert [dot(a, b) for a in SQUARE for b in SQUARE if a is not b] == [0] * 6
    numbers = [dot(w, (1, 2, 3)) / dot(w, w) for w in SQUARE]
    assert near(numbers, (2, -.5, -.5)) and near(mix(numbers, SQUARE), (1, 2, 3)) and [dot(w, w) for w in SQUARE] == [3, 2, 6]
    # the box
    assert dot(BOX, BOX) == 9 and dot(BOX[:2], BOX[:2]) == 5
    # the duck house, measured square: the jetty goes 2 along the bank and the root of 12 straight out
    assert 4 * .5 == 2 and 4 ** 2 - 2 ** 2 == 12 and 3 + 2 == 5
    assert near((HOUSE[0], HOUSE[1] ** 2), (5, 12)) and round(HOUSE[1], 2) == 3.46 and round(sqrt(dot(HOUSE, HOUSE)), 2) == 6.08
    # think about it
    assert dot((1, 1), (1, -1)) == 0 and dot((1, 1), (1, 1)) == 2
    assert near((dot(Q1, (5, 0)), dot(Q2, (5, 0))), (3, -4))
    assert 1 + 4 + 4 + 16 == 25
    print('ok')
