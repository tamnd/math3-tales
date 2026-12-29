"""The numbers of A1 11.3: the marks of the willow, the curve through all five, the line, and what they say when the last mark is covered."""
from fractions import Fraction as F

WILLOW = [2, 3, 5, 5, 8]
SATURDAY = F(31, 7)                                              # three days after the fifth Wednesday


def fit(ys, degree):
    """The coefficients of the polynomial with the least sum of squares, from the normal equations."""
    n = degree+1; ts = range(len(ys))
    m = [[F(sum(t**(i+j) for t in ts)) for j in range(n)]+[F(sum(y*t**i for t, y in zip(ts, ys, strict=False)))] for i in range(n)]
    for i in range(n):
        p = next(r for r in range(i, n) if m[r][i]); m[i], m[p] = m[p], m[i]
        m[i] = [x/m[i][i] for x in m[i]]
        for r in range(n):
            if r != i: m[r] = [x-m[r][i]*y for x, y in zip(m[r], m[i], strict=False)]
    return [r[-1] for r in m]


def at(c, t): return sum(x*t**i for i, x in enumerate(c))


def errors(c, ys): return [y-at(c, t) for t, y in enumerate(ys)]


def squares(e): return sum(x*x for x in e)


def onward(ys, steps):
    """Go on with the table of differences: the last row stays as it is."""
    rows = [list(ys)]
    while len(rows[-1]) > 1: rows.append([b-a for a, b in zip(rows[-1], rows[-1][1:], strict=False)])
    for _ in range(steps):
        rows[-1].append(rows[-1][-1])
        for up, down in zip(rows[-2::-1], rows[:0:-1], strict=False): up.append(up[-1]+down[-1])
    return rows


# the line through the errors: it misses all five marks
line = fit(WILLOW, 1)
assert line == [F(9, 5), F(7, 5)]
assert errors(line, WILLOW) == [F(1, 5), F(-1, 5), F(2, 5), -1, F(3, 5)] and sum(errors(line, WILLOW)) == 0 and squares(errors(line, WILLOW)) == F(8, 5)
assert F(sum(WILLOW), 5) == F(23, 5) == at(line, 2)              # through the mean point (2, 4.6)
tops = [(t-2)*(y-F(23, 5)) for t, y in enumerate(WILLOW)]
assert tops == [F(26, 5), F(8, 5), 0, F(2, 5), F(34, 5)] and sum(tops) == 14 and sum((t-2)**2 for t in range(5)) == 10
assert at(line, SATURDAY) == 8 and at(line, 5) == F(44, 5)

# the curve through all five
curve = fit(WILLOW, 4)
assert curve == [2, F(-5, 2), F(17, 3), F(-5, 2), F(1, 3)] and not any(errors(curve, WILLOW))
assert 13.1 < at(curve, SATURDAY) < 13.2 and at(curve, 5) == 27
assert at(curve, F(1, 4)) < 2 and at(curve, F(11, 4)) > 5       # on this curve the tree gets shorter in the first and in the fourth week
assert onward(WILLOW, 1) == [[2, 3, 5, 5, 8, 27], [1, 2, 0, 3, 19], [1, -2, 3, 16], [-3, 5, 13], [8, 8]]
assert onward(WILLOW, 2)[0][-1] == 83

# the last mark is covered
four = WILLOW[:4]
told = [(squares(errors(fit(four, d), four)), at(fit(four, d), 4)) for d in (1, 2, 3)]
assert told == [(F(7, 10), F(13, 2)), (F(9, 20), F(21, 4)), (0, 0)]
assert fit(four, 1) == [F(21, 10), F(11, 10)] and 8-F(13, 2) == F(3, 2)
# all five marks: each number more makes the errors smaller
assert [float(squares(errors(fit(WILLOW, d), WILLOW))) for d in (1, 2)] == [1.6, 46/35]
assert [round(float(at(fit(WILLOW, d), SATURDAY)), 1) for d in (1, 2, 3, 4)] == [8.0, 8.6, 9.6, 13.1]

# the light of Henry
light = [F(3, 2), F(9, 2), F(5), F(11, 2), F(17, 2)]
bent = fit(light, 4)
assert at(bent, 12) == F(845, 2) and at(bent, 12)-2*180 == F(125, 2)   # 422.5 fingers, twice round the sky and 62.5 more
assert at(fit(light, 1), 12) == 20 and at(fit(light[:4], 3), 4) == F(17, 2)

# puzzles
candle = [9, 8, 4]
c = fit(candle, 1)
assert c == [F(19, 2), F(-5, 2)] and errors(c, candle) == [F(-1, 2), 1, F(-1, 2)] and -c[0]/c[1] == F(19, 5)
weeks = (3.844e8/0.1-1.8)/1.4                                    # the moon is 384,400 kilometres away, a hand is 10 centimetres
assert 52e6 < weeks/52.18 < 53e6
