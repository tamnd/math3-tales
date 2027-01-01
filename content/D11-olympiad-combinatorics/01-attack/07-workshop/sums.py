"""The numbers of the workshop of D11 Chapter 1: a ring of coins, a plate with lines, a heap of beans, and the puzzles."""
from itertools import combinations, product
from math import cos, hypot, radians, sin


def ring(n, each=3):
    """n coins lie in a ring, and each third one goes. It gives the order in which they go and the one that stays."""
    coins, at, out = list(range(1, n + 1)), 0, []
    while len(coins) > 1:
        at = (at + each - 1) % len(coins)
        out.append(coins.pop(at))
    return out, coins[0]


STAYS = [ring(n)[1] for n in range(1, 21)]



def line(turn, c):
    """The line x cos(turn) + y sin(turn) = c on a plate with the radius 1, as (a, b, c)."""
    return cos(radians(turn)), sin(radians(turn)), c


ONE_POINT = [line(0, 0), line(60, 0), line(120, 0)]
THREE = [line(75, -.2), line(24, 0), line(144, .36)]
FOUR = [line(136, .06), line(6, .04), line(107, -.18), line(49, .44)]


def parts(lines, steps=400):
    """Count the parts of the plate: two points are in one part if they lie on the same side of each line."""
    found = {}
    for i, j in product(range(-steps, steps + 1), repeat=2):
        x, y = i / steps, j / steps
        if hypot(x, y) < .995:
            sides = [a * x + b * y - c for a, b, c in lines]
            if all(abs(s) > .004 for s in sides):
                key = tuple(s > 0 for s in sides)
                n, sx, sy = found.get(key, (0, 0, 0))
                found[key] = (n + 1, sx + x, sy + y)
    return [(sx / n, sy / n) for n, sx, sy in found.values()]


def crossings(lines):
    """The points inside the plate at which two lines cross."""
    points = set()
    for (a, b, c), (d, e, f) in combinations(lines, 2):
        det = a * e - b * d
        if abs(det) > 1e-9:
            x, y = (c * e - b * f) / det, (a * f - c * d) / det
            if hypot(x, y) < 1:
                points.add((round(x, 6) + 0., round(y, 6) + 0.))
    return points


PLATE = [1 + n * (n + 1) // 2 for n in range(7)]  # the largest number of parts with 0 to 6 lines


def good(total, most, last_wins=True):
    """The heaps that one wants to leave for the other person."""
    wins = [not last_wins]  # wins[h]: whoever has to move at a heap of h can win
    for h in range(1, total + 1):
        wins.append(any(not wins[h - a] for a in range(1, min(most, h) + 1)))
    return [h for h in range(total + 1) if not wins[h]]


def creases(folds):
    """Fold a strip in half again and again. Each fold makes one crease in each layer."""
    made, layers = 0, 1
    for _ in range(folds):
        made, layers = made + layers, 2 * layers
    return made


def paid(amount):
    return any(3 * a + 5 * b == amount for a in range(amount // 3 + 1) for b in range(amount // 5 + 1))


if __name__ == '__main__':
    assert STAYS == [1, 2, 2, 1, 4, 1, 4, 7, 1, 4, 7, 10, 13, 2, 5, 8, 11, 14, 17, 20]
    assert all(ring(n)[1] == (ring(n - 1)[1] + 3 - 1) % n + 1 for n in range(2, 500))
    assert all(ring(n)[0][0] == 3 for n in range(3, 50)) and [n for n in range(1, 21) if STAYS[n - 1] == n] == [1, 2, 13, 20]
    assert PLATE == [1, 2, 4, 7, 11, 16, 22]
    assert len(parts(ONE_POINT)) == 6 and len(crossings(ONE_POINT)) == 1
    assert len(parts(THREE)) == 7 and len(crossings(THREE)) == 3
    assert len(parts(FOUR)) == 11 and len(crossings(FOUR)) == 6
    assert good(21, 3) == [0, 4, 8, 12, 16, 20] and good(21, 3, False) == [1, 5, 9, 13, 17, 21]
    assert good(30, 3) == [0, 4, 8, 12, 16, 20, 24, 28]  # 30 are missing at the start: say 2, and 28 are missing
    assert all(good(60, k) == list(range(0, 61, k + 1)) for k in range(1, 10))
    assert creases(3) == 7 and creases(10) == 1023
    assert sum('7' in str(n) for n in range(100, 1000)) == 252 == 900 - 8 * 9 * 9
    orders = [[sum(1 for p, w in zip(combinations(range(5), 2), won, strict=True) if p[w] == k) for k in range(5)] for won in product((0, 1), repeat=10)]
    games = [won for won, wins in zip(product((0, 1), repeat=10), orders, strict=True) if wins == [0, 1, 2, 3, 4]]
    assert games == [(1,) * 10]  # the one with more wins has won each game
    assert all(sum(range(1, 2 * n, 2)) == n * n for n in range(1, 200))
    assert [n for n in range(1, 300) if not paid(n)] == [1, 2, 4, 7]
    print('ok')
