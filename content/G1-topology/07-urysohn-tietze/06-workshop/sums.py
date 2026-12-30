"""The numbers of the workshop of G1 Chapter 7: beetles between outlines, nine glasses of tea, a number that is guessed in thirds, and the puzzles."""
from fractions import Fraction as F

BEETLES = [F(1, 2), F(3, 8), F(5, 8), F(1, 3), F(7, 10)]
POUR = [[(1, 5, 16), (9, 5, 16)], [(1, 3, 8), (5, 3, 8), (5, 7, 8), (9, 7, 8)], [(a, b, 4) for b in (2, 4, 6, 8) for a in (b - 1, b + 1)]]
SECRET = F(8, 10)


def gap(shade, n):
    """After n rounds: the two outlines next to the beetle, or only one if it sits on it."""
    k, rest = divmod(shade * 2 ** n, 1)
    return (F(k, 2 ** n),) if rest == 0 else (F(k, 2 ** n), F(k + 1, 2 ** n))


def glasses():
    """The spoons and the water in the glasses at the start and after each round. The glass 1 has only tea, the glass 9 only water."""
    full, water = {1: 36, 9: 36}, {1: F(0), 9: F(1)}
    states = [(dict(full), dict(water))]
    for pours in POUR:
        new, wet = dict(full), {}
        for a, b, spoons in pours:
            new[a] -= spoons
            new[b] = new.get(b, 0) + spoons
            wet[b] = wet.get(b, 0) + spoons * water[a]
        water.update({b: w / new[b] for b, w in wet.items()})
        full = new
        states.append((dict(full), dict(water)))
    return states


def thirds(secret, rounds):
    """Each round: the answer (1 high, 0 middle, -1 low), the sum so far, what is missing, and the bound for it."""
    total, bound, out = F(0), F(1), []
    for _ in range(rounds):
        miss = secret - total
        answer = 1 if miss >= bound / 3 else -1 if miss <= -bound / 3 else 0
        total += answer * bound / 3
        bound *= F(2, 3)
        assert abs(secret - total) <= bound
        out.append((answer, total, secret - total, bound))
    return out


if __name__ == '__main__':
    assert [next((n for n in range(1, 60) if len(gap(b, n)) == 1), None) for b in BEETLES] == [1, 3, 3, None, None]
    assert [gap(F(1, 3), n) for n in range(1, 6)] == [(0, F(1, 2)), (F(1, 4), F(1, 2)), (F(1, 4), F(3, 8)), (F(5, 16), F(3, 8)), (F(5, 16), F(11, 32))]
    assert [gap(F(7, 10), n) for n in range(1, 6)] == [(F(1, 2), 1), (F(1, 2), F(3, 4)), (F(5, 8), F(3, 4)), (F(11, 16), F(3, 4)), (F(11, 16), F(23, 32))]
    assert [gap(F(3, 8), n) for n in (1, 2, 3)] == [(0, F(1, 2)), (F(1, 4), F(1, 2)), (F(3, 8),)]
    assert [gap(F(5, 8), n) for n in (1, 2, 3)] == [(F(1, 2), 1), (F(1, 2), F(3, 4)), (F(5, 8),)]
    tea = glasses()
    assert [sorted(full.items()) for full, _ in tea] == [
        [(1, 36), (9, 36)], [(1, 20), (5, 32), (9, 20)], [(1, 12), (3, 16), (5, 16), (7, 16), (9, 12)], [(k, 8) for k in range(1, 10)]]
    assert all(tea[-1][1][k] == F(k - 1, 8) for k in range(1, 10)) and 9 * 8 == 72 == 36 + 36
    game = thirds(SECRET, 5)
    assert [g[0] for g in game] == [1, 1, 1, 0, 1]
    assert [round(float(g[1]), 3) for g in game] == [.333, .556, .704, .704, .77]
    assert [round(float(g[2]), 3) for g in game] == [.467, .244, .096, .096, .03]
    assert [round(float(g[3]), 3) for g in game] == [.667, .444, .296, .198, .132]
    assert F(2, 3) ** 11 > F(1, 100) > F(2, 3) ** 12
    assert all(abs(thirds(F(k, 50), 12)[-1][2]) < F(1, 100) for k in range(-50, 51))
    # puzzle 1
    assert F(1, 1 + 2) == F(1, 3) and F(5, 2) - 1 == 4 - F(5, 2)
    # puzzle 2
    assert F(1, 2 ** 9) > F(1, 1000) > F(1, 2 ** 10) and sum(2 ** (n - 1) for n in range(1, 11)) == 1023
    # puzzle 3
    assert 1 + 2 * F(3, 4) == F(5, 2)
    # puzzle 4
    assert [sum(F(1, 3) * F(2, 3) ** k for k in range(n)) for n in (1, 2, 3)] == [F(1, 3), F(5, 9), F(19, 27)] and 1 - F(19, 27) == F(8, 27)
    # puzzle 5, and the two neighbours of the number game
    assert F(2, 10) + F(7, 10) == F(9, 10) and [thirds(F(k, 100), 1)[0][0] for k in (33, 34)] == [0, 1]
    # puzzle 6
    a, b = [F(1, 4), F(3, 4)], [F(1, 2), F(1, 3), F(1, 6)]
    assert sum(x * y for x in a for y in b) == 1
    # puzzle 9: with three points in which each single point is closed, each set is open
    points = frozenset({1, 2, 3})
    closed = {frozenset()} | {frozenset({p}) for p in points}
    closed |= {x | y for x in closed for y in closed}
    closed |= {x | y for x in closed for y in closed}
    assert len({points - c for c in closed}) == 8
    print('ok')
