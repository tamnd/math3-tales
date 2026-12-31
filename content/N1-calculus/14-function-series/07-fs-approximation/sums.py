"""The curve with handles: every number of N1 14.7. Run it, and it checks itself."""
from math import comb


def valley(x):
    """The valley with a sharp bottom at 1/2, height in metres."""
    return abs(x - .5)


def zigzag(x, n=30):
    """The hill of Tale 14.6."""
    total = 0
    for k in range(n):
        y = 2**k * x % 1
        total += min(y, 1 - y) / 2**k
    return total


def weights(n, x):
    """How much each of the handles 0 to n counts at the place x."""
    return [comb(n, k) * x**k * (1 - x)**(n - k) for k in range(n + 1)]


def curve(heights, x):
    """The rounds of the threads: replace neighbours by a point between them until one number is left."""
    row = list(heights)
    while len(row) > 1:
        row = [(1 - x) * a + x * b for a, b in zip(row, row[1:], strict=False)]
    return row[0]


def handles(f, n):
    return [f(k / n) for k in range(n + 1)]


def through(f, n, x):
    """The polynomial of degree at most n that goes through all handles."""
    total = 0
    for k in range(n + 1):
        part = f(k / n)
        for j in range(n + 1):
            if j != k:
                part *= (n * x - j) / (k - j)
        total += part
    return total


def gap(g, f, points=400):
    return max(abs(g(i / points) - f(i / points)) for i in range(points + 1))


if __name__ == '__main__':
    five = handles(valley, 4)
    assert [round(curve(five, x), 3) for x in (0, .25, .5, .75, 1)] == [.5, .277, .188, .277, .5]
    row, rounds = five, []
    while len(row) > 1:
        row = [(a + b) / 2 for a, b in zip(row, row[1:], strict=False)]
        rounds.append(row)
    assert rounds == [[.375, .125, .125, .375], [.25, .125, .25], [.1875, .1875], [.1875]]
    # the beads and the weights give the same wire
    for n in (4, 11):
        for x in (.1, .3, .77):
            by_weight = sum(w * h for w, h in zip(weights(n, x), handles(zigzag, n), strict=True))
            assert abs(by_weight - curve(handles(zigzag, n), x)) < 1e-12
    for n, through_all, wire in ((4, '0.074', .188), (10, '0.33', .123), (16, '5.6', .098), (20, '48', .088)):
        assert f'{gap(lambda x, n=n: through(valley, n, x), valley, 2000):.2g}' == through_all
        assert round(gap(lambda x, n=n: curve(handles(valley, n), x), valley), 3) == wire
    assert [round(curve(handles(valley, n), .5), 3) for n in (4, 16, 64, 256)] == [.188, .098, .05, .025]
    assert [round(w, 2) for w in weights(4, .3)] == [.24, .41, .26, .08, .01]
    # the average squared distance is x(1-x)/n, and the far handles weigh at most 1/(4 n d d)
    for n in (4, 16, 64, 256):
        for x in (.1, .3, .5):
            assert abs(sum(w * (k / n - x)**2 for k, w in enumerate(weights(n, x))) - x * (1 - x) / n) < 1e-12
            assert sum(w for k, w in enumerate(weights(n, x)) if abs(k / n - x) >= .1) <= 1 / (4 * n * .01)
    wire = [sum(w * h for w, h in zip(weights(256, i / 1024), handles(zigzag, 256), strict=True)) for i in range(1025)]
    assert round(max(abs(wire[i] - zigzag(i / 1024)) for i in range(1025)), 2) == .08
    print('ok')
