"""Every number and every claim of F1 7.3 that a reader can check."""
from functools import cache
from itertools import combinations


def ways(n, a=4, b=5): return [(x, (n-a*x)//b) for x in range(n//a+1) if (n-a*x) % b == 0]


def lit(start, last, reach=4):
    """The doors up to last that get a letter, if some doors have one and each letter goes on reach doors further."""
    on = set(start)
    for n in range(1, last+1):
        if n in on: on.add(n+reach)
    return sorted(n for n in on if n <= last)


@cache
def breaks(w, h):
    """The possible numbers of breaks for a bar of w by h squares."""
    if w*h == 1: return {0}
    parts = [((k, h), (w-k, h)) for k in range(1, w)]+[((w, k), (w, h-k)) for k in range(1, h)]
    return {1+p+q for a, b in parts for p in breaks(*a) for q in breaks(*b)}


if __name__ == '__main__':
    assert [n for n in range(1, 500) if not ways(n)] == [1, 2, 3, 6, 7, 11]                  # the doors that one has to shout to
    assert [n for n in range(1, 12) if ways(n)] == [4, 5, 8, 9, 10]
    assert [ways(n) for n in (12, 13, 14, 15, 16)] == [[(3, 0)], [(2, 1)], [(1, 2)], [(0, 3)], [(4, 0)]]
    assert (8, 9, 10) == (4+4, 4+5, 5+5) and 11-4 == 7 and 11-5 == 6
    # the evening of Oliver: every fourth door
    assert lit([12], 27) == [12, 16, 20, 24] and lit([12, 13, 14, 15], 200) == list(range(12, 201))
    # door 87 of the postmistress
    assert 87-4*18 == 15 and 18+3 == 21 and 4*18+5*3 == 87
    # the chocolate: 24 squares and always 23 breaks
    assert breaks(6, 4) == {23} and all(breaks(w, h) == {w*h-1} for w in range(1, 7) for h in range(1, 7))
    # puzzles
    assert [n for n in range(1, 300) if not ways(n, 3, 5)] == [1, 2, 4, 7] and (8, 9, 10) == (3+5, 3*3, 5+5) and lit([8, 9, 10], 100, 3) == list(range(8, 101))
    assert 4*4 == 5*3+1 and all(b >= 3 for n in range(12, 300) for a, b in ways(n) if a == 0)
    assert 60 == 2*30 == 2*2*15 == 2*2*3*5
    # the cards
    assert max(n for n in range(1, 2000) if not ways(n, 5, 17)) == 63 == 5*17-5-17
    nug = {6*a+9*b+20*c for a in range(40) for b in range(30) for c in range(14)}
    assert max(n for n in range(1, 200) if n not in nug) == 43 and all(n in nug for n in range(44, 50))
    # the play: four letters by hand are enough for each door that can be reached
    reach = [n for n in range(1, 25) if ways(n)]
    assert lit([4, 5, 10, 15], 24) == reach
    assert not any(lit(c, 24) == reach for c in combinations(reach, 3))
