"""The numbers of D1 7.3: the tower of discs, the paths of the paver, a gate among stones, and rows with a yellow shirt."""
from decimal import Decimal, getcontext
from itertools import product

SIZE = 12
getcontext().prec = 60
ROOT5 = Decimal(5).sqrt()
G, H = (1 + ROOT5) / 2, (1 - ROOT5) / 2      # the golden number and its partner


def times(a, b, size=SIZE):
    a, b = a + [0] * size, b + [0] * size
    return [sum(a[k] * b[n - k] for k in range(n + 1)) for n in range(size)]


def repeat(first, rule, size=SIZE):
    line = list(first)
    while len(line) < size:
        line.append(rule(line, len(line)))
    return line


def moves(n, a=0, b=1, c=2):
    """The tower of n discs, move by move."""
    return moves(n - 1, a, c, b) + [(a, b)] + moves(n - 1, c, b, a) if n else []


TOWER = repeat([0], lambda t, n: 2 * t[-1] + 1)
PAVER = repeat([1, 1], lambda t, n: t[-1] + t[-2], 60)
GATE = repeat([1, 4], lambda t, n: 4 * t[-1] - 4 * t[-2])
TOLL = repeat([1], lambda t, n: 2 * t[-1] + 3 ** n)
PATHS = [p for k in range(5) for p in product((1, 2), repeat=k) if sum(p) == 4]
FIRST = [G ** (n + 1) / ROOT5 for n in range(60)]
SECOND = [-(H ** (n + 1)) / ROOT5 for n in range(60)]


if __name__ == '__main__':
    assert TOWER[:5] == [0, 1, 3, 7, 15] and all(TOWER[n] == 2 ** n - 1 == len(moves(n)) for n in range(9))
    assert times([1, -2], TOWER) == [0] + [1] * (SIZE - 1)
    assert times(times([1, -1], [1, -2]), TOWER)[:4] == [0, 1, 0, 0]
    for n in range(12):
        assert PAVER[n] == sum(sum(p) == n for k in range(n + 1) for p in product((1, 2), repeat=k))
    assert len(PATHS) == PAVER[4] == 5 and PAVER[10] == 89 and PAVER[19] == 6765 and PAVER[50] == 20365011074
    assert times([1, -1, -1], PAVER[:SIZE]) == [1] + [0] * (SIZE - 1)
    assert abs(G + H - 1) < Decimal(10) ** -50 and abs(G * H + 1) < Decimal(10) ** -50
    assert round(G, 3) == Decimal('1.618') and round(H, 3) == Decimal('-0.618') and round(ROOT5, 3) == Decimal('2.236')
    assert all(abs(FIRST[n] + SECOND[n] - PAVER[n]) < Decimal(10) ** -30 and abs(SECOND[n]) < Decimal('.28') for n in range(60))
    assert [str(round(v, 3)) for v in FIRST[:6]] == ['0.724', '1.171', '1.894', '3.065', '4.960', '8.025']
    assert [str(round(v, 3)) for v in SECOND[:6]] == ['0.276', '-0.171', '0.106', '-0.065', '0.040', '-0.025']
    assert all(round(v, 3) + round(w, 3) == PAVER[n] for n, (v, w) in enumerate(zip(FIRST[:6], SECOND[:6], strict=True)))
    assert str(round(FIRST[10], 3)) == '88.998' and str(round(SECOND[10], 3)) == '0.002'
    # a row of n stones in two colours with one gate before, between or after them
    for n in range(8):
        assert GATE[n] == (n + 1) * 2 ** n == len({(g, r) for g in range(n + 1) for r in product('rb', repeat=n)})
    assert GATE[:4] == [1, 4, 12, 32]
    # rows of n + 1 shirts in three colours with at least one yellow shirt
    for n in range(7):
        assert TOLL[n] == 3 ** (n + 1) - 2 ** (n + 1) == sum('y' in r for r in product('wby', repeat=n + 1))
    assert TOLL[:4] == [1, 5, 19, 65] and times([1, -2], TOLL) == [3 ** n for n in range(SIZE)]
    # Think about it
    q = repeat([1, 5], lambda t, n: 5 * t[-1] - 6 * t[-2])
    assert all(q[n] == 3 * 3 ** n - 2 * 2 ** n for n in range(SIZE)) and q[:4] == TOLL[:4]
    z = repeat([2, 5], lambda t, n: 5 * t[-1] - 6 * t[-2])
    assert all(z[n] == 2 ** n + 3 ** n for n in range(SIZE)) and z[:4] == [2, 5, 13, 35] and times([1, -5, 6], z)[:3] == [2, -5, 0]
    print('ok')
