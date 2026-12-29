"""The numbers of D1 4.3: ten spots on a stamp, nine days of letters, and the tiles of the whale."""
from itertools import combinations, product
from math import pi, sqrt

# The stamp: 30 millimetres, nine squares, and a glass that shows a circle 15 millimetres wide.
assert 30/3 == 10 and round(10*sqrt(2), 1) == 14.1 and 10*sqrt(2) < 14.2 < 15
assert 7*7 == 49 and 30/7*sqrt(2) < 6.1  # puzzle 3: fifty spots
SPOTS = ((4, 5), (15.5, 3.5), (26, 6), (6, 16), (13, 13), (17.5, 17.5), (27, 15), (3.5, 27), (15, 26), (25, 25.5))
assert len(SPOTS) == 10
WHERE = [(int(x//10), int(y//10)) for x, y in SPOTS]
assert len(set(WHERE)) == 9 and WHERE.count((1, 1)) == 2
APART = sorted((sqrt((a-c)**2+(b-d)**2), i, j) for (i, (a, b)), (j, (c, d)) in combinations(enumerate(SPOTS), 2))
assert APART[0][0] < 14.2 and APART[0][1:] == (4, 5)

# Nine days of letters, from Monday of last week to this Tuesday. A bag holds nine.
DAYS = (29, 37, 19, 40, 34, 15, 11, 23, 24)
TOTAL = [sum(DAYS[:k]) for k in range(10)]
LEFT = [t % 9 for t in TOTAL]
assert TOTAL == [0, 29, 66, 85, 125, 159, 174, 185, 208, 232]
assert LEFT == [0, 2, 3, 4, 8, 6, 3, 5, 1, 7]
RUNS = [(i, j) for i, j in combinations(range(10), 2) if (TOTAL[j]-TOTAL[i]) % 9 == 0]
assert RUNS == [(2, 6)] and sum(DAYS[2:6]) == 19+40+34+15 == 174-66 == 108 == 12*9

# Try it at home: six throws of a die, tried in full.
if __name__ == '__main__':
    assert all(any(sum(t[i:j]) % 6 == 0 for i in range(6) for j in range(i+1, 7)) for t in product(range(1, 7), repeat=6))
assert not any(sum((1, 1, 1, 1, 1)[i:j]) % 6 == 0 for i in range(5) for j in range(i+1, 6))  # five throws are not enough


def odd(x):
    while x % 2 == 0:
        x //= 2
    return x


# The stall with the whale: 18 tiles, nine odd parts.
HOLES = {m: [x for x in range(1, 19) if odd(x) == m] for m in range(1, 18, 2)}
assert len(HOLES) == 9 and HOLES[1] == [1, 2, 4, 8, 16] and HOLES[3] == [3, 6, 12] and HOLES[5] == [5, 10] and HOLES[7] == [7, 14] and HOLES[9] == [9, 18]


def good(s):
    return not any(b % a == 0 for a, b in combinations(s, 2))


NINE = [s for s in combinations(range(1, 19), 9) if good(s)]
assert len(NINE) == 14 and tuple(range(10, 19)) in NINE and not any(good(s) for s in combinations(range(1, 19), 10))

# The clock was set right on Saturday at noon and gains pi hours a day. On Wednesday at a quarter to eight its hand stands at twenty past.
hours = 4*24+7.75
assert round((45+60*hours*pi/24) % 60) == 20

# Puzzle 2: ten different coins, none above 100.
assert 2**10-1 == 1023 and sum(range(91, 101)) == 955
if __name__ == '__main__':
    print(NINE, APART[0], HOLES)
