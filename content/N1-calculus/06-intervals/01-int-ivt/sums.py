"""Every number of N1 6.1 that a reader can check, and the heights of the path for the whole chapter."""
from fractions import Fraction as F

# height in metres at each post; a post stands every 50 metres of the map, and between two posts the path is straight
H = [800, 805, 810, 815, 820, 827, 835, 843, 851, 862, 874, 887, 901, 915, 929, 941, 952, 962, 972, 981, 990, 999, 1007, 1014, 1020, 1024, 1026,
     1024, 1020, 1014, 1007, 1000, 993, 986, 980, 976, 974, 975, 978, 982, 987, 991, 996, 1006, 1014, 1025, 1037, 1049, 1062, 1075, 1088, 1102, 1117,
     1133, 1149, 1165, 1181, 1197, 1213, 1229, 1244, 1258, 1272, 1286, 1300]
GAP, LONG, GOAL = 50, 3200, 1000


def height(x):
    i = min(int(x // GAP), 63)
    return H[i] + F(x - i * GAP) / GAP * (H[i + 1] - H[i])


def places(h):
    """All places of the path at the height h, when no stretch of the path is level at h."""
    out = set()
    for i, (a, b) in enumerate(zip(H, H[1:], strict=False)):
        if a != b and min(a, b) <= h <= max(a, b):
            out.add(i * GAP + F(h - a, b - a) * GAP)
    return sorted(out)


def halve(f, a, b, goal, steps):
    """Rows (a, b, middle, value at the middle). The left end stays below the goal, and the right end never is below it."""
    rows = []
    for _ in range(steps):
        m = F(a + b) / 2
        rows.append((F(a), F(b), m, f(m)))
        a, b = (m, b) if f(m) < goal else (a, m)
    return rows, F(a), F(b)


def p(x):
    return x**3 - x - 1


READINGS, LEFT, RIGHT = halve(height, 0, LONG, GOAL, 9)
SIX, LOW, HIGH = halve(p, 1, 2, 0, 6)

if __name__ == '__main__':
    assert len(H) == 65 and H[0] == 800 and H[-1] == 1300 and 64 * GAP == LONG
    assert max(abs(b - a) for a, b in zip(H, H[1:], strict=False)) == 16                # 16 m on 50 m, as steep as a mountain path may be
    assert [float(r[2]) for r in READINGS] == [1600, 2400, 2000, 2200, 2100, 2150, 2125, 2112.5, 2118.75]
    assert [float(r[3]) for r in READINGS] == [993, 1062, 987, 1014, 996, 1006, 1001, 998.5, 999.75]
    assert [float(r[1] - r[0]) for r in READINGS] == [3200, 1600, 800, 400, 200, 100, 50, 25, 12.5]
    assert (LEFT, RIGHT) == (F('2118.75'), 2125) and RIGHT - LEFT == F('6.25') < 7
    assert places(1000) == [F('1056.25'), 1550, 2120] and LEFT < 2120 < RIGHT
    d = F(2120, 3200)                                                                   # 53/80, so no number of halvings hits it
    assert d == F(53, 80) and d.denominator % 5 == 0
    assert 3200 * 1000 > 2**21 and 3200 * 1000 < 2**22                                  # a millimetre needs 22 halvings
    assert height(1800) == 974 < 1000 and max(H[:37]) == 1026 == height(1300)           # both ends too low, and a hump between them
    assert [q for q in places(1000) if q < 1800] == [F('1056.25'), 1550]
    # the step of the picture: 996 and 1010, 14 metres apart
    assert 1010 - 996 == 14
    # the place that is six metres too low, and an error of less than 5
    assert (994 - 5, 994 + 5) == (989, 999) and 999 < 1000 and LONG / 2**8 == 12.5 < 20
    # the equation
    assert (p(1), p(2)) == (-1, 5)
    assert [float(r[2]) for r in SIX] == [1.5, 1.25, 1.375, 1.3125, 1.34375, 1.328125]
    assert [round(float(r[3]), 3) for r in SIX] == [.875, -.297, .225, -.052, .083, .015]
    assert (float(LOW), float(HIGH)) == (1.3125, 1.328125) and HIGH - LOW == F(1, 64)
    root = 1.324717957
    assert abs(p(root)) < 1e-8 and LOW < root < HIGH
    assert 2**19 < 10**6 < 2**20                                                        # twenty halvings for a millionth
    # fractions only: x * x never is 2, and it goes from 1 to 4
    assert all((k * k != 2 * n * n) for n in range(1, 400) for k in (round(n * 2**.5), round(n * 2**.5) + 1)) and F(14, 10)**2 < 2 < F(15, 10)**2
    # the questions
    def q(x):
        return x**5 - 3 * x + 1
    assert [q(x) for x in (-2, -1, 0, 1, 2)] == [-25, 3, 1, -1, 27]
    # history: 26 inches 3.5 lines less 23 inches 2 lines is 3 inches 1.5 lines, twelve lines to the inch
    assert 26 * 12 + 3.5 - (23 * 12 + 2) == 3 * 12 + 1.5 and 23 * 12 + 2 < 25 * 12 < 26 * 12 + 3.5
    print('ok')
