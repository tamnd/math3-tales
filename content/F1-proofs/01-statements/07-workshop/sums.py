"""The tables and puzzles of the workshop of F1 Chapter 1, by all cases. Run: uv run tools/tales.py figs F1/01-07"""
from itertools import combinations, product


def arrow(p, q):
    """The value of "if p then q"."""
    return not (p and not q)


# the four tickets: a day is (rain, flood), and one of the two is hidden
TICKETS = {"rain": [(True, True), (True, False)],
           "sun": [(False, True), (False, False)],
           "flooded": [(True, True), (False, True)],
           "dry": [(True, False), (False, False)]}
MUST = [name for name, days in TICKETS.items() if not all(arrow(*d) for d in days)]

# the folded paper: how many fields each sign crosses out
ROWS = list(product((True, False), repeat=3))
SIGNS = (lambda t, p, q: t or p, lambda t, p, q: arrow(p, q), lambda t, p, q: not q)


def crossed():
    left, steps = ROWS, []
    for sign in SIGNS:
        stay = [r for r in left if sign(*r)]
        steps.append((len(left) - len(stay), len(stay)))
        left = stay
    return steps, left


def ways(front, back):
    """The values (front, back) that agree with what the two sides say."""
    return [(f, b) for f, b in product((True, False), repeat=2) if f == front(f, b) and b == back(f, b)]


def built(n=2):
    """All columns for two letters that "not" and "and" can build."""
    rows = list(product((True, False), repeat=n))
    have = {tuple(r[i] for r in rows) for i in range(n)}
    while True:
        more = have | {tuple(not v for v in a) for a in have} | {tuple(x and y for x, y in zip(a, b, strict=True)) for a in have for b in have}
        if more == have:
            return have
        have = more


if __name__ == "__main__":
    assert MUST == ["rain", "dry"]
    # no choice without these two is enough
    assert [set(c) >= set(MUST) for n in (1, 2) for c in combinations(TICKETS, n)].count(True) == 1
    assert crossed() == ([(2, 6), (2, 4), (3, 1)], [(True, False, False)])
    assert [2**n for n in (1, 2, 3)] == [2, 4, 8]
    assert ways(lambda f, b: b, lambda f, b: f) == [(True, True), (False, False)]
    assert ways(lambda f, b: not b, lambda f, b: not f) == [(True, False), (False, True)]
    assert ways(lambda f, b: b, lambda f, b: not f) == []
    assert ways(lambda f, b: True, lambda f, b: f) == [(True, True)]
    # puzzles
    assert 2**10 == 1024 and 7 * 13 == 91 and 12 % 3 == 0 and 12 % 5
    two = list(product((True, False), repeat=2))
    late = [arrow(p, q) for p, q in two]
    assert [arrow(q, p) for p, q in two] != late and [arrow(not q, not p) for p, q in two] == late == [q or not p for p, q in two]
    assert all(arrow(arrow(p, q) and not q, not p) for p, q in two) and not all(arrow(arrow(p, q) and not p, not q) for p, q in two)
    assert not all(arrow((p or q) and p, not q) for p, q in two)
    # knights (true) say what is true. "At least one of us two is a knave"
    assert [(a, b) for a, b in two if a == (not a or not b)] == [(True, False)]
    # "If I am a knight, the key lies under the mat"
    assert [(a, k) for a, k in two if a == arrow(a, k)] == [(True, True)]
    assert all(arrow(p, arrow(q, r)) == arrow(p and q, r) for p, q, r in ROWS)
    assert not all(arrow(arrow(p, q), r) == arrow(p and q, r) for p, q, r in ROWS) and arrow(arrow(False, False), False) != arrow(False, False)
    assert len(built()) == 16 == 2**4
    print("all sums are right")
