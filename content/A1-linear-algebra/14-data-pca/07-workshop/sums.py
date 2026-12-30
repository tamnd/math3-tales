"""The numbers of the workshop of A1 chapter 14: the play with the turning line, the drawer, the cake, the puzzles, and the last crossing of the river."""
import runpy
from math import asin, atan2, degrees, dist, sqrt
from pathlib import Path

HERE = Path(__file__).parent
SIX = runpy.run_path(str(HERE.with_name('06-iris') / 'sums.py'))
THREE = runpy.run_path(str(HERE.with_name('03-principal-components') / 'sums.py'))
IRIS, KINDS = SIX['IRIS'], SIX['KINDS']
LEAVES, SLIP, W1 = (THREE[k] for k in ('LEAVES', 'SLIP', 'W1'))
along, centred, cov, directions, mean, scores, unit = (THREE[k] for k in 'along centred cov directions mean scores unit'.split())

# the drawer: length, and width at the widest place, in centimetres
TEA, SOUP, KNIFE = [(13, 3), (14, 3), (15, 3)], [(19, 4), (20, 4), (21, 4)], [(22, 2), (23, 2), (24, 2)]
DRAWER = TEA + SOUP + KNIFE
(BIG, LONG), (SMALL, WIDE) = directions(cov(DRAWER))
FORK = (20, 2.5)

# the cake: each guest takes a twentieth of what is left
eaten = lambda k: 1 - .95 ** k
ENOUGH = next(k for k in range(1, 1001) if eaten(k) >= .95)

# the river: 100 metres wide, 1 metre to the east in each second. Oliver rows 2 metres in each second
RIVER, STRAIGHT, AIMED = (1, 0), (0, 2), (-1, sqrt(3))


def on_line(point, w, rows):
    return sum((a - m) * b for a, m, b in zip(point, mean(rows), w, strict=True))


def crossing(oars):
    """The time over the river, and how far east of the oak the boat lands."""
    east, north = oars[0] + RIVER[0], oars[1] + RIVER[1]
    return 100 / north, 100 / north * east


if __name__ == '__main__':
    r = lambda xs, d=2: [round(x, d) + 0 for x in xs]
    best = lambda rows: max(range(180), key=lambda t: along(cov(rows), unit(t)))
    # the play
    assert best(LEAVES) == 45 and best(SLIP) == 11 and round(along(cov(LEAVES), unit(45)), 9) == 9
    assert r([along(cov(LEAVES), unit(t)) for t in (30, 40, 50, 60)]) == [8.46, 8.94, 8.94, 8.46]
    angles = (0, 11, 20, 45, 70, 90, 135)  # the table for a reader on paper
    assert r([along(cov(LEAVES), unit(t)) for t in angles]) == [5, 6.5, 7.57, 9, 7.57, 5, 1]
    assert r([along(cov(SLIP), unit(t)) for t in angles]) == [25, 25.77, 25.23, 19, 9.91, 5, 11]
    assert round(along(cov(SLIP), unit(11)), 1) == 25.8 and round(along(cov(SLIP), unit(45)), 9) == 19
    # the drawer
    assert tuple(mean(DRAWER)) == (19, 3) and cov(DRAWER) == [[16.5, -1.125], [-1.125, .75]]
    assert r([BIG, SMALL]) == [16.58, .67] and round(100 * BIG / (BIG + SMALL), 1) == 96.1
    assert r(LONG) == [1, -.07] and r(WIDE) == [.07, 1]
    first, second = scores(DRAWER, LONG), scores(DRAWER, WIDE)
    assert r(first, 1) == [-6, -5, -4, -.1, .9, 1.9, 3.1, 4.1, 5.1]
    assert r(second, 1) == [-.4, -.4, -.3, 1, 1.1, 1.1, -.8, -.7, -.6]
    # the first scores leave a wide gap after the teaspoons and hardly one between soup spoons and knives
    assert round(first[3] - first[2], 1) == 3.9 and round(first[6] - first[5], 1) == 1.1 and round(first[4] - first[3], 1) == 1
    fork = on_line(FORK, LONG, DRAWER), on_line(FORK, WIDE, DRAWER)
    assert r(fork, 1) == [1, -.4]
    in_mm = cov([(x, 10 * y) for x, y in DRAWER])
    assert in_mm == [[16.5, -11.25], [-11.25, 75]] and abs(directions(in_mm)[0][1][1]) > .98
    # in millimetres the first score alone makes three heaps
    alone = r(scores([(x, 10 * y) for x, y in DRAWER], directions(in_mm)[0][1]), 1)
    assert alone == [1.1, .9, .7, 9.8, 9.6, 9.5, -10.4, -10.6, -10.7] and tuple(mean(SLIP)) == (6, 5)
    # the cake
    assert ENOUGH == 59 and r([100 * eaten(k) for k in (1, 14, 28, 59)], 1) == [5, 51.2, 76.2, 95.2] and eaten(58) < .95 and .95 ** 1000 < 1e-22
    # puzzles 1 to 3: a table with 200 flowers, every row copied twice, a matrix that is no covariance matrix
    assert 6 * 7 // 2 == 21
    twice = cov(LEAVES * 2)
    ratios = [x / y for a, b in zip(twice, cov(LEAVES), strict=True) for x, y in zip(a, b, strict=True)]
    assert mean(LEAVES * 2) == mean(LEAVES) and r(ratios, 9) == [round(8 / 9, 9)] * 4
    assert along([[4, 3], [3, 2]], (2, -3)) == -2 and 3 / sqrt(4 * 2) > 1
    # puzzle 4: a straight line, and a cross
    line, cross = [(1, 2), (2, 4), (3, 6), (4, 8), (5, 10)], [(1, 0), (-1, 0), (0, 1), (0, -1)]
    assert cov(line) == [[2.5, 5], [5, 10]] and r([x for x, _ in directions(cov(line))], 9) == [12.5, 0]
    assert r(cov(cross)[0] + cov(cross)[1], 9) == [round(2 / 3, 9), 0, 0, round(2 / 3, 9)]
    # puzzle 6: the sepals of all flowers and of each species
    sepal = [f[:2] for f in IRIS]
    assert round(cov(sepal)[0][1], 2) == -.04 and [round(cov([sepal[i] for i in k])[0][1], 2) for k in KINDS] == [.10, .09, .09]
    assert [r(mean([sepal[i] for i in k]), 1) for k in KINDS] == [[5, 3.4], [5.9, 2.8], [6.6, 3]]
    # puzzle 7: two standardized columns with the correlation r
    for q in (.8, .3):
        (a, u), (b, _) = directions([[1, q], [q, 1]])
        assert r([a, b], 9) == r([1 + q, 1 - q], 9) and round(degrees(atan2(u[1], u[0])), 6) == 45
    # puzzle 8: the squares of all distances between two leaves, in the plane and on the best line
    pairs = [(i, j) for i in range(5) for j in range(i)]
    t = scores(LEAVES, W1)
    assert len(pairs) == 10 and round(sum(dist(LEAVES[i], LEAVES[j]) ** 2 for i, j in pairs), 9) == 200 == 5 * 40
    assert round(sum((t[i] - t[j]) ** 2 for i, j in pairs), 9) == 180
    # the page of the summer: the average chapter, and the two crossings
    assert sum(range(1, 15)) / 14 == 7.5
    assert crossing(STRAIGHT) == (50, 50) and round(sqrt(AIMED[0] ** 2 + AIMED[1] ** 2), 9) == 2 and r(crossing(AIMED), 1) == [57.7, 0]
    assert round(sqrt(3), 2) == 1.73 and round(degrees(asin(1 / 2)), 9) == 30
    print('all numbers of the workshop agree')
