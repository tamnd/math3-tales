"""The tables and numbers of tale 1.3. The pictures import them. Run: uv run tools/tales.py figs F1/01-03"""


def arrow(p, q):
    """The value of "if p then q"."""
    return not (p and not q)


ROWS = [(True, True), (True, False), (False, True), (False, False)]
TABLE = [(p, q, arrow(p, q), arrow(q, p), arrow(p, q) and arrow(q, p)) for p, q in ROWS]
TRY = {n: (n > 2, n * n > 4) for n in (3, 1, -3)}

if __name__ == "__main__":
    assert [r[2] for r in TABLE] == [True, False, True, True]
    assert [r[3] for r in TABLE] == [True, True, False, True]
    assert [r[4] for r in TABLE] == [p == q for p, q in ROWS]
    assert TRY == {3: (True, True), 1: (False, False), -3: (False, True)}
    assert all(arrow(n > 2, n * n > 4) for n in range(-1000, 1001))
    assert all(arrow(n % 4 == 0, n % 2 == 0) for n in range(1000))
    assert [n for n in range(20) if not arrow(n % 2 == 0, n % 4 == 0)] == [2, 6, 10, 14, 18]
    assert all((n % 10 == 0) == (str(n)[-1] == "0") for n in range(5000)) and 730 == 73 * 10
    assert [x for x in range(-9, 10) if (x * x == 1) != (x == 1)] == [-1]
    # question 2: divisible by 6, then divisible by 3
    assert all(arrow(n % 6 == 0, n % 3 == 0) for n in range(1000)) and not arrow(9 % 3 == 0, 9 % 6 == 0)
    # "p unless q" is "if not q, then p", and that is "p or q"
    assert all(arrow(not q, p) == (p or q) for p, q in ROWS)
