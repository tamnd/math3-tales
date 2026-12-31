"""The arguments of tale 1.5, tested on all rows. The pictures import them. Run: uv run tools/tales.py figs F1/01-05"""
from itertools import product

NAMES = ("t", "p", "q")


def arrow(p, q):
    """The value of "if p then q"."""
    return not (p and not q)


def rows(n):
    return list(product((True, False), repeat=n))


def bad(premises, end, n):
    """The rows in which all premises are true and the end is false. No such row: the argument is valid."""
    return [r for r in rows(n) if all(f(*r) for f in premises) and not end(*r)]


# the third chain: t = the train leaves from platform 2, p = the points are stuck, q = the lamp burns
CHAIN = (lambda t, p, q: t or p, lambda t, p, q: arrow(p, q), lambda t, p, q: not q)
LEFT = [r for r in rows(3) if all(f(*r) for f in CHAIN)]
# the first chain: a = the train leaves from platform 1, s = smoke
SMOKE = [(a, s, arrow(a, s) and s) for a, s in rows(2)]


if __name__ == "__main__":
    assert all(p or not p for p, in rows(1)) and not any(p and not p for p, in rows(1))
    assert LEFT == [(True, False, False)] and not bad(CHAIN, lambda t, p, q: t, 3)
    assert [r[:2] for r in SMOKE if r[2]] == [(True, True), (False, True)]
    sign = arrow
    assert not bad((sign, lambda p, q: p), lambda p, q: q, 2)
    assert not bad((sign, lambda p, q: not q), lambda p, q: not p, 2)
    assert bad((sign, lambda p, q: q), lambda p, q: p, 2) == [(False, True)]
    assert bad((sign, lambda p, q: not p), lambda p, q: not q, 2) == [(False, True)]
    assert not bad((lambda p, q, r: arrow(p, q), lambda p, q, r: arrow(q, r)), lambda p, q, r: arrow(p, r), 3)
    # valid means: "all premises, then the end" is a tautology
    assert all(arrow(all(f(*r) for f in CHAIN), r[0]) for r in rows(3))
    # the number 4: even, and not divisible by 6
    assert 4 % 2 == 0 and 4 % 6 and all(arrow(n % 6 == 0, n % 2 == 0) for n in range(1000))
    # 7 and 49: a valid argument with a false end
    assert 7 % 2 and 49 % 2 and 7 * 7 == 49
    # questions
    assert all(arrow(p, q) or arrow(q, p) for p, q in rows(2))
    assert not bad((lambda p, q: p or q, lambda p, q: not p), lambda p, q: q, 2)
    assert bad((lambda p, q: p or q, lambda p, q: p), lambda p, q: not q, 2) == [(True, True)]
    # the report of 1.4: not both in order, and the lamp is in order. So the bell is broken
    assert not bad((lambda a, b: not (a and b), lambda a, b: a), lambda a, b: not b, 2)
    print("all sums are right")
