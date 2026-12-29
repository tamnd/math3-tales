"""Every number and every claim of F1 4.2 that a reader can check."""
S = lambda *a: frozenset(a)
EMPTY = S()
tin = S('teaspoon', 'thimble', 'blue button'); clocks = S(*(f'clock {i}' for i in range(6)))

# Monday evening: the big box has six clocks, the empty box and the tin. It says no when one asks for the spoon.
big = clocks | {EMPTY, tin}
assert len(big) == 8 and 'teaspoon' not in big and tin in big and 'teaspoon' in tin
# Put in: one thing more. Poured out: three things more, and then the tin is not in it.
before = clocks | {EMPTY}
assert len(before | {tin}) == len(before)+1 and len(before | tin) == len(before)+3
assert tin <= before | tin and tin not in before | tin and not tin <= before | {tin}
# Alice's cigar box: five marbles and a whistle are six lines.
assert len([*'mmmmm', 'w']) == 6

# The empty box is a part of every box, and it lies only in the one with the clocks.
flutes = S(*(f'flute {i}' for i in range(7)))
assert EMPTY <= big and EMPTY in big and EMPTY <= flutes and EMPTY not in flutes and EMPTY <= EMPTY and big | EMPTY == big
# As it was: there, but not back.
packed = S('teaspoon', 'thimble')
assert packed <= tin and not tin <= packed and packed | {'blue button'} == tin

# The mathematical secret.
assert S(1, 2) <= S(1, 2, 3) and S(1, 2) in S(S(1, 2), 3) and len(S(S(1, 2), 3)) == 2 and 1 not in S(S(1, 2), 3)
assert S(1) in S(1, S(1)) and S(1) <= S(1, S(1))
A, B = {n for n in range(-600, 601) if n % 6 == 0}, {n for n in range(-600, 601) if n % 2 == 0 and n % 3 == 0}
assert A == B and all(3*m % 2 == 1 for m in range(-99, 100, 2))

# The puzzles.
A = S(1, 2, 3)
assert [2 in A, S(2) in A, S(2) <= A, EMPTY <= A, EMPTY in A] == [True, False, True, True, False]
assert len(S(EMPTY)) == 1 == len(S(A))
some = [S(*(i for i in range(3) if k >> i & 1)) for k in range(8)]
assert all(a == b == c for a in some for b in some for c in some if a <= b <= c <= a)

# The seven pairs of the play: (large box, small box, lies in it, is a part of it).
d, k, c, s, b5 = 'duck key candle spoon 5'.split()
PLAY = [(S(d, k, c), S(d, k), 0, 1), (S(c, S(d, k)), S(d, k), 1, 0), (S(d, k), S(d, s), 0, 0), (S(d, k), EMPTY, 0, 1),
        (S(s, EMPTY), EMPTY, 1, 1), (S(b5, S(b5)), S(b5), 1, 1), (S(S(S(b5))), S(b5), 0, 0)]
assert all((small in large, small <= large) == (bool(i), bool(p)) for large, small, i, p in PLAY)
