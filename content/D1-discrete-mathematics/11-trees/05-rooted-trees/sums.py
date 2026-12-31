"""Every number of D1 11.5: the net seen from Fyr, plans of questions, twenty questions, three ropes and the count of plans."""
from functools import cache
from itertools import permutations
from math import comb, factorial, log2

ISLES = 'ABCDEFG'
NET = ['AB', 'BE', 'DE', 'EF', 'CF', 'FG']


def parents(net, root):
    """Who gives the light to whom, if the wheel stands on root."""
    up, todo = {root: None}, [root]
    while todo:
        v = todo.pop(0)
        for a, b in net:
            for x, y in ((a, b), (b, a)):
                if x == v and y not in up:
                    up[y] = v
                    todo.append(y)
    return up


def above(up, v):
    """The way from v up to the root, without v."""
    out = []
    while up[v]:
        v = up[v]
        out.append(v)
    return out


FROM_F, FROM_A = parents(NET, 'F'), parents(NET, 'A')
DEPTH = {v: len(above(FROM_F, v)) for v in ISLES}
DARK = [v for v in ISLES if v == 'E' or 'E' in above(FROM_F, v)]  # when the cable E-F fails

# A plan is an island name, or (question, plan after yes, plan after no). The question is "Does the name come before this letter?"
HALF = ('E', ('C', ('B', 'A', 'B'), ('D', 'C', 'D')), ('G', ('F', 'E', 'F'), 'G'))


def ends(plan, deep=0):
    """All ends of a plan, with the number of questions before each."""
    return {plan: deep} if isinstance(plan, str) else ends(plan[1], deep + 1) | ends(plan[2], deep + 1)


def boxes(plan):
    return 0 if isinstance(plan, str) else 1 + boxes(plan[1]) + boxes(plan[2])


def one_by_one(names):
    """Oliver: is it A? is it B? The last name needs no question."""
    return names[0] if len(names) == 1 else (names[0], names[0], one_by_one(names[1:]))


def halvings(n):
    """The largest heap that can remain after each question, if every question halves as well as it can."""
    out = [n]
    while n > 1:
        n = (n + 1) // 2
        out.append(n)
    return out


@cache
def least(n):
    """The smallest number of questions that is always enough for n things: tries all ways to split."""
    return 0 if n == 1 else 1 + min(max(least(k), least(n - k)) for k in range(1, n))


# Three ropes: compare P with Q, then a second pair, then the third if it is needed.
def rope_plan():
    """The comparison tree for the orders of P, Q, R, light to heavy."""
    orders = [''.join(p) for p in permutations('PQR')]

    def lighter(o, a, b):
        return o.index(a) < o.index(b)

    def go(left, asks):
        if len(left) == 1:
            return left[0]
        a, b = asks[0]
        yes, no = [o for o in left if lighter(o, a, b)], [o for o in left if not lighter(o, a, b)]
        return (a + b, go(yes, asks[1:]), go(no, asks[1:])) if yes and no else go(yes or no, asks[1:])
    return go(orders, ['PQ', 'QR', 'PR'])


ROPES = rope_plan()


@cache
def shapes(n):
    """All binary trees with n dots, as (left, right) or None."""
    return [None] if n == 0 else [(a, b) for k in range(n) for a in shapes(k) for b in shapes(n - 1 - k)]


COUNT = [len(shapes(n)) for n in range(7)]

if __name__ == '__main__':
    assert FROM_F == dict(F=None, E='F', C='F', G='F', B='E', D='E', A='B')
    assert DEPTH == dict(A=3, B=2, C=1, D=2, E=1, F=0, G=1)
    assert DARK == ['A', 'B', 'D', 'E']
    assert {frozenset((v, p)) for v, p in FROM_F.items() if p} == {frozenset(c) for c in NET}  # the list gives back the net
    assert FROM_A == dict(A=None, B='A', E='B', D='E', F='E', C='F', G='F')
    assert max(len(above(FROM_A, v)) for v in ISLES) == 4

    e, chain = ends(HALF), one_by_one(ISLES)
    assert sorted(e) == list(ISLES) and max(e.values()) == 3 and e['G'] == 2
    for v in ISLES:  # each question leads to the right end
        p, asked = HALF, 0
        while not isinstance(p, str):
            p, asked = p[1] if v < p[0] else p[2], asked + 1
        assert p == v and asked == e[v]
    assert max(ends(chain).values()) == 6 and boxes(HALF) == boxes(chain) == 6
    assert 2**3 == 8 and 2**10 == 1024 and 2**19 == 524288 and 2**20 == 1048576
    h = halvings(10**6)
    assert h[:5] == [10**6, 500000, 250000, 125000, 62500] and len(h) == 21 and h[-1] == 1 and h[10] == 977
    assert all(least(n) == next(d for d in range(12) if 2**d >= n) for n in range(1, 200))

    r = ends(ROPES)
    assert len(r) == factorial(3) == 6 and sorted(r.values()) == [2, 2, 3, 3, 3, 3] and boxes(ROPES) == 5
    assert factorial(4) == 24 and 2**4 == 16 and 2**5 == 32
    assert 21 < log2(factorial(12)) < 29

    assert COUNT == [1, 1, 2, 5, 14, 42, 132]
    assert all(COUNT[n] == sum(COUNT[k] * COUNT[n - 1 - k] for k in range(n)) == comb(2 * n, n) // (n + 1) for n in range(1, 7))
    assert 1 * 2 + 1 * 1 + 2 * 1 == 5 and 1 * 5 + 1 * 2 + 2 * 1 + 5 * 1 == 14
    print('ok')
