"""The sums of F1 5.4: the four evenings, the long rail, the seventh coat, the drawers and four versions of the square."""
from itertools import product

EVENINGS = (((1, 2, 4), 4), ((1, 2, 2, 3), 3), ((2, 3, 1), 3), ((1, 3, 3), 3))  # the hook of each coat, and how many hooks there are
GUESTS, HOOKS, TICKETS = 6, 7, 120


def shared(values):
    """True if two coats have the same hook."""
    return len(set(values)) < len(values)


def empty(values, hooks):
    """The hooks without a coat."""
    return [h for h in range(1, hooks + 1) if h not in values]


def coat_hook(n):
    return 2 * n - 1


def answer(h):
    """What hangs on hook h of the long rail when all tickets are out."""
    return ('coat', (h + 1) // 2) if h % 2 else ('umbrella', h // 2)


if __name__ == '__main__':
    assert [(shared(v), bool(empty(v, h))) for v, h in EVENINGS] == [(False, True), (True, False), (False, False), (True, True)]
    coats = [coat_hook(n) for n in range(1, TICKETS + 1)]
    assert not shared(coats) and empty(coats, 2 * TICKETS) == list(range(2, 241, 2))
    for h in range(1, 2 * TICKETS + 1):
        what, n = answer(h)
        assert 1 <= n <= TICKETS and h == (coat_hook(n) if what == 'coat' else 2 * n)
    # Counting, for all rules with up to four coats and four hooks.
    for a, b in product(range(5), range(1, 5)):
        rules = list(product(range(1, b + 1), repeat=a))
        assert any(not shared(r) for r in rules) == (a <= b)
        assert any(not empty(r, b) for r in rules) == (a >= b)
        assert all(shared(r) for r in rules) == (a > b)
        if a == b:
            assert all(shared(r) == bool(empty(r, b)) for r in rules)
    assert HOOKS - GUESTS == 1 and 13 > 12 and 367 > 366
    # Composites keep each of the two properties; three things, three things, three things.
    for f, g in product(product(range(1, 4), repeat=3), repeat=2):
        gf = [g[v - 1] for v in f]
        assert shared(f) or shared(g) or not shared(gf)
        assert empty(f, 3) or empty(g, 3) or not empty(gf, 3)
    assert (-1) ** 2 == 1 ** 2 and 3 * ((11 - 2) / 3) + 2 == 11
    half = [n // 2 for n in range(12)]
    assert half[:6] == [0, 0, 1, 1, 2, 2] and all(half[2 * m] == m for m in range(6))
    print('F1 5.4: the sums are right')
