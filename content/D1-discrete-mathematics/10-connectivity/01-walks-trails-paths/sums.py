"""The numbers of D1 10.1: the walk of the cat, the cuts, and the pieces on the floor."""
BRIDGES = [('Boat', 'Net'), ('Net', 'Fish'), ('Fish', 'Salt'), ('Salt', 'Boat'), ('Fish', 'Bell'), ('Bell', 'Kite'), ('Kite', 'Fish'),
           ('Bell', 'Shell'), ('Kite', 'Moss'), ('Moss', 'Goat'), ('Goat', 'Mill'), ('Mill', 'Lamp'), ('Lamp', 'Moss')]
ISLANDS = ['Boat', 'Net', 'Fish', 'Salt', 'Bell', 'Shell', 'Kite', 'Moss', 'Goat', 'Mill', 'Lamp']
STRIP = ['Boat', 'Net', 'Fish', 'Bell', 'Shell', 'Bell', 'Kite', 'Fish', 'Salt', 'Fish', 'Kite', 'Moss', 'Goat', 'Mill', 'Lamp']
SUNDAY = ['Fish', 'Net', 'Fish', 'Bell', 'Kite', 'Fish', 'Salt', 'Fish']
EDGES = {frozenset(b) for b in BRIDGES}


def is_walk(w):
    return all(frozenset(p) in EDGES for p in zip(w, w[1:], strict=False))


def is_trail(w):
    steps = [frozenset(p) for p in zip(w, w[1:], strict=False)]
    return is_walk(w) and len(set(steps)) == len(steps)


def is_path(w):
    return is_walk(w) and len(set(w)) == len(w)


def is_cycle(w):
    return is_walk(w) and w[0] == w[-1] and len(w) >= 4 and is_path(w[:-1])


def cut(w, i, j):
    """Take out the part between two equal names: the strip that is left, and the round that falls on the floor."""
    assert w[i] == w[j] and i < j
    return w[:i] + w[j:], w[i:j + 1]


def all_results(w):
    """Every path that some order of cuts can give."""
    pairs = [(i, j) for i in range(len(w)) for j in range(i + 1, len(w)) if w[i] == w[j]]
    if not pairs:
        return {tuple(w)}
    return set().union(*(all_results(cut(w, i, j)[0]) for i, j in pairs))


ALICE, OFF = cut(STRIP, 2, 9)
FIRST, SECOND = OFF[:6], OFF[5:]
OLIVER1, LOOP1 = cut(STRIP, 6, 10)
OLIVER, LOOP2 = cut(OLIVER1, 3, 5)
SHORT = ['Boat', 'Net', 'Fish', 'Kite', 'Moss', 'Lamp']

if __name__ == '__main__':
    assert len(EDGES) == 13 and len(ISLANDS) == 11 and {x for b in BRIDGES for x in b} == set(ISLANDS)
    assert is_walk(STRIP) and len(STRIP) == 15 and STRIP.count('Fish') == 3 and not is_trail(STRIP)
    assert ALICE == ['Boat', 'Net', 'Fish', 'Kite', 'Moss', 'Goat', 'Mill', 'Lamp'] and is_path(ALICE) and len(ALICE) - 1 == 7
    assert OFF == ['Fish', 'Bell', 'Shell', 'Bell', 'Kite', 'Fish', 'Salt', 'Fish'] and len(OFF) - 1 == 7
    assert FIRST == ['Fish', 'Bell', 'Shell', 'Bell', 'Kite', 'Fish'] and SECOND == ['Fish', 'Salt', 'Fish']
    assert LOOP1 == ['Kite', 'Fish', 'Salt', 'Fish', 'Kite'] and len(OLIVER1) - 1 == 10 and LOOP2 == ['Bell', 'Shell', 'Bell']
    assert OLIVER == ['Boat', 'Net', 'Fish', 'Bell', 'Kite', 'Moss', 'Goat', 'Mill', 'Lamp'] and is_path(OLIVER) and len(OLIVER) - 1 == 8
    assert all_results(STRIP) == {tuple(ALICE), tuple(OLIVER)}, 'the scissors can find exactly these two paths'
    assert is_path(SHORT) and len(SHORT) - 1 == 5
    # the pieces on the floor: 14 = 7 + 3 + 2 + 2
    big, small = cut(FIRST, 1, 3)
    assert is_cycle(big) and len(big) - 1 == 3 and small == ['Bell', 'Shell', 'Bell'] and not is_cycle(small) and not is_cycle(SECOND)
    assert 7 + 3 + 2 + 2 == len(STRIP) - 1
    assert is_walk(SUNDAY) and len(SUNDAY) - 1 == 7 == 2 + 3 + 2 and is_cycle(SUNDAY[2:6])
    # the four words
    w = ['Boat', 'Net', 'Fish', 'Bell', 'Kite', 'Fish', 'Salt']
    assert is_trail(w) and not is_path(w) and len(w) - 1 == 6
    # question 1: five bridges, no trail, and each cut leaves one bridge
    q = ['Salt', 'Boat', 'Net', 'Fish', 'Salt', 'Boat']
    assert is_walk(q) and not is_trail(q) and all_results(q) == {('Salt', 'Boat')}
    # every path is a trail, and no path has more than 10 bridges
    adj = {u: [v for v in ISLANDS if frozenset((u, v)) in EDGES] for u in ISLANDS}

    def paths(w):
        yield w
        for v in adj[w[-1]]:
            if v not in w:
                yield from paths(w + [v])
    every = [p for u in ISLANDS for p in paths([u])]
    assert all(is_trail(p) for p in every) and max(len(p) - 1 for p in every) <= 10
