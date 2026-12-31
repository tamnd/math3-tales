"""The tables of tale 1.4, by all cases. The pictures import them. Run: uv run tools/tales.py figs F1/01-04"""
from itertools import product


def arrow(p, q):
    """The value of "if p then q"."""
    return not (p and not q)


ROWS = [(True, True), (True, False), (False, True), (False, False)]
SIGN = [arrow(p, q) for p, q in ROWS]
TURNED = [arrow(q, p) for p, q in ROWS]
NOTS = [arrow(not p, not q) for p, q in ROWS]
BOTH = [arrow(not q, not p) for p, q in ROWS]


def same(f, g, n):
    """Do two formulas with n letters agree in each row?"""
    return all(f(*r) == g(*r) for r in product((True, False), repeat=n))


if __name__ == "__main__":
    assert SIGN == [True, False, True, True] == BOTH
    assert TURNED == [True, True, False, True] == NOTS
    assert [i for i in range(4) if SIGN[i] != TURNED[i]] == [1, 2]
    assert same(arrow, lambda p, q: not p or q, 2)
    assert same(lambda p, q: not arrow(p, q), lambda p, q: p and not q, 2)
    # the opposite of an "if" is not the "if" with a turned end: with p false both are true
    assert arrow(False, True) and arrow(False, False)
    assert same(lambda a, b: not (a and b), lambda a, b: not a or not b, 2)
    assert same(lambda a, b: not (a or b), lambda a, b: not a and not b, 2)
    assert not same(lambda a, b: not (a and b), lambda a, b: not a and not b, 2)
    assert same(lambda p, q, r: p and (q or r), lambda p, q, r: (p and q) or (p and r), 3)
    assert same(lambda p, q, r: p or (q and r), lambda p, q, r: (p or q) and (p or r), 3)
    assert same(lambda p: not (not p), lambda p: p, 1) and same(lambda p: p or p, lambda p: p, 1)
    assert 2 * (3 + 4) == 2 * 3 + 2 * 4 == 14 and 2 + 3 * 4 == 14 and (2 + 3) * (2 + 4) == 30
    assert all((not (n % 2 == 0 and n > 10)) == (n % 2 == 1 or n <= 10) for n in range(100))
    # question 2: ends in 5, then divisible by 5
    assert all(arrow(n % 10 == 5, n % 5 == 0) for n in range(1000)) and not arrow(10 % 5 == 0, 10 % 10 == 5)
    assert same(lambda p, q: not (p or not q), lambda p, q: not p and q, 2)
