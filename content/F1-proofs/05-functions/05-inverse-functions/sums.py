"""The sums of F1 5.5: from the hook back to the ticket, hats on shelves, repairs from one side, the square and its root."""
from itertools import product
from math import sqrt

TICKETS = 120
SHELF = {'top hat': 'black', 'round hat': 'black', 'flat hat': 'black', 'cap': 'brown', 'soft hat': 'grey'}
SHELVES = ('black', 'brown', 'grey', 'white')


def hook(n):
    return 2 * n - 1


def ticket(h):
    """Add one first, then halve."""
    return (h + 1) / 2


def wrong(h):
    """Halve first, then add one."""
    return h / 2 + 1


def ways(a, b):
    """All rules from a things to b things, as tuples."""
    return list(product(range(b), repeat=a))


if __name__ == '__main__':
    odd = range(1, 2 * TICKETS, 2)
    assert all(ticket(hook(n)) == n for n in range(1, TICKETS + 1)) and all(hook(ticket(h)) == h for h in odd)
    assert [ticket(h) for h in (5, 37, 239)] == [3, 19, 120] and [wrong(h) for h in (5, 37, 239)] == [3.5, 19.5, 120.5]
    assert sum(s == 'black' for s in SHELF.values()) == 3 and [s for s in SHELVES if s not in SHELF.values()] == ['white']
    # A way back for both round trips exists exactly when no hook is shared and none is empty, and there is one at most.
    for a, b in product(range(1, 4), repeat=2):
        for f in ways(a, b):
            left = [g for g in ways(b, a) if all(g[f[x]] == x for x in range(a))]
            right = [g for g in ways(b, a) if all(f[g[y]] == y for y in range(b))]
            both = [g for g in left if g in right]
            injective, surjective = len(set(f)) == a, len(set(f)) == b
            assert (bool(left), bool(right), len(both)) == (injective, surjective, int(injective and surjective))
    assert sqrt((-3) ** 2) == 3 and 1.5 ** 2 == 2.25
    assert (68 - 32) / 1.8 == 20 and 20 * 1.8 + 32 == 68
    assert all(5 - 2 * ((5 - b) / 2) == b for b in range(9)) and 64 - 3 == 61
    print('F1 5.5: the sums are right')
