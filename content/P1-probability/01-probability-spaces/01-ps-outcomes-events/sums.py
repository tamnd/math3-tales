"""The numbers of P1 1.1. Two dice, a grey one and a violet one, decide which suitcase is opened."""
from itertools import product

ALL = set(product(range(1, 7), repeat=2))              # (grey, violet)
seven = {(g, v) for g, v in ALL if g + v == 7}          # the suitcase of the professor
six = {(g, v) for g, v in ALL if v == 6}                # the suitcase of Oliver
assert len(ALL) == 36 and len(seven) == 6 and len(six) == 6
assert seven & six == {(1, 6)}                          # both suitcases
assert len(seven | six) == 11 == 6 + 6 - 1              # at least one of them
assert len(ALL - (seven | six)) == 25                   # nobody is searched
assert not {(g, v) for g, v in seven if g == v}         # seven with two equal dice: the cat
assert (4, 3) in seven and (4, 3) not in six            # the throw of the officer
assert len({frozenset(p) for p in ALL}) == 21           # with two dice that one cannot tell apart

# puzzles
four = {(g, v) for g, v in ALL if g + v <= 4}
assert len(four) == 6 and len(ALL - four) == 30
coins = list(product('HT', repeat=3))
assert len(coins) == 8 and sum(c.count('H') == 2 for c in coins) == 3
rain = list(product((0, 1), repeat=2))                  # rain or not, Tuesday or not
assert [int(r) + int(d) + int(not r and not d) for r, d in rain].count(2) == 1 and len(rain) == 4

# the play: the number of squares for each of the four questions
jobs = [lambda g, v: g + v == 7, lambda g, v: g + v == 7 or v == 6, lambda g, v: g + v == 7 and g == v, lambda g, v: max(g, v) == 3]
assert [sum(f(g, v) for g, v in ALL) for f in jobs] == [6, 11, 0, 5]

# the cards
assert 1966 + 39 == 2005
print('P1 1.1: all numbers agree')
