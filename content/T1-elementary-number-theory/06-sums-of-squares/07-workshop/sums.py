"""The numbers of the workshop of T1 6: handfuls of sugar, walks of windmills, the cart with the bent wheel, and the puzzles."""
from math import isqrt


def least(limit, k=2):
    """least[n] is the smallest number of positive k-th powers with the sum n."""
    out = [0] + [None] * limit
    powers = [a ** k for a in range(1, limit + 1) if a ** k <= limit]
    for n in range(1, limit + 1):
        out[n] = 1 + min(out[n - q] for q in powers if q <= n)
    return out


def largest_first(n):
    out = []
    while n:
        out.append(isqrt(n))
        n -= out[-1] ** 2
    return out


def primes_of(n):
    out, d = {}, 2
    while n > 1:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    return out


def three_questions(n):
    """The number of floors by the three questions of Figure 1."""
    if isqrt(n) ** 2 == n:
        return 1
    if all(e % 2 == 0 for q, e in primes_of(n).items() if q % 4 == 3):
        return 2
    while n % 4 == 0:
        n //= 4
    return 4 if n % 8 == 7 else 3


def mills(p):
    return [(x, y, q // y) for x in range(1, isqrt(p) + 1) if (p - x * x) % 4 == 0 for q in [(p - x * x) // 4] for y in range(1, q + 1) if q % y == 0]


def turn(m):
    x, y, z = m
    return x, z, y


def outline(m):
    x, y, z = m
    if x < y - z:
        return x + 2 * z, z, y - x - z
    return (2 * y - x, y, x - y + z) if x <= 2 * y else (x - 2 * y, x - y + z, y)


def crosses(p):
    return [m for m in mills(p) if m[0] == m[1]]


def walk(m):
    """From the cross m: turn, outline, turn, ... until a mill has no partner."""
    way, dance = [m], turn
    while dance(m) != m:
        m = dance(m)
        way.append(m)
        dance = outline if dance is turn else turn
    return way


LOADS = [13, 17, 29, 37, 41, 21, 33, 65]
HOUSES = {'bakery': (3, 4), 'school': (1, 3), 'mayor': (5, 0), 'goose': (3, 1)}


def reach(turns):
    """The crossings at which the cart can stand after exactly that many turns of the wheel, with quarter turns between them as you like."""
    now = {(0, 0)}
    for _ in range(turns):
        now = {(x + a, y + b) for x, y in now for a, b in ((2, 1), (-1, 2), (-2, -1), (1, -2))}
    return now


def pairs(n):
    return [(a, isqrt(n - a * a)) for a in range(isqrt(n), -1, -1) if 2 * a * a >= n and isqrt(n - a * a) ** 2 == n - a * a]


def plate(r):
    return sum(1 for x in range(-r, r + 1) for y in range(-r, r + 1) if x * x + y * y <= r * r)


if __name__ == '__main__':
    need = least(3000)
    assert all(need[n] == three_questions(n) for n in range(1, 3001))
    assert [need[n] for n in range(25, 33)] == [1, 2, 3, 4, 2, 3, 4, 2] and need[1:101].count(3) == 42
    assert largest_first(32) == [5, 2, 1, 1, 1] and sum(len(largest_first(n)) > need[n] for n in range(1, 101)) == 29
    for n, floors in {25: (5,), 26: (5, 1), 27: (5, 1, 1), 28: (5, 1, 1, 1), 29: (5, 2), 30: (5, 2, 1), 31: (5, 2, 1, 1), 32: (4, 4)}.items():
        assert sum(a * a for a in floors) == n and len(floors) == need[n]
    assert need[126] == 3 and need[125] == 2 and 126 == 11 ** 2 + 2 ** 2 + 1 and 125 == 11 ** 2 + 2 ** 2 == 10 ** 2 + 5 ** 2
    table = [(n, len(mills(n)), len(walk((1, 1, (n - 1) // 4))) - 1, walk((1, 1, (n - 1) // 4))[-1]) for n in LOADS]
    assert table == [(13, 3, 2, (3, 1, 1)), (17, 5, 4, (1, 2, 2)), (29, 5, 4, (5, 1, 1)), (37, 7, 6, (1, 3, 3)), (41, 11, 10, (5, 2, 2)),
                     (21, 4, 3, (3, 3, 1)), (33, 10, 9, (3, 3, 2)), (65, 16, 8, (1, 4, 4))]
    assert crosses(65) == [(1, 1, 16), (5, 5, 2)] and walk((5, 5, 2))[-1] == (7, 2, 2) and len(walk((5, 5, 2))) == 7
    assert walk((1, 1, 7)) == [(1, 1, 7), (1, 7, 1), (3, 1, 5), (3, 5, 1), (5, 1, 1)]
    prime = [p for p in range(5, 230, 4) if primes_of(p) == {p: 1}]
    assert [p for p in prime if len(walk((1, 1, (p - 1) // 4))) != len(mills(p))] == [229]
    assert len(mills(229)) == 29 and len(walk((1, 1, 57))) == 15 and walk((1, 1, 57))[-1] == (15, 1, 1)
    all_places = set().union(*(reach(k) for k in range(9)))
    assert all((x - 2 * y) % 5 == 0 for x, y in all_places)
    assert all(((x, y) in all_places) == ((x - 2 * y) % 5 == 0) for x in range(-6, 7) for y in range(-6, 7))
    first = {name: next((k for k in range(9) if at in reach(k)), None) for name, at in HOUSES.items()}
    assert first == {'bakery': 3, 'school': 2, 'mayor': 3, 'goose': None}
    # the puzzles
    assert [need[n] for n in (74, 75, 76)] == [2, 3, 3] and 75 == 49 + 25 + 1 and 76 == 36 + 36 + 4 and 74 == 49 + 25
    assert all(three_questions(n) <= 2 for n in (8, 9, 10, 16, 17, 18, 72, 73, 74))
    assert pairs(65) == [(8, 1), (7, 4)] and 16 ** 2 + 63 ** 2 == 65 ** 2 == 33 ** 2 + 56 ** 2
    assert pairs(1105) == [(33, 4), (32, 9), (31, 12), (24, 23)] and 5 * 13 * 17 == 1105
    assert (1 - 1j) * (2 + 1j) ** 2 == 7 + 1j and (2 - 1j) * (1 + 1j) == 3 + 1j and (7 - 2) % 5 == 0
    assert plate(5) == 81 and plate(20) == 1257 and [2 * isqrt(25 - x * x) + 1 for x in range(6)] == [11, 9, 9, 9, 7, 1]
    def full(n): return any(a * a + b * b + c * c + d * d == n for a in range(1, 12) for b in range(1, a + 1) for c in range(1, b + 1) for d in range(1, c + 1))
    assert not any(full(n) for n in (2, 8, 32, 128)) and full(4) and full(7)
    assert least(24, 3)[22:] == [8, 9, 3]
    assert 2 * 5 ** 2 == 7 ** 2 + 1 and 2 * 12 ** 2 == 17 ** 2 - 1 and not any(isqrt(2 * n * n) ** 2 == 2 * n * n for n in range(1, 5000))
    print('ok')
