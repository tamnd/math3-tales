"""The numbers of T1 6.4: the houses of the town, the slanting horse, the main street, and one division in the Gaussian integers."""


def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def norm(a): return a[0]**2+a[1]**2


R = range(-14, 15)
TOWN = {(x, y): x*x+y*y for x in R for y in R}
houses = sorted(set(TOWN.values()))
assert [n for n in range(1, 23) if n not in houses] == [3, 6, 7, 11, 12, 14, 15, 19, 21, 22]
assert [n for n in range(11) if n in houses] == [0, 1, 2, 4, 5, 8, 9, 10] and [n for n in range(20, 31) if n in houses] == [20, 25, 26, 29]
# there are eight houses with the number 5 and none with 7, 11, 15, 21 or 28
assert [list(TOWN.values()).count(n) for n in (5, 7, 11, 15, 21, 28)] == [8, 0, 0, 0, 0, 0]
# a quarter turn, twice, is back
I = (0, 1)
assert mul(I, I) == (-1, 0) and mul(I, (2, 1)) == (-1, 2) and mul((0, -1), (2, 1)) == (1, -2)
# two steps and one turned to the right: five blocks along the main street
assert (2*2+1, 2*1-2) == (5, 0) == mul((2, 1), (2, -1)) and mul((3, 2), (3, -2)) == (13, 0) and mul((4, 1), (4, -1)) == (17, 0)


def walks(step, n):
    """All places that the horse reaches with sums of its step and the turned ones."""
    return {mul(step, (a, b)) for a in range(-n, n+1) for b in range(-n, n+1)}


# the horse comes to the main street only at the multiples of its number, and each house it visits has a multiple of it
for s in ((1, 1), (2, 1), (3, 2), (4, 1)):
    w = walks(s, 20)
    assert min(x for x, y in w if y == 0 and x > 0) == norm(s) and all(TOWN.get(p, 0) % norm(s) == 0 for p in w)
# who comes to 3? a step with a number that divides 9, so 1 or 9, because no house has the number 3
hit = [s for s in TOWN if s != (0, 0) and any(mul(s, t) == (3, 0) for t in TOWN)]
assert {norm(s) for s in hit} == {1, 9} and {norm(s) for s in TOWN if s != (0, 0) and any(mul(s, t) == (7, 0) for t in TOWN)} == {1, 49}
assert (1, 2) in TOWN and {norm(s) for s in TOWN if s != (0, 0) and any(mul(s, t) == (5, 0) for t in TOWN)} == {1, 5, 25}
# the numbers are multiplied
assert all(norm(mul(a, b)) == norm(a)*norm(b) for a in list(TOWN)[::7] for b in list(TOWN)[::11])
assert mul((2, 1), (3, 2)) == (4, 7) and norm((4, 7)) == 65 and mul((2, 1), (2, 1)) == (3, 4) and norm((3, 4)) == 25
# the division: 13 = 3 (5 + i) + (-2 - 3i), and 5 + i = (-1 + i)(-2 - 3i)
t = mul((3, 0), (5, 1))
assert (t[0]-2, t[1]-3) == (13, 0) and mul((-1, 1), (-2, -3)) == (5, 1) and 5*5+1 == 26 and norm((-2, -3)) == 13
print('T1 6.4 ok')
