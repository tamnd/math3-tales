"""The numbers of A1 9.2: a poll in the city, a walk from door to door, and twenty marbles."""
from fractions import Fraction as F
from math import ceil, log

ALPHA = F(17, 20)
FOUR = {0: [1, 3], 1: [3], 2: [0], 3: [2]}  # Astronomer, Baker, Captain, Doctor: who names whom
SISTERS = {0: [1, 3], 1: [3], 2: [0], 3: [2, 4], 4: [5], 5: [4]}  # the Doctor names a sister too, and the sisters name each other
SILENT = {0: [1, 3], 1: [3], 2: [0], 3: []}
COUSINS = {**FOUR, **{i: [1] for i in range(4, 16)}}  # twelve cousins name the Baker


def matrix(names, repair=True):
    """Column j divides the rank of j between the persons that j names. A silent person names everybody, if repair is true."""
    n = len(names)
    m = [[F(0)] * n for _ in range(n)]
    for j, out in names.items():
        out = out or (range(n) if repair else [])
        for i in out:
            m[i][j] += F(1, len(out))
    return m


def rounds(names, alpha, k, repair=True, start=None):
    n, m = len(names), [[float(v) for v in row] for row in matrix(names, repair)]
    r = start or [1 / n] * n
    out = [r]
    for _ in range(k):
        r = [float(alpha) * sum(m[i][j] * r[j] for j in range(n)) + (1 - float(alpha)) / n * (sum(r) if alpha != 1 else 0) for i in range(n)]
        out.append(r)
    return out


def rank(names, alpha=ALPHA):
    return rounds(names, alpha, 3000)[-1]


def percent(r, digits=1):
    return [round(100 * float(v), digits) for v in r]


VOTES = [sum(i in out for out in COUSINS.values()) for i in range(4)]
SHOWN = (0, 1, 2, 5, 10, 20, 40)
TABLE = [percent(rounds(FOUR, ALPHA, 40)[k]) for k in SHOWN]

if __name__ == '__main__':
    assert VOTES == [1, 13, 1, 2] and sum(VOTES) == 17
    # the circle closes: 2, 1, 2, 2
    m = matrix(FOUR)
    r = [F(2, 7), F(1, 7), F(2, 7), F(2, 7)]
    assert [sum(m[i][j] * r[j] for j in range(4)) for i in range(4)] == r
    assert m == [[0, 0, 1, 0], [F(1, 2), 0, 0, 0], [0, 0, 0, 1], [F(1, 2), 1, 0, 0]]
    assert percent(r) == [28.6, 14.3, 28.6, 28.6]
    # three faults
    silent = rounds(SILENT, 1, 4, repair=False)
    assert [round(sum(x), 3) for x in silent] == [1, .75, .375, .125, 0]
    trap = rounds(SISTERS, 1, 40)
    assert percent(trap[10]) == [2.6, 1.4, 2.2, 3.3, 45.7, 44.8] and max(trap[40][:4]) < 1e-3
    two = {0: [1], 1: [0]}
    assert [x[0] for x in rounds(two, 1, 4, start=[1, 0])] == [1, 0, 1, 0, 1]
    # the marbles
    assert ALPHA == F(85, 100) and (1 - ALPHA) / 4 == F(375, 10000) and ALPHA / 2 + F(375, 10000) == F(4625, 10000)
    assert percent(rank(FOUR), 2) == [27.67, 15.51, 28.14, 28.69] and TABLE[-1] == percent(rank(FOUR)) == [27.7, 15.5, 28.1, 28.7]
    assert percent(rank(SISTERS)) == [8.8, 6.2, 7.4, 11.5, 34.3, 31.7]
    assert TABLE == [[25, 25, 25, 25], [25, 14.4, 25, 35.6], [25, 14.4, 34, 26.6], [26.2, 14.9, 29.1, 29.9], [28.1, 15.4, 28.1, 28.3], [27.7, 15.5, 28.2, 28.7],
                     [27.7, 15.5, 28.1, 28.7]]
    # the error: at most alpha times as large in each round, whatever the two starts are
    a, b = rounds(FOUR, ALPHA, 30, start=[1, 0, 0, 0]), rounds(FOUR, ALPHA, 30, start=[0, 0, 0, 1])
    for x, y, u, v in zip(a, b, a[1:], b[1:], strict=False):
        assert sum(abs(p - q) for p, q in zip(u, v, strict=True)) <= .85 * sum(abs(p - q) for p, q in zip(x, y, strict=True)) + 1e-12
    assert [ceil(log(1e-6) / log(x)) for x in (.5, .85, .99)] == [20, 86, 1375]
    assert percent(rank(FOUR, F(1, 2))) == [25.9, 19, 26.7, 28.4] and percent(rank(FOUR, 0)) == [25] * 4
    # the front page: thirteen votes, and still the last of the four
    page = rank(COUSINS)
    assert percent(page[:5]) == [20.5, 19.2, 23, 26, .9] and max(page) == page[3]
    # each cousin also helps the Doctor, because the Baker names the Doctor: the Doctor stays before him with any number of cousins
    for c in (0, 12, 100):
        q = rounds({**FOUR, **{i: [1] for i in range(4, 4 + c)}}, ALPHA, 60)[-1]
        assert max(q) == q[3] > q[1]
    e = F(1275, 10000)  # the share that comes from the cousins when there are very many of them
    a = F(17, 20) ** 2  # the Astronomer gets this part of the Doctor's rank
    doctor = ALPHA * e / (1 - ALPHA * a / 2 - ALPHA ** 2 * a / 2)
    baker = e + ALPHA * a / 2 * doctor
    assert doctor == ALPHA * a / 2 * doctor + ALPHA * baker and doctor > baker
    # if he names a cousin and not the Doctor, he wins: the method can be cheated
    cheat = rank({**COUSINS, 1: [4]})
    assert percent(cheat[:5]) == [3.5, 43.2, 3, 2.4, 37.6] and max(cheat) == cheat[1], percent(cheat[:5])
