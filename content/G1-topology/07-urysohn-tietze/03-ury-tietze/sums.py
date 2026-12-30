"""The numbers of tale 7.3. The finger goes along a strip of 10 dm. The parts from 0 to 3 and from 7 to 10 are ready."""
from bisect import bisect_right

KNOTS = [(0, -1), (1, -.9), (2, -.2), (3, .1), (7, .4), (8, .1), (9, .8), (10, 1)]
STEPS = 100  # points of the grid for each decimetre
GRID = [i / STEPS for i in range(10 * STEPS + 1)]
READY = [i for i, x in enumerate(GRID) if x <= 3 or x >= 7]


def wanted(x):
    """The colour that is there already, between the knots on straight pieces. Black is -1, middle grey 0, white 1."""
    k = min(bisect_right([a for a, _ in KNOTS], x), len(KNOTS) - 1)
    (a, u), (b, v) = KNOTS[k - 1], KNOTS[k]
    return u + (v - u) * (x - a) / (b - a)


def reach(marks):
    """The distance of each grid point from the marked points, or None if there are none."""
    if not marks:
        return None
    out, last = [1e9] * len(GRID), -1e9
    todo = set(marks)
    for i in range(len(GRID)):
        last = i if i in todo else last
        out[i] = (i - last) / STEPS
    last = 1e9
    for i in reversed(range(len(GRID))):
        last = i if i in todo else last
        out[i] = min(out[i], (last - i) / STEPS)
    return out


def layer(rest, c):
    """One layer for the colours rest, which are at most c in size: -c/3 where rest <= -c/3, c/3 where rest >= c/3."""
    dark, pale = reach([i for i in READY if rest[i] <= -c / 3 + 1e-12]), reach([i for i in READY if rest[i] >= c / 3 - 1e-12])
    if dark is None or pale is None:
        return [c / 3 if dark is None else -c / 3] * len(GRID)
    return [c / 3 * (a - b) / (a + b) for a, b in zip(dark, pale, strict=True)]


def paint(n):
    """The sums after 0, 1, ..., n layers, and the largest error on the ready part after each of them."""
    done, sums, errors = [0] * len(GRID), [[0] * len(GRID)], [max(abs(wanted(GRID[i])) for i in READY)]
    for k in range(n):
        rest = [wanted(x) - d for x, d in zip(GRID, done, strict=True)]
        done = [d + h for d, h in zip(done, layer(rest, (2 / 3) ** k), strict=True)]
        sums.append(done)
        errors.append(max(abs(wanted(GRID[i]) - done[i]) for i in READY))
    return sums, errors


def line(x):
    """Oliver on the strip: a straight line across the gap from 3 to 7."""
    return .1 + (x - 3) / 4 * (.4 - .1) if 3 < x < 7 else wanted(x)


SUMS, ERRORS = paint(12)
PLACES = [0, 2, 5, 8, 10]  # valley, slope, the middle of the gap, meadow, snow. The table of the tale shows 0, 5 and 8
LAYERS = [1, 2, 3, 6, 10]


def at(n, x):
    """The colour at the place x after n layers."""
    return SUMS[n][round(x * STEPS)]


if __name__ == '__main__':
    assert [round(wanted(x), 2) for x in (0, 2, 3, 7, 8, 10)] == [-1, -.2, .1, .4, .1, 1] and round(line(5), 2) == .25
    # the table of the colours after some layers
    assert [[round(at(n, x), 2) for x in PLACES] for n in LAYERS] == [
        [-.33, -.31, .08, .3, .33], [-.56, -.34, .14, .48, .56], [-.7, -.46, .1, .33, .7], [-.91, -.25, .12, .12, .91], [-.98, -.21, .13, .11, .98]]
    # the meadow wants 0.1. With no paint the error is 0.1, after two layers it is 0.38
    assert round(at(2, 8) - wanted(8), 2) == .38 and round(at(1, 8) - wanted(8), 2) == .2
    assert round(at(3, 8) - wanted(8), 2) == .23 and round(at(10, 8) - wanted(8), 2) == .01
    # one layer: the three cases, for a colour u from -1 to 1 and a layer h
    for k in range(-60, 61):
        u = k / 60
        for h in ([1 / 3] if u >= 1 / 3 else [-1 / 3] if u <= -1 / 3 else [-1 / 3, 0, 1 / 3]):
            assert abs(u - h) <= 2 / 3 + 1e-12
    # the thickness of the layers and the bound of the error. The snow and the valley really have this error
    for n in range(1, 13):
        assert abs(sum((2 / 3) ** (k - 1) / 3 for k in range(1, n + 1)) - (1 - (2 / 3) ** n)) < 1e-12
        assert abs(ERRORS[n] - (2 / 3) ** n) < 1e-9
        steps = [abs(a - b) for a, b in zip(SUMS[n], SUMS[n - 1], strict=True)]
        assert max(steps) <= (2 / 3) ** (n - 1) / 3 + 1e-9  # in the gap too
    assert [round((2 / 3) ** n, 4) for n in (1, 2, 3, 4, 10)] == [.6667, .4444, .2963, .1975, .0173]
    assert [round((2 / 3) ** (n - 1) / 3, 4) for n in (1, 2, 3, 4, 10)] == [.3333, .2222, .1481, .0988, .0087]
    assert (2 / 3) ** 10 < 1 / 50 and (2 / 3) ** 20 < 1 / 3000
    # the finger and a demand of 1/10: nine layers, then all later ones together
    assert round((2 / 3) ** 9, 3) == .026 and .04 + .026 + .0261 < .1
    # question 1: the error is below 1/10 after six layers, not after five
    assert (2 / 3) ** 6 < .1 < (2 / 3) ** 5
    # question 2: 0.2 up to the place 1, 0.8 from the place 4 on, a straight line between them
    assert abs(.2 + (3 - 1) / (4 - 1) * (.8 - .2) - .6) < 1e-12
    print('ok')
