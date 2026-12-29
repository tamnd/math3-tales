"""The numbers of T1 2.1: orders on the dial that counts by thirteen."""


def order(a, n):
    k, x = 1, a % n
    while x != 1: x, k = x*a % n, k+1
    return k


def way(a, n):
    w = [1]
    while (x := w[-1]*a % n) not in w: w.append(x)
    return w+[x]


O = {a: order(a, 13) for a in range(1, 13)}
assert way(5, 13) == [1, 5, 12, 8, 1] and 12*5-4*13 == 8 and 8*5-3*13 == 1 and way(3, 13) == [1, 3, 9, 1] and way(12, 13) == [1, 12, 1]
assert way(4, 13) == [1, 4, 3, 12, 9, 10, 1] and way(10, 13) == [1, 10, 9, 12, 3, 4, 1]
assert O == {1: 1, 12: 2, 3: 3, 9: 3, 5: 4, 8: 4, 4: 6, 10: 6, 2: 12, 6: 12, 7: 12, 11: 12}
# last year 4 and 5 danced: 12 saw both, and four stones saw nobody
assert set(range(1, 13))-set(way(4, 13))-set(way(5, 13)) == {2, 6, 7, 11} and 12 in way(4, 13) and 12 in way(5, 13)
# after six beats: the four stand on 12
assert [a for a in O if O[a] > 6] == [2, 6, 7, 11] and all(pow(a, 6, 13) == 12 for a in (2, 6, 7, 11))
# the way back, and the tadpole
assert 5*8 % 13 == 1 and way(2, 12) == [1, 2, 4, 8, 4]
# a thousand steps
assert 1000 == 250*4 == 333*3+1 and pow(5, 1000, 13) == 1 and pow(3, 1000, 13) == 3
# the play: who is home by the end of the song and stands on 9 after a thousand steps
assert [a for a in O if O[a] <= 6 and pow(a, 1000, 13) == 9] == [4, 9]
# secret, home, puzzles
assert sorted(set(O.values())) == [d for d in range(1, 13) if 12 % d == 0] and len({order(a, 11) for a in range(1, 11)}) == 4
assert way(2, 7) == [1, 2, 4, 1] and way(3, 7) == [1, 3, 2, 6, 4, 5, 1] and 100 == 16*6+4 and pow(10, 100, 13) == 3
assert way(7, 10) == [1, 7, 9, 3, 1] and 2026 == 506*4+2 and pow(7, 2026, 10) == 9
# the card: eight perfect shuffles
assert [pow(2, k, 51) for k in range(1, 9)] == [2, 4, 8, 16, 32, 13, 26, 1]
pack = list(range(52))
for _ in range(8): pack = [c for p in zip(pack[:26], pack[26:], strict=True) for c in p]
assert pack == list(range(52))
print('T1 2.1 ok')
