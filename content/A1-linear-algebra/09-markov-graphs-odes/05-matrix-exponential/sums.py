"""The numbers of A1 9.5: the hand of the old clock, the tea at minute five, a trolley and two handles."""
from math import cos, cosh, e, exp, factorial, hypot, pi, sin, sinh

TURN = ((0, -1), (1, 0))
VESSELS = ((-.15, .15), (.15, -.15))
TROLLEY = ((0, 1), (0, 0))
BACK = ((0, 0), (1, 0))
ONE = ((1, 0), (0, 1))
HOURS = 1.2
STEPS = (1, 2, 4, 12, 72)
TABLE = {1: (1, 1.2, 1.562), 2: (.64, 1.2, 1.36), 4: (.468, 1.092, 1.188), 12: (.389, .988, 1.062), 72: (.366, .941, 1.01)}


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def add(a, b, s=1):
    """The matrix a + s b."""
    return tuple(tuple(a[i][j] + s * b[i][j] for j in range(2)) for i in range(2))


def dot(m, x):
    return tuple(row[0] * x[0] + row[1] * x[1] for row in m)


def power(m, n):
    out = ONE
    for _ in range(n):
        out = mul(m, out)
    return out


def walk(n, t=HOURS, a=TURN, x=(1, 0)):
    """The points of n steps with the matrix I + (t/n) a."""
    out = [x]
    for _ in range(n):
        out.append(dot(add(ONE, a, t / n), out[-1]))
    return out


def terms(t=HOURS, count=7, a=TURN, x=(1, 0)):
    """The arrows of the series: t^k a^k x / k!."""
    return [tuple(t ** k / factorial(k) * v for v in dot(power(a, k), x)) for k in range(count)]


def expm(a, t=1, count=40):
    out = ((0, 0), (0, 0))
    for k in range(count):
        out = add(out, power(a, k), t ** k / factorial(k))
    return out


def near(a, b, tol=1e-9):
    return all(abs(p - q) < tol for r, s in zip(a, b, strict=True) for p, q in zip(r, s, strict=True))


def tea(t):
    g = exp(-.3 * t)
    return ((1 + g) / 2, (1 - g) / 2), ((1 - g) / 2, (1 + g) / 2)


FIRST_B = mul(expm(TROLLEY), expm(BACK))
FIRST_A = mul(expm(BACK), expm(TROLLEY))
BOTH = expm(add(TROLLEY, BACK))


def rounded(x, d):
    return tuple(round(v, d) + 0 for v in x)


if __name__ == '__main__':
    for n in STEPS:
        x = walk(n)[-1]
        assert rounded((*x, hypot(*x)), 3) == TABLE[n]
    assert [round(hypot(*v), 4) for v in terms()[:6]] == [1, 1.2, .72, .288, .0864, .0207]
    assert rounded((cos(1.2), sin(1.2)), 3) == (.362, .932) and near(expm(TURN, 1.2), ((cos(1.2), -sin(1.2)), (sin(1.2), cos(1.2))))
    assert round(exp(1.2), 2) == 3.32 and 1.2 ** 9 / factorial(9) < 2e-5 and round(2 * pi, 2) == 6.28
    assert all(near(tea(t), expm(VESSELS, t)) for t in (-1, 5, 10)) and rounded(tea(5)[0], 3) == (.612, .388)
    assert rounded(dot(tea(5), (80, 20)), 1) == (56.7, 43.3) and rounded(dot(tea(5), (90, 10)), 1) == (58.9, 41.1)
    assert rounded(dot(tea(-1), (80, 20)), 1) == (90.5, 9.5) and near(mul(tea(-1), tea(1)), ONE)
    assert rounded(power(tea(5), 2)[0], 3) == (.525, .475) and rounded(dot(tea(10), (80, 20)), 1) == (51.5, 48.5)
    assert round(exp(-1.5), 3) == .223 and round(30 * exp(-1.5), 1) == 6.7 and hypot(*terms(count=11)[9]) < 2e-5
    assert expm(TROLLEY, 3) == ((1, 3), (0, 1))
    assert dot(FIRST_B, (1, 1)) == (3, 2) and dot(FIRST_A, (1, 1)) == (2, 3) and rounded(dot(BOTH, (1, 1)), 2) == (2.72, 2.72)
    assert near(BOTH, ((cosh(1), sinh(1)), (sinh(1), cosh(1)))) and round(e, 2) == 2.72
