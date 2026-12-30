"""The numbers of A1 14.5: what a line keeps and loses, a line that moves away, the loss for each k, the regression line, and a roll of paper."""
import runpy
from math import cos, dist, hypot, pi, sin, sqrt
from pathlib import Path

FOUR = runpy.run_path(str(Path(__file__).parent.with_name('04-pca-svd') / 'sums.py'))
THREE = runpy.run_path(str(Path(__file__).parent.with_name('03-principal-components') / 'sums.py'))
LEAVES, FIVE, IRIS = (FOUR[k] for k in ('LEAVES', 'FIVE', 'IRIS'))
mean, centred, cov, scores, directions, svd, rebuilt, dot = (FOUR[k] for k in 'mean centred cov scores directions svd rebuilt dot'.split())
W1, W2, unit = (THREE[k] for k in ('W1', 'W2', 'unit'))


def kept(rows, w):
    """For each centred row the square of its score along the unit vector w."""
    return [a * a for a in scores(rows, w)]


def lost(rows, w, h=0):
    """For each row the square of the way at a right angle to the line along w that passes the middle at the distance h (two features)."""
    n = (-w[1], w[0])
    return [(dot(z, n) - h) ** 2 for z in centred(rows)]


def losses(rows):
    """The sum of the squares that the best flat of dimension 0, 1, 2, ... loses."""
    s = svd(centred(rows))[1]
    return [sum(x * x for x in s[k:]) for k in range(len(s) + 1)]


def slope(rows):
    """The regression line: the slope and the height at 0, for the second feature from the first."""
    s, m = cov(rows), mean(rows)
    return s[0][1] / s[0][0], m[1] - s[0][1] / s[0][0] * m[0]


def roll(a):
    """The point at the angle a (in turns) on a rolled sheet: the radius is 1 at the start and grows by 1 with each turn."""
    return (1 + a) * cos(2 * pi * a), (1 + a) * sin(2 * pi * a)


def along_roll(a, b, steps=4000):
    p = [roll(a + (b - a) * i / steps) for i in range(steps + 1)]
    return sum(dist(x, y) for x, y in zip(p, p[1:], strict=False))


A, B = 1.125, 2.125  # two places on the roll, one turn apart

if __name__ == '__main__':
    near = lambda v, w: all(abs(a - b) < 1e-9 for a, b in zip(v, w, strict=True))
    z = centred(LEAVES)
    assert near([dot(q, q) for q in z], [18, 2, 0, 10, 10])
    assert near(kept(LEAVES, W1), [18, 2, 0, 8, 8]) and near(lost(LEAVES, W1), [0, 0, 0, 2, 2])
    # leaf 4: the shadow is (2, 2), and the short way goes from (1, 3) to it
    a = scores(LEAVES, W1)[3]
    assert near([a * w for w in W1], (2, 2)) and near([dist((1, 3), (2, 2)) ** 2], [2]) and dist((1, 3), (1, 1)) ** 2 == 4
    # kept and lost for each angle
    for t, k in ((0, 20), (45, 36), (90, 20), (135, 4)):
        assert near([sum(kept(LEAVES, unit(t))), sum(lost(LEAVES, unit(t)))], (k, 40 - k))
    assert all(abs(sum(kept(LEAVES, unit(t))) + sum(lost(LEAVES, unit(t))) - 40) < 1e-9 for t in range(181))
    # the line that moves away from the middle: 4 + 5 h^2
    assert near([sum(lost(LEAVES, W1, h)) for h in (0, 1, 2)], (4, 9, 24))
    # the five irises: the loss for k = 0, 1, 2, 3, 4
    q = losses(FIVE)
    assert [round(x, 2) for x in q] == [23.71, .34, .06, 0, 0] and [round(x, 3) for x in q[:4]] == [23.712, .336, .055, .005]
    assert all(abs(q[k] - 4 * sum(x for x, _ in directions(cov(FIVE))[k:])) < 1e-9 for k in range(5))
    assert [round(a - b, 3) for a, b in zip(q, q[1:], strict=False)] == [23.376, .28, .05, .005]
    direct = [sum(sum((a - b) ** 2 for a, b in zip(FIVE[i], rebuilt(FIVE, i, k), strict=True)) for i in range(5)) for k in range(5)]
    assert near(direct, q)
    assert [round(sqrt(x / 5), 2) for x in q[:4]] == [2.18, .26, .11, .03]
    # the first two features of the notebook as a map: what they lose, and what the first and the third lose
    column = [sum(r[j] ** 2 for r in centred(FIVE)) for j in range(4)]
    assert round(sum(column), 3) == 23.712
    pairs = {(i, j): sum(column) - column[i] - column[j] for i in range(4) for j in range(i + 1, 4)}
    assert round(min(pairs.values()), 2) == round(pairs[2, 3], 2) == 2.24 and round(pairs[0, 1], 2) == 21.47 and round(2.24 / .055) == 41
    # the regression line
    a, b = slope(LEAVES)
    assert (round(a, 9), round(b, 9)) == (.8, 1.8)
    vertical = lambda m, c: sum((y - m * x - c) ** 2 for x, y in LEAVES)
    assert near([vertical(1, 1), vertical(.8, 1.8)], (8, 7.2))
    assert near([vertical(1, 1) / 2, vertical(.8, 1.8) / 1.64], (4, 7.2 / 1.64)) and round(7.2 / 1.64, 2) == 4.39
    back = cov(LEAVES)[1][1] / cov(LEAVES)[0][1]
    assert back == 1.25
    # the roll of paper
    assert round(dist(roll(A), roll(B)), 9) == 1 and round(along_roll(A, B), 1) == 16.5
    # a ball: points spread evenly over it have the same share in each direction, so a plane keeps two thirds
    n = 200
    heights = [-1 + (2 * i + 1) / n for i in range(n)]
    ball = [(sqrt(1 - c * c) * cos(2 * pi * j / 40), sqrt(1 - c * c) * sin(2 * pi * j / 40), c) for c in heights for j in range(40)]
    v = [sum(p[k] ** 2 for p in ball) / len(ball) for k in range(3)]
    assert all(abs(x - 1 / 3) < 1e-4 for x in v)
    # the questions
    assert near([hypot(3, 4) ** 2 - 4 ** 2], [9])
    print('all numbers of 14.5 agree')
