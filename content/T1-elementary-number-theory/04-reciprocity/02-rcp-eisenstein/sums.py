"""Sums of T1 4.2: the drum of eleven, clicks and beans on the wrong half."""


def ends(a, p): return [k*a % p for k in range(1, (p+1)//2)]


def clicks(a, p): return [k*a//p for k in range(1, (p+1)//2)]


def wrong(a, p): return [r for r in ends(a, p) if 2*r > p]


def opens(a, p): return a % p in {x*x % p for x in range(1, p)}


# the sevens on the drum of eleven
assert ends(7, 11) == [7, 3, 10, 6, 2] and clicks(7, 11) == [0, 1, 1, 2, 3] and sum(clicks(7, 11)) == 7
assert wrong(7, 11) == [7, 10, 6] and not opens(7, 11)
assert 7+14+21+28+35 == 105 == 7*11+28 and sum(ends(7, 11)) == 28 and 7*15 == 105
assert [11-r if 2*r > 11 else r for r in ends(7, 11)] == [4, 3, 1, 5, 2]
assert [7-4, 10-1, 6-5] == [3, 9, 1]
# the five, the three, the nine, the two
assert clicks(5, 11) == [0, 0, 1, 1, 2] and ends(5, 11) == [5, 10, 4, 9, 3] and len(wrong(5, 11)) == 2 and opens(5, 11)
assert sum(clicks(3, 11)) == 2 == len(wrong(3, 11))
assert sum(clicks(9, 11)) == 10 and len(wrong(9, 11)) == 2
assert sum(clicks(2, 11)) == 0 and wrong(2, 11) == [6, 8, 10] and 2*15 == 30
# the lemma, for odd numbers only
for p in (3, 5, 7, 11, 13, 17, 19, 23, 73, 383):
    for a in range(1, min(3*p, 200), 2):
        if a % p: assert sum(k*a//p for k in range(1, (p+1)//2)) % 2 == len(wrong(a, p)) % 2 == (0 if opens(a, p) else 1)
# puzzles
assert clicks(17, 11) == [1, 3, 4, 6, 7] and sum(clicks(17, 11)) == 21 and not opens(17, 11)
assert clicks(5, 13) == [0, 0, 1, 1, 1, 2] and wrong(5, 13) == [10, 7, 12] and not opens(5, 13)
assert all(sum(clicks(1, p)) == 0 and not wrong(1, p) for p in (3, 5, 7, 11, 13))
print('T1 4.2 ok')
