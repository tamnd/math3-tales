"""N1 17.7: the lake in steps, half the step, both ends of a step, a drop of tea, and the messenger."""
from math import exp

DOOR = 1.5


def lake(t, y):
    """Metres per hour: what comes from the snow, less what the outlet takes."""
    return (t - y * y) / 20


def euler(f, h, end, y=0):
    """The points (time, value) of the broken line."""
    points = [(0, y)]
    for k in range(round(end / h)):
        y += h * f(k * h, y)
        points.append(((k + 1) * h, y))
    return points


def heun(f, h, end, y=0):
    points = [(0, y)]
    for k in range(round(end / h)):
        a = f(k * h, y)
        b = f(k * h + h, y + h * a)
        y += h * (a + b) / 2
        points.append(((k + 1) * h, y))
    return points


def crossing(points, level=DOOR):
    for (a, p), (b, q) in zip(points, points[1:], strict=False):
        if p < level <= q:
            return a + (b - a) * (level - p) / (q - p)
    return None


def same(t, y):
    return y


if __name__ == '__main__':
    true = heun(lake, 1 / 512, 12)
    assert abs(true[-1][1] - heun(lake, 1 / 256, 12)[-1][1]) < 1e-6
    assert [round(y, 2) for t, y in true[::1024]][:6] == [0, .1, .39, .85, 1.42, 2.02]
    assert abs(crossing(true) - 8.25) < .01  # a quarter past eight
    long = euler(lake, 2, 10)
    assert [round(y, 2) for t, y in long] == [0, 0, .2, .6, 1.16, 1.83]
    assert [round(lake(t, y), 3) for t, y in long[:5]] == [0, .1, .198, .282, .333]
    assert [round(2 * lake(t, y), 2) for t, y in long[:5]] == [0, .2, .4, .56, .67]
    eight = true[8 * 512][1]
    assert [round(100 * (eight - euler(lake, h, 8)[-1][1]), 1) for h in (2, 1, .5, .25)] == [26.3, 11.9, 5.6, 2.7]
    clocks = [round(60 * crossing(euler(lake, h, 12))) for h in (2, 1, .5, .25)]
    assert [divmod(c, 60) for c in clocks] == [(9, 1), (8, 37), (8, 26), (8, 21)]
    # the last halving moved the value by nearly as much as is still missing
    assert round(100 * (euler(lake, .25, 8)[-1][1] - euler(lake, .5, 8)[-1][1]), 1) == 2.9
    # both ends of a step: four long steps, and the value at eight is wrong by a millimetre
    both_ends = heun(lake, 2, 8)
    assert abs(both_ends[1][1] - .1) < 1e-12 and round(1000 * abs(both_ends[-1][1] - eight)) == 1
    assert divmod(round(60 * crossing(heun(lake, 2, 10))), 60) == (8, 15)
    # the first step: half of h squared times the second slope 0.05, for two hours and for one
    assert round(2 ** 2 / 2 * .05, 3) == .1 == round(true[2 * 512][1], 1) and round(true[512][1], 3) == .025 == round(1 / 2 * .05, 3)
    assert round(exp(.15 * 8), 1) == 3.3
    # the rule y' = y, start 1
    assert [round(euler(same, h, 2, 1)[-1][1], 2) for h in (.5, .25, .1)] == [5.06, 5.96, 6.73] and round(exp(2), 2) == 7.39
    table = [(exp(1) - euler(same, 1 / n, 1, 1)[-1][1], exp(1) - heun(same, 1 / n, 1, 1)[-1][1]) for n in (10, 20, 40)]
    assert [(round(p, 4), round(q, 5)) for p, q in table] == [(.1245, .0042), (.065, .00109), (.0332, .00028)]
    # the drop of tea: 10 degrees too warm, steps of an eighth of an hour
    drop = [y for t, y in euler(lambda t, y: -20 * y, .125, 1, 10)]
    assert [round(y, 1) for y in drop[:5]] == [10, -15, 22.5, -33.8, 50.6] and round(drop[-1]) == 256
    assert 10 * exp(-20 * .125) < 1
    # the messenger: half of the rest each hour
    assert round(12.8 / 2 ** 6, 9) == .2
    # the bound in the secret for the lake until eight: L = 0.15, K = 0.05, h = 1/4
    assert round(100 * .05 * .25 / .3 * (exp(1.2) - 1)) == 10
    # the questions
    assert euler(lambda t, y: t + y, .5, 1, 1)[-1][1] == 2.5 and round(2 * exp(1) - 2, 2) == 3.44
    print('ok')
