"""What G1 9.4 says about floors, rule books and the string: all colourings of small pieces, all states of a few lamps, and the pieces of the string."""
from fractions import Fraction as F
from itertools import product

COLOURS = 'obw'                                   # orange, blue, white
NIGHTS = {'mon': (0, 11), 'tue': (1, 27), 'wed': (2, 60)}   # where the pattern begins, and the tile that the floor reaches
DOORS = {'mon': 11, 'tue': 27, 'wed': 60}
STATE = (1, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0)      # twelve lamps that keep the three rules of the book
RULES = [((1, 2), lambda a, b: a != b), ((3, 7), lambda a, b: a == b), ((5, 8, 12), lambda a, b, c: a + b + c >= 1)]
WORD = (0, 1, 1, 0)


def touch(a, b):
    """The corridor: two rows laid like bricks. Tile n touches the next two."""
    return 0 < abs(a - b) <= 2


def colour(n, shift=0):
    return COLOURS[(n - 1 + shift) % 3]


def right(floor):
    """floor is a dict from tiles to colours."""
    return all(floor[a] != floor[b] for a in floor for b in floor if touch(a, b))


def colourings(tiles, k=3):
    return [c for c in (dict(zip(tiles, w, strict=True)) for w in product(COLOURS[:k], repeat=len(tiles))) if right(c)]


def goes_on(part, last=9):
    """Is there a right floor of the tiles 1 to last that agrees with the part?"""
    return any(all(c[t] == part[t] for t in part) for c in WHOLE[last])


def piece(word):
    """The piece of the string that belongs to the lamps that one has read: dark is the left third, burning the right third."""
    low, wide = F(0), F(1)
    for a in word:
        wide /= 3
        low += 2 * a * wide
    return low, low + wide


WHOLE = {9: colourings(range(1, 10))}

if __name__ == '__main__':
    assert colourings([1, 2, 3], 2) == [] and len(colourings([1, 2, 3])) == 6            # two colours fail at once, three do not
    for shift, _ in NIGHTS.values():
        assert right({n: colour(n, shift) for n in range(1, 61)})
    assert all(len({colour(n, s) for s, _ in NIGHTS.values()}) == 3 for n in range(1, 61))  # no tile keeps its colour from one morning to the next
    # the table: the right colourings of a piece, and how many of them go on
    table = {(1, 2): (6, 6), (1, 4): (9, 3), (1, 2, 3, 4): (6, 6)}
    for tiles, (n, m) in table.items():
        cs = colourings(tiles)
        assert (len(cs), sum(goes_on(c) for c in cs)) == (n, m)
    assert not goes_on({1: 'o', 4: 'b'}) and all(len(colourings(range(1, n))) == 6 for n in range(3, 10))
    # the rule book
    assert all(rule(*(STATE[i - 1] for i in doors)) for doors, rule in RULES)
    assert [sum(rule(*w) for w in product((0, 1), repeat=len(doors))) for doors, rule in RULES] == [2, 2, 7]
    # "a lamp burns somewhere" and "door n is dark" for each n: finitely many rules can be kept, with one lamp behind a door that no rule names
    for named in product((0, 1), repeat=6):
        assert any(all(not (named[n] and state[n]) for n in range(6)) and any(state) for state in product((0, 1), repeat=7))
    # the string
    assert [piece(WORD[:n]) for n in range(1, 5)] == [(0, F(1, 3)), (F(2, 9), F(1, 3)), (F(8, 27), F(1, 3)), (F(24, 81), F(25, 81))]
    assert piece((1, 0)) == (F(2, 3), F(7, 9)) and colour(3) == colour(60) == 'w' and colour(4) == 'o'            # the questions at the end
    for n in (1, 2, 3, 4):
        parts = sorted(piece(w) for w in product((0, 1), repeat=n))
        assert all(b - a == F(1, 3**n) for a, b in parts) and all(p[1] < q[0] for p, q in zip(parts, parts[1:], strict=False))
        assert all(parts[i + 1][0] - parts[i][1] >= F(1, 3**n) for i in range(len(parts) - 1))
    assert F(2, 9) + F(2, 27) == F(24, 81) == piece(WORD)[0]
    # the palace of strings: with room n shrunk to 1/n, the doors after N add little: the sum of 1/n^2 for n > N is less than 1/N
    assert all(sum(1 / n**2 for n in range(big + 1, 20000)) < 1 / big for big in (1, 5, 10, 100))
    # The theorem on the whole floor is thm:tych-de-bruijn-erdos, the string is thm:tych-cantor-cube, and the four colours of a finite map are a known theorem
