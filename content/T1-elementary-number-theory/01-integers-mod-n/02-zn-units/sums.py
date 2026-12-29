"""Every number of T1 1.2 that a reader can check. A rule sends the coat of chair x to the hook k times x, without the full rounds."""
from math import exp, factorial, gcd


def wall(k, n=12):
    """What hangs on each hook."""
    out = {h: [] for h in range(n)}
    for x in range(n): out[k*x % n].append(x)
    return out


# times 4: three heaps, and the runners of the third and the fourth hill (chairs 3 and 9) on one hook
assert {h: c for h, c in wall(4).items() if c} == {0: [0, 3, 6, 9], 4: [1, 4, 7, 10], 8: [2, 5, 8, 11]}
assert sum(not c for c in wall(4).values()) == 9 and 9*4 == 36 == 3*12
# times 5: one coat on each hook, neighbours five or seven hooks apart, chairs 3 and 9 on hooks 3 and 9
assert [5*x % 12 for x in range(12)] == [0, 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7]
assert {abs(5*x % 12-5*(x+1) % 12) for x in range(12)} == {5, 7} == {abs(7*x % 12-7*(x+1) % 12) for x in range(12)}
assert [wall(5)[h][0] for h in range(4, 9)] == [8, 1, 6, 11, 4]              # five coats between them
# a heap comes exactly from a hole
good = [k for k in range(1, 12) if all(len(c) == 1 for c in wall(k).values())]
hole = [k for k in range(1, 12) if any(k*x % 12 == 0 for x in range(1, 12))]
assert good == [1, 5, 7, 11] and hole == [2, 3, 4, 6, 8, 9, 10] and good == [k for k in range(1, 12) if gcd(k, 12) == 1]
assert 6*2 % 12 == 0 and 8*3 == 24
assert all(abs(11*x % 12-11*(x+1) % 12) in (1, 11) for x in range(12))        # times 11 keeps neighbours together
# the way back
assert 5*5 % 12 == 1 and all(5*(5*x) % 12 == x for x in range(12)) and 5*8 == 40 and 40 % 12 == 4 and 5*4 % 12 == 8
assert all(k*k % 12 == 1 for k in good) and 5*5-2*12 == 1 and sorted(5*k % 12 for k in good) == good and [5*k % 12 for k in good] == [5, 1, 11, 7]
assert 3*5 % 7 == 1 and 3*3 % 7 == 2 and 36 == 12*3
# the star at home
assert [5*i % 12 or 12 for i in range(1, 13)] == [5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7, 12] and {4*i % 12 for i in range(12)} == {0, 4, 8}
# puzzles
assert 3*7 % 10 == 1 and 7*7 % 10 == 9 and 3*9 % 10 == 7
assert [k for k in range(1, 15) if gcd(k, 15) == 1] == [1, 2, 4, 7, 8, 11, 13, 14] and 2*8 % 15 == 1
assert all(5*((5*x+3)-3) % 12 == x for x in range(12))
# the postcards: nobody gets the right coat
for n in (12, 500):
    d = [1, 0]
    for i in range(2, n+1): d.append((i-1)*(d[-1]+d[-2]))
    assert abs(d[n]*1000//factorial(n)-368) <= 1 and round(1000*exp(-1)) == 368
# the card: the check digit of a book
isbn = [0, 1, 3, 1, 3, 9, 1, 3, 9, 9]
assert sum(d*(10-i) for i, d in enumerate(isbn)) == 143 == 13*11 and 7*12 == 84 == 7*12
print('T1 1.2 ok')
