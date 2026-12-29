"""Every number of A1 5.2 that a reader can check. A key of the market is a list of three numbers, for the bolts 3, 4 and 5."""
from fractions import Fraction as F

R, B, G = (1, 0, 0), (0, 1, 0), (0, 0, 1)                    # the old keys with a red, a blue and a green ribbon
N, E, S, BAKER = (2, 1, 0), (1, 1, 1), (0, 1, 1), (3, 2, 1)  # Nell, Eleanor, Sorrel, the baker


def recipe(keys, goal):
    """The only numbers of turns that bring the bolts to the goal, for independent keys; None if there are none."""
    n = len(keys)
    M = [[F(k[i]) for k in keys] + [F(goal[i])] for i in range(len(goal))]
    r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        assert p is not None, 'these keys are dependent'
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r: M[i] = [x - M[i][c] * y for x, y in zip(M[i], M[r], strict=True)]
        r += 1
    return None if any(row[n] for row in M[r:]) else tuple(row[n] for row in M[:r])


assert recipe((R, B, G), N) == (2, 1, 0)                     # no green in the key of Nell
assert recipe((R, B), E) is None                             # red, blue and Nell never move the last bolt
assert recipe((R, N, G), B) == (-2, 1, 0)                    # blue is Nell without two red
assert recipe((R, N, G), E) == (-1, 1, 1)
assert recipe((E, N, G), BAKER) == (1, 1, 0)                 # no green, so the baker can only push out a neighbour
assert recipe((E, N, G), S) == (2, -1, -1)
assert recipe((N, E, S), (7, -4, 9)) == (-13, 33, -24)       # the strange key of William
assert recipe((N, E, S), (2, 0, -1)) == (1, 0, -1)           # the cupboard of the post office
assert recipe((B, N, G), R) == (F(-1, 2), F(1, 2), 0)        # red could have gone too, but with half turns
assert recipe((R, N, G), S) == (-2, 1, 1)
assert recipe((R, B, G), (0, 3, -1)) == (0, 3, -1)           # puzzle 1
assert recipe(((1, 2), (3, 1)), (1, 0)) == (F(-1, 5), F(2, 5))   # puzzle 3
assert recipe(((1, 0), (2, 1)), (0, 1)) == (-2, 1)           # the knight: one step up is a jump and two steps back
reach = {(2 * a, a + b) for a in range(-9, 10) for b in range(-9, 10)}
assert all(x % 2 == 0 for x, _ in reach)                     # jumps and steps up reach only every second column
