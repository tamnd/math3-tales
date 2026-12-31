"""The numbers of F1 6.6: badges, the divisors of 12, their Hasse diagrams, and the lines over the bridge."""
from itertools import permutations

KEY, LAMP, BROOM = 'KLB'
BADGES = {0: '', 2: 'K', 5: 'L', 7: 'B', 6: 'KL', 10: 'KB', 4: 'LB', 12: 'KLB'}
DIVISORS = [1, 2, 3, 4, 6, 12]


def before(x, y):
    """The person x may walk before y: y wears each badge of x."""
    return set(BADGES[x]) <= set(BADGES[y])


def divides(a, b):
    return b % a == 0


def pairs(things, rule):
    return [(a, b) for a in things for b in things if rule(a, b)]


def covers(things, rule):
    """The pairs that a Hasse diagram draws: b comes after a, and nothing is between them."""
    return [(a, b) for a, b in pairs(things, rule) if a != b and not any(rule(a, c) and rule(c, b) for c in things if c not in (a, b))]


def is_order(things, rule):
    r = set(pairs(things, rule))
    return (all((a, a) in r for a in things) and all(a == b for a, b in r if (b, a) in r)
            and all((a, d) in r for a, b in r for c, d in r if b == c))


def ways(lines, a, b):
    return 1 if a == b else sum(ways(lines, d, b) for c, d in lines if c == a)


def lines_of(things, rule):
    return [p for p in permutations(things) if not any(rule(p[j], p[i]) for i in range(len(p)) for j in range(i + 1, len(p)))]


if __name__ == '__main__':
    people = list(BADGES)
    assert is_order(people, before) and is_order(DIVISORS, divides)
    every, drawn = pairs(people, before), covers(people, before)
    proper = [p for p in every if p[0] != p[1]]
    assert (len(every), len(proper), len(drawn), len(proper) - len(drawn)) == (27, 19, 12, 7)
    print('people', len(every), 'pairs,', len(drawn), 'lines, left out', [p for p in proper if p not in drawn])
    assert ways(drawn, 0, 12) == 6
    assert [x for x in people if all(before(x, y) for y in people)] == [0]
    assert not before(2, 5) and not before(5, 2) and not before(7, 6) and not before(6, 7)
    good = lines_of(people, before)
    assert len(good) == 48 and all(p[0] == 0 and p[-1] == 12 for p in good)
    assert (0, 7, 2, 10, 5, 4, 6, 12) in good and sum(p[1:4] == (2, 5, 7) for p in good) == 6
    print('lines over the bridge', len(good))
    BADGES[8] = 'L'
    assert before(5, 8) and before(8, 5) and not is_order([*people, 8], before)
    assert covers(DIVISORS, divides) == [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)]
    assert len(pairs(DIVISORS, divides)) == 18
    print('divisors of 12:', len(lines_of(DIVISORS, divides)), 'lines,', len(pairs(DIVISORS, divides)), 'pairs')
    d18 = [1, 2, 3, 6, 9, 18]
    print('divisors of 18:', covers(d18, divides), len(lines_of(d18, divides)))
    near = [(a, b) for a in range(6) for b in range(6) if a == b or a < b - 1]
    assert (0, 2) in near and (0, 1) not in near and is_order(range(6), lambda a, b: a == b or a < b - 1)
    print('ok')
