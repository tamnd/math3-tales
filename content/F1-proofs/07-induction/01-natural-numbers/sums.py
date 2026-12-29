"""Every number and every claim of F1 7.1 that a reader can check."""


def burns(lit, reach=1, broken=(), last=11):
    """The lamps from 0 to last that burn: some get a match, and each one that burns lights the one that its hand reaches."""
    on = set(lit)
    for n in range(last+1):
        if n in on and n not in broken: on.add(n+reach)
    return sorted(k for k in on if k <= last)


assert len(range(40)) == 40 and burns([0], last=39) == list(range(40))             # forty lamps burn, from 0 to 39
assert burns([0], broken=[63], last=500) == list(range(64)) and len(range(64)) == 64  # the light stops at the landing
assert burns([]) == []                                                                # the supper
assert all(n not in set(burns([])) or n+1 in set(burns([])) for n in range(12))     # and yet each promise is kept
# the secret: layers and folds
assert [2**n for n in range(5)] == [1, 2, 4, 8, 16] and all(2**n >= n+1 for n in range(2000))
assert all(2*(n+1) == (n+2)+n >= n+2 for n in range(2000))
# puzzles
assert burns([0], 2) == [0, 2, 4, 6, 8, 10] and burns([0, 1], 2) == list(range(12))
assert all(burns([k], 2) != list(range(12)) for k in range(12))
assert not any(n == n+1 for n in range(100))
assert [n for n in range(200) if 2**n > 2*n] == [0, *range(3, 200)] and [(2**n, 2*n) for n in range(4)] == [(1, 0), (2, 2), (4, 4), (8, 6)]
assert all((2*n+2*n >= 2*n+2) == (n >= 1) for n in range(100))
# the play
assert burns([0]) == list(range(12)) and burns([0], broken=[6]) == list(range(7)) and burns([4]) == list(range(4, 12))
# the card
assert 1838 < 1887 < 1905
