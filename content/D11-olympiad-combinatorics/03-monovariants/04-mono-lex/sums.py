"""The numbers of D11 3.4: the bag with balls 1, 2 and 3, and the order of a dictionary."""
import random
from functools import cache
from itertools import product

START = (2, 1, 3)    # how many balls with a 3, with a 2, with a 1
MOVES = [(3, 4, 2), (2, 0, 9), (1, 0, 0), (3, 30, 12), (2, 0, 100)]    # the ball that goes out, new 2s, new 1s


def move(bag, out, twos=0, ones=0):
    threes, two, one = bag
    if out == 3:
        assert threes
        return threes - 1, two + twos, one + ones
    assert twos == 0
    if out == 2:
        assert two
        return threes, two - 1, one + ones
    assert one and ones == 0
    return threes, two, one - 1


def run(bag, moves):
    bags = [bag]
    for m in moves:
        bags.append(move(bags[-1], *m))
    return bags


RUN = run(START, MOVES)
BALLS = [sum(b) for b in RUN]
REST = RUN[-1][1] + RUN[-1][2]    # so many moves are left if nothing new comes in
WEIGHTS = (100, 10, 1)
WEIGHED = [sum(w * c for w, c in zip(WEIGHTS, b, strict=True)) for b in RUN]
# a small run from two balls with a 3 to the empty bag, for the picture
SMALL = [(3, 2, 1), (2, 0, 3), *[(1, 0, 0)] * 4, (3, 3, 0), (2, 0, 4), *[(1, 0, 0)] * 3, (2, 0, 5), (2, 0, 0), *[(1, 0, 0)] * 6, (2, 0, 3), *[(1, 0, 0)] * 3]
SMALL_RUN = run((2, 0, 0), SMALL)
WORDS = ['b', 'ab', 'aab', 'aaab', 'aaaab', 'aaaaab']


def place(old, new):
    """The first place where two lists differ: 0, 1 or 2."""
    return next(i for i, (x, y) in enumerate(zip(old, new, strict=True)) if x != y)


if __name__ == '__main__':
    assert RUN == [(2, 1, 3), (1, 5, 5), (1, 4, 14), (1, 4, 13), (0, 34, 25), (0, 33, 125)]
    assert BALLS == [6, 11, 19, 18, 59, 158] and REST == 158 and len(MOVES) + REST == 163
    assert sum(n * c for n, c in zip((3, 2, 1), RUN[0], strict=True)) == 11 and sum(n * c for n, c in zip((3, 2, 1), RUN[1], strict=True)) == 18
    assert WEIGHED == [213, 155, 154, 153, 365, 455]
    for bags in (RUN, SMALL_RUN):
        for old, new in zip(bags, bags[1:], strict=False):
            i = place(old, new)
            assert new[i] == old[i] - 1 and new < old    # Python compares lists as a dictionary does
    assert [place(a, b) for a, b in zip(RUN, RUN[1:], strict=False)] == [0, 1, 2, 0, 1]
    assert SMALL_RUN[-1] == (0, 0, 0) and len(SMALL) == 23
    # no fixed weights: for any weights of a 2 and a 1 there is a number of new 1s that makes the bag heavier
    for two, one in product(range(1, 60), range(1, 8)):
        assert (two // one + 1) * one > two

    # all runs in which at most three balls come in at each move: each has an end
    @cache
    def longest(bag):
        best = 0
        if bag[0]:
            best = max(best, *(1 + longest(move(bag, 3, t, o)) for t in range(4) for o in range(4 - t)))
        if bag[1]:
            best = max(best, *(1 + longest(move(bag, 2, 0, o)) for o in range(4)))
        if bag[2]:
            best = max(best, 1 + longest(move(bag, 1)))
        return best
    assert longest((0, 1, 0)) == 4 and longest((1, 0, 0)) == 13 and longest((2, 1, 3)) == 33
    # one ball with a 2: m new balls with a 1 make m + 1 moves
    for m in (0, 5, 100):
        bag, n = move((0, 1, 0), 2, 0, m), 1
        while any(bag):
            bag, n = move(bag, 1), n + 1
        assert n == m + 1
    # a hundred wild runs, with a fixed seed
    dice = random.Random(34)
    for _ in range(100):
        bag, n = (2, 1, 3), 0
        while any(bag):
            out = dice.choice([k for k, c in zip((3, 2, 1), bag, strict=True) if c])
            new = move(bag, out, dice.randrange(12) if out == 3 else 0, dice.randrange(20) if out > 1 else 0)
            assert new < bag
            bag, n = new, n + 1
    # the words: each stands before the one that came before it, and by length first each comes after it
    assert all(x > y for x, y in zip(WORDS, WORDS[1:], strict=False))
    assert 'azure' < 'bad' and 'ay' < 'ba'
    # the answer to question 1
    assert sorted([(1, 5, 2), (1, 4, 9), (0, 9, 9), (1, 5, 0)]) == [(0, 9, 9), (1, 4, 9), (1, 5, 0), (1, 5, 2)]
