"""The sums of F1 9.4: the bill, the three answers on three clocks, the steps of four, the secret, the play, the puzzles."""
from collections import Counter

true, pen, frame = 4738*687, 3255076, 3525006
assert true == 3255006 and sorted((true, pen, frame))[1] == pen
digits = lambda n: sum(map(int, str(n)))
# the post clock, the last digit, the ring of nine, the clock of seven
assert 100 == 14*7+2 and (3+100) % 7 == 5 and {n % 7 for n in (3, 10, 17, 101)} == {3}
assert 8*7 == 56 and {n % 10 for n in (true, pen, frame)} == {6} == {4738*687 % 10}
assert (digits(4738), digits(687), digits(true), digits(frame), digits(pen)) == (22, 21, 21, 21, 28)
assert (4738 % 9, 687 % 9, 4*3 % 9, true % 9, frame % 9, pen % 9) == (4, 3, 3, 3, 3, 1) and all(10**k % 9 == 1 for k in range(30))
assert (4738 % 7, 687 % 7, true % 7, frame % 7, pen % 7) == (6, 1, 6, 2, 6) and pen-true == 70 and sorted(str(true)) == sorted(str(frame))
assert all((true+630) % n == true % n for n in (7, 9, 10)) and 7*9*10 == 630
# the blot
assert 4*3 % 10 == 4*8 % 10 == 2 and [4*k % 10 for k in range(1, 11)] == [4, 8, 2, 6, 0]*2 and [4*k % 7 for k in range(1, 8)] == [4, 1, 5, 2, 6, 3, 0]
assert set(Counter(4*k % 10 for k in range(10)).values()) == {2}
# the secret
assert len(str(7**100)) == 85 and 7**4 == 2401 and 7**100 % 10 == 1 and 2**10 % 7 == 2 and 2**3 % 7 == 1 and 10 % 7 == 3
assert all((n-digits(n)) % 9 == 0 for n in range(5000))
# the puzzles
assert 1000 == 142*7+6 and [3**k % 10 for k in range(1, 6)] == [3, 9, 7, 1, 3] and 2026 == 506*4+2 and pow(3, 2026, 10) == 9
assert 111111**2 == 12345654321 and digits(12345654321) == 36 and 111111 == 7*15873 and digits(111111) == 6
# the play: each bill, its answers, the smallest number of clocks that leaves one answer
clocks = (7, 9, 10, 11)
bills = [((23, 46), (0, 27, 110)), ((4738, 687), (0, 70, 270000)), ((347, 58), (0, 77, 90, 630)), ((905, 764), (0, 6930))]
assert [a*b for (a, b), _ in bills] == [1058, 3255006, 20126, 691420] and 1058+27 == 1085 and 1058+110 == 1168
masks = [[c for c in range(16) if all(any(c >> i & 1 and w % m for i, m in enumerate(clocks)) for w in ws if w)] for _, ws in bills]
assert [min((c.bit_count() for c in m), default=None) for m in masks] == [1, 1, 2, None] and 7*9*10*11 == 6930
assert [c for c in masks[0] if c.bit_count() == 1] == [1] and [c for c in masks[1] if c.bit_count() == 1] == [8]
# the cards and the postcard
assert 13976 == 23*607+15 and (13976 % 9, 607 % 9, 23 % 9, 20 % 9, 17 % 9) == (8, 4, 5, 2, 8)
swaps = [(a, b) for a in range(10) for b in range(10) if a != b]
assert round(100*sum((3*a+b-3*b-a) % 10 != 0 for a, b in swaps)/len(swaps), 1) == 88.9
assert [s for s in range(1, 12) if len({s*k % 12 for k in range(12)}) == 12] == [1, 5, 7, 11]
print('F1 9.4: all sums are right')
