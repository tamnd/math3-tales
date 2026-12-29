"""Every number of T1 1.6 that a reader can check. Four wheels with p places each are a number with four digits to the base p."""


def digits(x, p, n=4):
    return ''.join(str(x//p**i % p) for i in reversed(range(n)))


def lifts(c, p, n):
    """All x below p**n whose square leaves c."""
    return [x for x in range(p**n) if (x*x-c) % p**n == 0]


# all settings of the four wheels, one minute each
assert 7**4 == 2401 and 2401/60 > 40 and 2401 == 40*60+1 and 84 == 60+24
# the two numbers, wheel by wheel
assert [lifts(2, 7, n) for n in (1, 2, 3, 4)] == [[3, 4], [10, 39], [108, 235], [235, 2166]]
assert digits(2166, 7) == '6213' and digits(235, 7) == '0454' and 6*343+2*49+1*7+3 == 2166 and 4*49+5*7+4 == 235 and 235+2166 == 2401
# seven numbers sit above chair 3, and one of them is right on 49 chairs
over = [3+7*t for t in range(7)]
assert over == [3, 10, 17, 24, 31, 38, 45] and [x*x for x in over[:4]] == [9, 100, 289, 576] and [x*x % 49 for x in over] == [9, 2, 44, 37, 30, 23, 16]
assert [(x*x-2)//7 % 7 for x in over] == [1, 0, 6, 5, 4, 3, 2]
# the rest of the square, in rounds: 1, 2, 34, and the jump of 6 for each step of a wheel
assert 3*3 == 2+1*7 and 10*10 == 2+2*49 and 108*108 == 11664 == 2+34*343 and 34 == 4*7+6 and 2166**2 == 4691556 == 2+1954*2401
for x, m in ((3, 7), (10, 49), (108, 343)):
    e = (x*x-2)//m
    assert all((((x+t*m)**2-2)//m-(e+6*t)) % 7 == 0 for t in range(7)) and (e+6*(e % 7)) % 7 == 0
assert (3+1*7, 10+2*49, 108+6*343) == (10, 108, 2166) and 2+6*2 == 14 and 34+6*6 == 70
assert (10+49)**2 == 100+2*10*49+49*49 == 3481
# the other one: the jump is 8, that is 1
assert 4*4 == 2+2*7 and 39*39 == 1521 == 2+31*49 and 31 == 4*7+3 and 235*235 == 55225 == 2+161*343 == 2+23*2401 and 161 == 23*7
assert (4+5*7, 39+4*49, 235+0*343) == (39, 235, 235)
# where it breaks: twos, and sevens with 7
assert [lifts(1, 2, n) for n in (3, 4)] == [[1, 3, 5, 7], [1, 7, 9, 15]] and 9 == 8+1 and 11*11 == 121 == 7*16+9 and 25 == 16+9 and 13*13 == 169 == 10*16+9
assert lifts(7, 7, 1) == [0] and not lifts(7, 7, 2) and all((7*t)**2 % 49 == 0 for t in range(7))
# the sixth bell on Friday
assert 83 % 13 == 5 and 5+13*6 == 83
# the play: sevens 2, fives 6, threes 7, sevens 7, twos 5
assert [digits(x, 5) for x in lifts(6, 5, 4)] == ['0414', '4031'] and [digits(x, 3) for x in lifts(7, 3, 4)] == ['0111', '2112']
assert not lifts(5, 2, 4) and lifts(5, 2, 2) == [1, 3] and not lifts(5, 2, 3) and digits(6, 5) == '0011' and digits(7, 3) == '0021' and digits(5, 2) == '0101'
# at home, in tens: numbers that come back at the end of their square; and the puzzles
assert [x for x in range(10**1) if x*x % 10 == x] == [0, 1, 5, 6] and 25*25 == 625 and 625*625 == 390625 and 76*76 == 5776 and 376*376 == 141376
assert [x for x in range(100) if x*x % 100 == x] == [0, 1, 25, 76] and [x for x in range(1000) if x*x % 1000 == x] == [0, 1, 376, 625]
assert lifts(4, 5, 2) == [2, 23] and lifts(6, 5, 2) == [9, 16] and 16*16 == 256 and 9*9 == 81 and lifts(6, 5, 3) == [16, 109]
assert lifts(3, 11, 2) == [27, 94] and 27*27 == 729 == 6*121+3
assert lifts(3, 11, 1) == [5, 6] and [(5+11*t)**2 % 121 for t in range(3)] == [25, 14, 3]
print('T1 1.6 ok')
