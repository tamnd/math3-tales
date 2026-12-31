"""The tables of tale 1.2, by all cases. The pictures import them. Run: uv run tools/tales.py figs F1/01-02"""
from itertools import product

ROWS = [(True, False), (False, True), (True, True), (False, False)]  # Alice, the professor, Oliver, the cat
AND = [p and q for p, q in ROWS]
OR = [p or q for p, q in ROWS]
CUPS = [(True, True), (True, False), (False, True), (False, False)]  # milk, lemon
READINGS = {"not both": [not (m and z) for m, z in CUPS], "not milk": [(not m) and z for m, z in CUPS], "neither": [(not m) and (not z) for m, z in CUPS]}


def rows(n):
    return list(product((True, False), repeat=n))


if __name__ == "__main__":
    assert AND == [False, False, True, False] and OR == [True, True, True, False]
    assert sorted(ROWS) == sorted(rows(2)) == sorted(CUPS)
    assert [len(rows(n)) for n in (1, 2, 3, 10)] == [2, 4, 8, 1024]
    one = [(p or q) and not (p and q) for p, q in CUPS]
    assert one == [False, True, True, False] and one == [p != q for p, q in CUPS]
    assert READINGS == {"not both": [False, True, True, True], "not milk": [False, False, True, False], "neither": [False, False, False, True]}
    assert 6 % 2 == 0 and 6 % 3 == 0 and 6 % 4 != 0
    # "not greater" is "less or equal", and "not positive" is "negative or zero"
    assert all((not a > b) == (a < b or a == b) for a in range(-20, 21) for b in range(-20, 21))
    assert not 5 > 5 and not 5 < 5
    # question 1: p is "6 is even", q is "6 is divisible by 4"
    p, q = True, False
    assert [p and q, p or q, not q, not (p and q), (not p) and (not q)] == [False, True, True, True, False]
