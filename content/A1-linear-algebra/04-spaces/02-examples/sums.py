"""Check the numbers of A1 4.2."""
from math import pi, sin

# songs one after the other: the order matters, and only the empty song changes nothing
BRIDGE, DUCK = ('do', 're', 'mi'), ('la', 'sol')
assert BRIDGE + DUCK != DUCK + BRIDGE
assert BRIDGE + () == BRIDGE and len(BRIDGE + DUCK) > len(BRIDGE)       # nothing that follows can take a note away

# the hum in the notebook of Oliver, and the horn with the swapped wires
LEFT = (0, 2, 3, 2, 0, -2, -3, -2)
RIGHT = tuple(-x for x in LEFT)
assert RIGHT == (0, -2, -3, -2, 0, 2, 3, 2)
assert tuple(x + y for x, y in zip(LEFT, RIGHT, strict=True)) == (0,) * 8
assert tuple(x + y for x, y in zip(LEFT, LEFT, strict=True)) == (0, 4, 6, 4, 0, -4, -6, -4)

# half a turn later does the same for one tone, and not for two tones
ts = [k * pi / 50 for k in range(100)]
assert all(abs(sin(t) + sin(t + pi)) < 1e-9 for t in ts)
assert all(abs(sin(2 * t) + sin(2 * (t + pi)) - 2 * sin(2 * t)) < 1e-9 for t in ts)

# polynomials, with the number in front of 1, x, x^2
assert tuple(a + b for a, b in zip((1, 2, 3), (4, 1, 2), strict=True)) == (5, 3, 5)

# puzzle 1: half of one picture and half of the other
A, B = (0, 10, 4), (10, 0, 4)
assert tuple((a + b) / 2 for a, b in zip(A, B, strict=True)) == (5, 5, 4)


# puzzle 2: each number is the sum of the two before it
def grows(s): return all(s[i] == s[i-1] + s[i-2] for i in range(2, len(s)))


F, L = (1, 1, 2, 3, 5, 8), (2, 1, 3, 4, 7, 11)
S = tuple(a + b for a, b in zip(F, L, strict=True))
assert grows(F) and grows(L) and S == (3, 2, 5, 7, 12, 19) and grows(S)

# how long a low tone is in the air: 343 metres in a second, 100 swings in a second
assert abs(343 / 100 - 3.4) < .05
