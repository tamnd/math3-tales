"""Every number of T1 1.3 that a reader can check. One pull of the rope turns a drum with n notches by a notches."""
from math import gcd


def answers(a, b, n):
    return [x for x in range(n) if a*x % n == b % n]


# the sore spot in notch 21, and the card with 35 boxes
assert answers(14, 21, 35) == [4, 9, 14, 19, 24, 29, 34] and 4*14 == 56 == 35+21 and 5*14 == 70 == 2*35
assert [14*x % 35 for x in range(6)] == [0, 14, 28, 7, 21, 0]
# the line in notch 20 never comes, however often one pulls
assert answers(14, 20, 35) == [] and {14*x % 35 for x in range(2000)} == {0, 7, 14, 21, 28}
assert [20+35*k for k in range(5)] == [20, 55, 90, 125, 160] and all((20+35*k) % 7 == 6 for k in range(2000))
# the window upstairs shows the notch that is 6 further
assert [(14*x+6) % 35 for x in range(5)] == [6, 20, 34, 13, 27]
# the small drum with five places: 7 notches are one place, and there one can undo a 2
assert answers(2, 3, 5) == [4] and 2*3 % 5 == 1 and 3*3 % 5 == 4
# the theorem, tried on all small drums
for n in range(1, 40):
    for a in range(n):
        for b in range(n):
            d, s = gcd(a, n), answers(a, b, n)
            assert len(s) == (d if b % d == 0 else 0) and all(y-x == n//d for x, y in zip(s, s[1:], strict=False))
# at home: jumps of 8 minutes
assert answers(8, 20, 60) == [10, 25, 40, 55] and answers(8, 30, 60) == [] and gcd(8, 60) == 4 and 8*10 == 80
# puzzles
assert answers(8, 4, 12) == [2, 5, 8, 11] and min(x for x in range(1, 99) if (15*x-6) % 21 == 0) == 6 and 15*6-21*4 == 6
assert all((15*x-21*y) % 3 == 0 for x in range(20) for y in range(20))
assert sum(1 for b in range(35) if answers(10, b, 35)) == 7 and all(len(answers(10, b, 35)) in (0, 5) for b in range(35))
# the other jobs of the play
assert answers(5, 7, 12) == [11] and answers(6, 4, 10) == [4, 9] and answers(6, 5, 10) == []
# the bells of the week
assert [d for d in range(1, 8) if d % 4 == 3 and d % 5 == 3] == [3]
# the card with the gears
assert gcd(7, 19) == 1 and gcd(7, 14) == 7 and gcd(41, 11) == 1 and gcd(40, 10) == 10 and gcd(44, 29) == gcd(22, 29) == 1
print('T1 1.3 ok')
