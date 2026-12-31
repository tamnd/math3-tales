"""The sums of the workshop of F1 Chapter 5: coats on hooks, beans in two orders, two dice, and the puzzles."""
from fractions import Fraction
from itertools import product
from math import factorial


def faults(way, hooks):
    """(is a hook shared, is a hook empty) for a list that gives the hook of each coat."""
    return len(set(way)) < len(way), len(set(way)) < hooks


def census(coats, hooks):
    """All ways, then: no fault, a shared hook only, an empty hook only, both."""
    ways = [faults(w, hooks) for w in product(range(hooks), repeat=coats)]
    return (len(ways), *(ways.count(k) for k in ((False, False), (True, False), (False, True), (True, True))))


def later(n):
    """Double, then add three."""
    return 2 * n + 3


def sooner(n):
    """Add three, then double."""
    return 2 * (n + 3)


THROWS = [(r, b) for r in range(1, 7) for b in range(1, 7)]
SIZES = [sum(r + b == s for r, b in THROWS) for s in range(2, 13)]

if __name__ == '__main__':
    assert census(3, 3) == (27, 6, 0, 0, 21) and census(3, 4) == (64, 0, 0, 24, 40)
    assert census(4, 3) == (81, 0, 36, 0, 45) and census(4, 4) == (256, 24, 0, 0, 232)
    for n in range(1, 6):
        assert census(n, n)[2] == census(n, n)[3] == 0 and census(n, n)[1] == factorial(n)
    # beans
    assert (later(4), sooner(4)) == (11, 14) and all(sooner(n) - later(n) == 3 for n in range(200))
    assert [later(n) for n in (0, 1, 4, 10)] == [3, 5, 11, 23] and [sooner(n) for n in (0, 1, 4, 10)] == [6, 8, 14, 26]
    assert (17 - 3) // 2 == 7 and later(7) == 17 and 8 not in {later(n) for n in range(100)}
    # dice
    assert SIZES == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1] and sum(SIZES) == 36 and len(SIZES) == 11
    red, blue = {t for t in THROWS if t[0] == 1}, {t for t in THROWS if t[1] == 1}
    assert {sum(t) for t in red} == {sum(t) for t in blue} == set(range(2, 8)) and {sum(t) for t in red & blue} == {2}
    # puzzles
    hook = dict(A=2, B=4, C=2, D=1, E=4)
    assert {hook[c] for c in 'AC'} == {2} and {c for c in hook if hook[c] in (1, 4)} == {'B', 'D', 'E'} and 3 not in hook.values()
    f, g = (lambda x: x * x + 1), (lambda x: 3 * x - 2)
    assert g(f(2)) == 13 and f(g(2)) == 17 and all(g(f(x)) == 3 * x * x + 1 and f(g(x)) == 9 * x * x - 12 * x + 5 for x in range(-20, 20))
    assert census(3, 2) == (8, 0, 6, 0, 2) and census(4, 4)[1] == 24

    def m(x):
        return Fraction(x + 1) / (x - 1)
    assert all(m(m(Fraction(x, 3))) == Fraction(x, 3) and m(Fraction(x, 3)) != 1 for x in range(-30, 30) if x != 3) and m(3) == 2
    # g after f without a shared value: then f shares none. All functions from 2 to 3 to 3 things.
    seen = False
    for p in product(range(3), repeat=2):
        for q in product(range(3), repeat=3):
            if not faults([q[i] for i in p], 3)[0]:
                assert not faults(p, 3)[0]
                seen |= faults(q, 3)[0]
    assert seen
    # the image of "and" is right for all sets exactly when no value is shared
    for p in product(range(3), repeat=3):
        sets = [{i for i in range(3) if k >> i & 1} for k in range(8)]
        same = all({p[i] for i in s & t} == {p[i] for i in s} & {p[i] for i in t} for s in sets for t in sets)
        assert same == (not faults(p, 3)[0])
    print('F1 5.8: the sums are right')
