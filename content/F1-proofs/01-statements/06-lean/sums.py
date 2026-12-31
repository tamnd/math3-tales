"""The rows behind tale 1.6. Lean checked the code pieces in the handbook. Here the same claims are tested on all rows.
Run: uv run tools/tales.py figs F1/01-06"""
from itertools import product


def arrow(p, q):
    """The value of "if p then q"."""
    return not (p and not q)


TWO = list(product((True, False), repeat=2))


if __name__ == "__main__":
    assert 2 + 2 == 4 and 2 + 2 != 5
    # swap_parts: from "p and q" follows "q and p"
    assert all(arrow(p and q, q and p) for p, q in TWO)
    # mt_example: from "if p then q" and "not q" follows "not p"
    assert all(arrow(arrow(p, q) and not q, not p) for p, q in TWO)
    # the second step at the gate: from "t or p" and "not p" follows t
    assert all(arrow((t or p) and not p, t) for t, p in TWO)
    # not_or and the excluded middle
    assert all((not (p or q)) == (not p and not q) for p, q in TWO) and all(p or not p for p in (True, False))
    # a "not" is an "if" with an end that is never true
    assert all((not p) == arrow(p, False) for p in (True, False))
    # questions
    assert all(arrow(p and q, p) for p, q in TWO) and 3 + 4 == 7 and 3 + 4 != 8 and not all(arrow(p or q, p) for p, q in TWO)
    print("all sums are right")
