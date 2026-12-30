"""Numbers of A1 8.7: rabbits month by month, the golden number and other rules that look back two steps."""
from math import sqrt

M = ((1, 1), (1, 0))
PHI, PSI = (1 + sqrt(5)) / 2, (1 - sqrt(5)) / 2


def go(m, v):
    return tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in m)


def run(p, q, a, b, n):
    """The first n numbers of the rule: next = p times this + q times the one before."""
    out = [a, b]
    while len(out) < n:
        out.append(p * out[-1] + q * out[-2])
    return out


def farm(n):
    """(young pairs, grown pairs) in the months 1 to n."""
    out = [(1, 0)]
    while len(out) < n:
        young, grown = out[-1]
        out.append((grown, grown + young))
    return out


F = run(1, 1, 0, 1, 40)

if __name__ == '__main__':
    assert F[1:13] == [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144] and F[24] == 46368 and 2 ** 11 == 2048
    assert [y + g for y, g in farm(24)] == F[1:25]
    assert farm(6) == [(1, 0), (0, 1), (1, 1), (1, 2), (2, 3), (3, 5)]
    v = (1, 0)
    for k in range(1, 30):
        assert v == (F[k], F[k - 1])
        v = go(M, v)
    for x in (PHI, PSI):
        assert abs(x * x - x - 1) < 1e-12 and all(abs(a - x * b) < 1e-12 for a, b in zip(go(M, (x, 1)), (x, 1), strict=True))
    assert round(PHI, 6) == 1.618034 and round(PSI, 6) == -.618034 and abs(PHI - PSI - sqrt(5)) < 1e-12
    assert all(abs((PHI ** k - PSI ** k) / sqrt(5) - F[k]) < 1e-6 and round(PHI ** k / sqrt(5)) == F[k] for k in range(1, 30))
    table = [(k, round(PHI ** k / sqrt(5), 4), round(PSI ** k / sqrt(5), 4)) for k in (1, 2, 3, 6, 12)]
    assert table == [(1, .7236, -.2764), (2, 1.1708, .1708), (3, 1.8944, -.1056), (6, 8.0249, .0249), (12, 144.0014, .0014)]
    assert 1 / sqrt(5) < .5 and round(abs(PSI) / PHI, 2) == .38
    assert [round(F[k + 1] / F[k], 3) for k in range(1, 9)] == [1, 2, 1.5, 1.667, 1.6, 1.625, 1.615, 1.619]
    other = run(1, 1, 1, 3, 12)
    assert other[:7] == [1, 3, 4, 7, 11, 18, 29] and round(29 / 18, 3) == 1.611 and round(other[11] / other[10], 3) == 1.618
    two = run(1, 2, 0, 1, 20)
    assert two[1:9] == [1, 1, 3, 5, 11, 21, 43, 85] and all(3 * a == 2 ** k - (-1) ** k for k, a in enumerate(two))
    assert (2 ** 5 + 1) / 3 == two[5]
    double = run(4, -4, 0, 1, 20)
    assert double[1:6] == [1, 4, 12, 32, 80] and all(2 * a == k * 2 ** k for k, a in enumerate(double))
    # question: stairs with steps of one or two
    stairs = run(1, 1, 1, 2, 10)
    assert stairs[4] == 8
    assert run(5, -6, 0, 1, 6) == [3 ** k - 2 ** k for k in range(6)]
    print('ok')
