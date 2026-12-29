"""The numbers of T1 3.5: the four calls of a gate in the hall of 77, and the two halls in it."""
from math import gcd


def calls(d, n): return [x for x in range(1, n) if (x*x-d) % n == 0]


assert 77 == 7*11 and 76//2 == 38
# gate 15
assert calls(15, 77) == [13, 20, 57, 64] and 13*13 == 169 == 2*77+15 and [15+77*k for k in (1, 2)] == [92, 169] and 77-13 == 64 and 77-20 == 57
assert 20*20 == 400 == 5*77+15 and 400-169 == 231 == 3*77 == 7*33 and 20-13 == 7 and 20+13 == 33 == 3*11
# in the small halls
assert (15 % 7, 15 % 11) == (1, 4) and calls(1, 7) == [1, 6] and calls(4, 11) == [2, 9]
assert {(x % 7, x % 11): x for x in calls(15, 77)} == {(6, 2): 13, (6, 9): 20, (1, 2): 57, (1, 9): 64}
# gate 37
assert (37 % 7, 37 % 11) == (2, 4) and calls(2, 7) == [3, 4] and calls(37, 77) == [24, 31, 46, 53]
assert {(x % 7, x % 11): x for x in calls(37, 77)} == {(3, 2): 24, (3, 9): 31, (4, 2): 46, (4, 9): 53}
assert [x for x in calls(37, 77) if x % 4 == 0] == [24] and 24 == 4*6 and 24*24 == 576 == 7*77+37
assert [2+11*k for k in range(3)] == [2, 13, 24] and [x % 7 for x in (2, 13, 24)] == [2, 6, 3]
# gate 2 opens in the hall of 7 and not in the hall of 11; gate 6 opens in neither
assert calls(2, 7) and not calls(2, 11) and not calls(2, 77) and not calls(6, 7) and not calls(6, 11) and not calls(6, 77)
opens = [d for d in range(1, 77) if gcd(d, 77) == 1 and calls(d, 77)]
units = [d for d in range(1, 77) if gcd(d, 77) == 1]
assert len(units) == 60 and len(opens) == 15 == 3*5 and all(len(calls(d, 77)) == 4 for d in opens)
# the secret: 60 = 4*3*5 for 120, 25, and the equation
assert len(calls(1, 105)) == 8 and calls(1, 15) == [1, 4, 11, 14] and calls(1, 8) == [1, 3, 5, 7]
assert calls(24, 25) == [7, 18] and [x for x in range(7) if (x*x+x+1) % 7 == 0] == [2, 4] and (-3) % 7 == 4
assert not [x for x in range(7) if (3*x*x+5*x+1) % 7 == 0]
for k in range(3, 9): assert all(len(calls(d, 2**k)) == (4 if d % 8 == 1 else 0) for d in range(1, 2**k, 2))
# puzzles
assert calls(4, 15) == [2, 7, 8, 13] and calls(1, 77) == [1, 34, 43, 76]
assert 60*60 % 91 == 3600-39*91 == 51 and calls(51, 91) == [18, 31, 60, 73] and 31-18 == 13 and 31+18 == 49 and gcd(49, 91) == 7
# the card
assert 8051 == 8100-49 == 90**2-7**2 == 83*97
print('T1 3.5 ok')
