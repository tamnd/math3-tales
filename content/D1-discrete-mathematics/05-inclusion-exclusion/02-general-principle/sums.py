"""The numbers of D1 5.2: four damages, fifteen lists, and the partner of each list."""
from itertools import combinations, permutations
from math import comb, gcd

# How many letters lie in each part: (wet, torn, footprints), and how many of these have a pecked corner.
PART = {(1, 0, 0): 30, (0, 1, 0): 20, (0, 0, 1): 10, (1, 1, 0): 40, (1, 0, 1): 12, (0, 1, 1): 8, (1, 1, 1): 20, (0, 0, 0): 20}
PECK = {(1, 0, 0): 3, (0, 1, 0): 3, (0, 0, 1): 2, (1, 1, 0): 10, (1, 0, 1): 4, (0, 1, 1): 2, (1, 1, 1): 8, (0, 0, 0): 4}
LETTERS = [(*p, k < PECK[p]) for p, n in PART.items() for k in range(n)]
LISTS = [J for r in range(1, 5) for J in combinations(range(4), r)]


def on(J): return sum(all(x[i] for i in J) for x in LETTERS)


assert len(LETTERS) == 160 and len(LISTS) == 15 == 4+6+4+1 and [on((i,)) for i in range(4)] == [102, 88, 50, 36]
assert [on(J) for J in combinations(range(4), 2)] == [60, 32, 25, 28, 23, 16]
assert [on(J) for J in combinations(range(4), 3)] == [20, 18, 12, 10] and on((0, 1, 2, 3)) == 8
S = [sum(on(J) for J in combinations(range(4), r)) for r in range(1, 5)]
assert S == [276, 184, 60, 8] and [276, 276-184, 276-184+60, 276-184+60-8] == [276, 92, 152, 144]
assert sum(any(x) for x in LETTERS) == 144 == 140+4 and 160-144 == 16 and 152+16 == 168 == 160+8 and 50-4 == 46
# The number on the wall: on how many lists does one letter with m faults stand, and what is left of its slips?
for m in range(1, 11):
    give, take = sum(comb(m, r) for r in range(1, m+1, 2)), sum(comb(m, r) for r in range(2, m+1, 2))
    assert give == 2**(m-1) and take == give-1
assert (4-6+4, 5-10+10-5, 5+10+10+5+1, 5+10+1, 10+5) == (2, 0, 31, 16, 15) and 2**10-1 == 1023 and 4+4 == 8 and 6+1 == 7
# The partner of a list: put "wet" in, or take it out.
for J in LISTS:
    K = tuple(sorted(set(J) ^ {0}))
    assert (K == ()) == (J == (0,)) and (K == () or (len(K)-len(J)) % 2 == 1)
# Any order of the four kinds of work ends at the same number.
assert {sum(o) for o in permutations([276, -184, 60, -8])} == {144} and -184-8 == -192
# The play: two cards go together if they differ in one damage. Whatever the reader does, the last card alone is one that gives.
for m in (3, 4):
    cards = [J for r in range(1, m+1) for J in combinations(range(m), r)]
    assert sum(1 if len(J) % 2 else -1 for J in cards) == 1


def pairs(left):  # can these sheets be taken down two and two?
    if not left: return True
    a, *rest = left
    return any(bin(a ^ b).count('1') == 1 and pairs([x for x in rest if x != b]) for b in rest)


# Each sheet that gives can be the one that is left, and no sheet that takes.
assert all(pairs([x for x in range(1, 16) if x != stay]) == (bin(stay).count('1') % 2 == 1) for stay in range(1, 16))

# The secret and the puzzles.
free = [n for n in range(1, 211) if gcd(n, 210) == 1]
assert 210-(105+70+42+30)+(35+21+15+14+10+6)-(7+5+3+2)+1 == 48
assert 2**6-1 == 63 and 2**5 == 32 and 32-31 == 1
assert 276-184+60-(160-16) == 8
