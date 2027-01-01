"""The numbers of tale 11.2: lists of lamp pictures in which one switch is turned at each step."""
from itertools import pairwise

LETTERS = 'abcdefghij'  # the lamp at the right is a, and each new lamp stands at the left


def gray(d):
    """The list for d lamps: the last list with the new lamp dark, then the last list backwards with the new lamp lit."""
    old = gray(d - 1) if d > 1 else ['']
    return ['0' + w for w in old] + ['1' + w for w in reversed(old)]


def turned(a, b):
    """The switches between two pictures, from right to left."""
    return [LETTERS[i] for i, (x, y) in enumerate(zip(reversed(a), reversed(b), strict=True)) if x != y]


def steps(words):
    """The switches for each step, and at the end those from the last picture to the first."""
    return [turned(a, b) for a, b in zip(words, words[1:] + words[:1], strict=True)]


COUNT = [f'{n:03b}' for n in range(8)]
BETWEEN = ['011', '111', '101', '100']  # boat 3 to boat 4, the left switch first
OLIVER = ['000', '001', '011', '010', '110', '100', '101', '111']
RING = '00010111'  # the ring of eight bits in the history note


def good(words):
    d = len(words[0])
    return len(words) == len(set(words)) == 2 ** d and all(len(s) == 1 for s in steps(words))


def reach(start, n):
    """All pictures that one reaches from start if exactly n switches are turned at each step."""
from itertools import pairwise

    seen, todo = {start}, [start]
    for w in todo:
        for v in COUNT:
            if len(turned(w, v)) == n and v not in seen:
                seen.add(v)
                todo.append(v)
    return seen


if __name__ == '__main__':
    assert gray(1) == ['0', '1'] and gray(2) == ['00', '01', '11', '10']
    assert gray(3) == ['000', '001', '011', '010', '110', '111', '101', '100']
    assert all(good(gray(d)) for d in range(1, 11)) and len(gray(10)) == 1024 and len(gray(4)) == 16
    assert [len(s) for s in steps(COUNT)] == [1, 2, 1, 3, 1, 2, 1, 3]
    assert [int(w, 2) for w in BETWEEN] == [3, 7, 5, 4] and all(len(turned(a, b)) == 1 for a, b in pairwise(BETWEEN))
    assert len(set(OLIVER)) == 8 and [len(s) for s in steps(OLIVER)] == [1] * 7 + [3]
    assert ''.join(s[0] for s in steps(gray(3))) == 'abacabac'
    assert ''.join(s[0] for s in steps(gray(4))) == 'abacabadabacabad'
    for d in range(2, 8):
        words, half = gray(d), 2 ** (d - 1)
        assert words[half - 1][1:] == words[half][1:] and words[0][1:] == words[-1][1:]
    assert reach('000', 2) == {'000', '011', '101', '110'} and reach('000', 1) == set(COUNT)
    assert {int(w, 2) for w in reach('001', 2)} == {1, 2, 4, 7}
    # question 1: each list of boats in which the last picture needs one switch; question 3: three lamps and a list of seven
    assert {(RING + RING)[i:i + 3] for i in range(8)} == set(COUNT)
    print('ok')
