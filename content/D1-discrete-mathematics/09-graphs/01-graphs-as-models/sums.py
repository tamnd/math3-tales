"""The numbers of D1 9.1: seven bridges, their ends, all walks that use no bridge twice, and the lines of butane."""
BRIDGES = [('M', 'U'), ('M', 'U'), ('M', 'L'), ('M', 'L'), ('M', 'G'), ('G', 'U'), ('G', 'L')]      # bridge 1 to bridge 7
PARTS = 'MGUL'
FRIENDS = [('Ann', 'Ben'), ('Ann', 'Cem'), ('Ben', 'Cem'), ('Cem', 'Dot')]
EXAMS = [(1, 2), (2, 3), (3, 4), (1, 4), (2, 4)]                                                       # two exams that some pupil takes both
CARBON = [('C1', 'C2'), ('C2', 'C3'), ('C3', 'C4')]
HYDROGEN = {'C1': 3, 'C2': 2, 'C3': 2, 'C4': 3}


def degree(edges, v):
    return sum((a == v) + (b == v) for a, b in edges)


def walks(edges, start):
    """All walks from a dot that use no line twice and cannot go on, as (dots, lines)."""
    found, stack = [], [((start,), ())]
    while stack:
        dots, used = stack.pop()
        more = [(e, b if a == dots[-1] else a) for e, (a, b) in enumerate(edges) if e not in used and dots[-1] in (a, b)]
        if not more:
            found.append((dots, used))
        stack += [((*dots, to), (*used, e)) for e, to in more]
    return found


DEGREES = {v: degree(BRIDGES, v) for v in PARTS}
ALL = [w for v in PARTS for w in walks(BRIDGES, v)]
OLIVER = ('U', 'M', 'U', 'G', 'M', 'L', 'M')                                                          # his best walk, and the bridge that is left
OLIVER_BY = (1, 2, 6, 5, 3, 4)

if __name__ == '__main__':
    assert DEGREES == {'M': 5, 'G': 3, 'U': 3, 'L': 3} and sum(DEGREES.values()) == 14 == 2 * len(BRIDGES)
    assert max(len(used) for _, used in ALL) == 6                                                      # nobody walks over all seven
    assert len(ALL) == 372                                                                             # walks that stop only when no fresh bridge is left
    dots, used = OLIVER, tuple(b - 1 for b in OLIVER_BY)
    assert (dots, used) in ALL and set(range(7)) - set(used) == {6}
    # with an eighth line between the banks two dots stay odd; the walk itself belongs to Chapter 10
    assert sum(degree([*BRIDGES, ('U', 'L')], v) % 2 for v in PARTS) == 2
    # a walk that uses each line once leaves at most two odd dots: all walks on the map, read as graphs of their own
    for ds, us in ALL:
        own = [BRIDGES[e] for e in us]
        odd = {v for v in PARTS if degree(own, v) % 2}
        assert odd == (set() if ds[0] == ds[-1] else {ds[0], ds[-1]})
    # butane, C4H10
    lines = CARBON + [(c, f'{c}h{k}') for c, n in HYDROGEN.items() for k in range(n)]
    atoms = {a for e in lines for a in e}
    assert len(atoms) == 14 and len(lines) == 13 and sum(HYDROGEN.values()) == 10
    assert all(degree(lines, a) == (1 if 'h' in a else 4) for a in atoms)
    print('ok')
