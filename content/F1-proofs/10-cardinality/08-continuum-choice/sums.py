"""The small rule game of F1 10.8: guests who greet each other. A world is a set of guests and a set of greetings (a, b)."""
from itertools import product

WORLDS = {'A': (1, {(0, 0)}), 'B': (2, {(0, 1), (1, 0)})}


def rules(n, greets):
    """At least one guest. Each guest greets somebody. Whoever is greeted greets back."""
    return n >= 1 and all(any((a, b) in greets for b in range(n)) for a in range(n)) and all((b, a) in greets for a, b in greets)


def somebody_greeted(n, greets):
    return bool(greets)


def greets_himself(n, greets):
    return any((a, a) in greets for a in range(n))


def worlds(n):
    """All worlds with n guests."""
    pairs = list(product(range(n), repeat=2))
    for bits in product((0, 1), repeat=len(pairs)):
        yield n, {p for p, b in zip(pairs, bits, strict=True) if b}


if __name__ == '__main__':
    assert all(rules(*w) for w in WORLDS.values())
    assert [greets_himself(*WORLDS[k]) for k in 'AB'] == [True, False]
    for n in range(4):
        for w in worlds(n):
            if rules(*w):
                assert somebody_greeted(*w)
    # exercise 1: in a world with one guest, the guest must greet himself
    assert [w for w in worlds(1) if rules(*w)] == [(1, {(0, 0)})]
    # exercise 2: rules 1 and 3 alone allow a world in which nobody greets
    assert 1 >= 1 and all((b, a) in set() for a, b in set()) and not somebody_greeted(1, set())
    # three guests without anybody who greets himself, with all rules
    assert any(rules(*w) and not greets_himself(*w) for w in worlds(3))
    print('ok')
