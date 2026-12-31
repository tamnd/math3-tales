"""The numbers of D1 12.5: three singers, three players, the questions in rounds, both stable plans, and the aunts with their cousin."""
from itertools import permutations, product

SINGERS = {'rosa': ['harp', 'flute', 'drum'], 'clara': ['harp', 'flute', 'drum'], 'bruno': ['flute', 'drum', 'harp']}
PLAYERS = {'harp': ['bruno', 'clara', 'rosa'], 'flute': ['clara', 'rosa', 'bruno'], 'drum': ['clara', 'rosa', 'bruno']}
CLERK = {'rosa': 'harp', 'clara': 'flute', 'bruno': 'drum'}
AUNTS = {'eldest': ['second', 'youngest', 'cousin'], 'second': ['youngest', 'eldest', 'cousin'], 'youngest': ['eldest', 'second', 'cousin']}


def ask(a, b):
    """Everybody in a who has no partner asks the best one who has not said no yet. It gives the plan and the rounds: questions, who holds whom, noes."""
    at, holds, free, rounds = dict.fromkeys(a, 0), {}, list(a), []
    while free:
        asks = [(p, a[p][at[p]]) for p in free]
        for p in free:
            at[p] += 1
        free = []
        for p, q in asks:
            old = holds.get(q)
            if old is None or b[q].index(p) < b[q].index(old):
                holds[q] = p
                if old is not None:
                    free.append(old)
            else:
                free.append(p)
        rounds.append((asks, dict(holds), list(free)))
    return {p: q for q, p in holds.items()}, rounds


def blocks(a, b, plan):
    """All pairs that like each other better than their partners in the plan."""
    back = {q: p for p, q in plan.items()}
    return [(p, q) for p in a for q in a[p] if a[p].index(q) < a[p].index(plan[p]) and b[q].index(p) < b[q].index(back[q])]


def plans(a, b):
    return [dict(zip(a, c, strict=True)) for c in permutations(b)]


FIRST, ROUNDS = ask(SINGERS, PLAYERS)
SECOND = {p: q for q, p in ask(PLAYERS, SINGERS)[0].items()}

if __name__ == '__main__':
    assert blocks(SINGERS, PLAYERS, CLERK) == [('clara', 'harp')]
    assert FIRST == {'rosa': 'flute', 'clara': 'harp', 'bruno': 'drum'} and SECOND == {'rosa': 'drum', 'clara': 'flute', 'bruno': 'harp'}
    assert [len(r[0]) for r in ROUNDS] == [3, 1, 1] and [r[2] for r in ROUNDS] == [['rosa'], ['bruno'], []]
    assert sum(len(r[0]) for r in ask(PLAYERS, SINGERS)[1]) == 4
    assert [p for p in plans(SINGERS, PLAYERS) if not blocks(SINGERS, PLAYERS, p)] == [FIRST, SECOND]
    assert {s: SINGERS[s].index(FIRST[s]) + 1 for s in SINGERS} == {'rosa': 2, 'clara': 1, 'bruno': 2}
    assert {s: SINGERS[s].index(SECOND[s]) + 1 for s in SINGERS} == {'rosa': 3, 'clara': 2, 'bruno': 3}
    assert {q: PLAYERS[q].index(p) + 1 for p, q in FIRST.items()} == {'flute': 2, 'harp': 2, 'drum': 3}
    assert {q: PLAYERS[q].index(p) + 1 for p, q in SECOND.items()} == {'drum': 2, 'flute': 1, 'harp': 1}
    # for all lists of three and three: at most 9 questions, a stable plan, and the best stable partner for each who asks
    orders = list(permutations(range(3)))
    most = 0
    for a in product(orders, repeat=3):
        for b in product(orders, repeat=3):
            x, y = dict(enumerate(a)), dict(enumerate(b))
            plan, rounds = ask(x, y)
            stable = [p for p in plans(x, y) if not blocks(x, y, p)]
            most = max(most, sum(len(r[0]) for r in rounds))
            assert plan in stable and all(x[p].index(plan[p]) == min(x[p].index(s[p]) for s in stable) for p in x)
            assert all(y[plan[p]].index(p) == max(y[q].index({v: k for k, v in s.items()}[q]) for s in stable for q in [plan[p]]) for p in x)
    assert most == 7 <= 9
    # the aunts: whoever shares a room with the cousin runs away
    for alone in AUNTS:
        others = [x for x in AUNTS if x != alone]
        partner = {others[0]: others[1], others[1]: others[0], alone: 'cousin'}
        assert any(AUNTS[x].index(alone) < AUNTS[x].index(partner[x]) and AUNTS[alone].index(x) < AUNTS[alone].index('cousin') for x in others)
    # the questions
    one = {'A': ['x', 'y'], 'B': ['x', 'y']}, {'x': ['B', 'A'], 'y': ['A', 'B']}
    assert ask(*one)[0] == {'A': 'y', 'B': 'x'} and len([p for p in plans(*one) if not blocks(*one, p)]) == 1
    print('ok')
