"""The boxes of F1 4.1: three lists for one box, one question in three boxes of numbers, and boxes in boxes."""
from fractions import Fraction as F

OLIVER = ['kettle', 'spoon', 'string', 'duck', 'candle', 'spoon']
ALICE = ['kettle', 'spoon', 'string', 'duck', 'candle']
ABEL = ['candle', 'duck', 'kettle', 'spoon', 'string']
KITCHEN = frozenset(ALICE)
ROLLS = {'string', 'candle'}
WHOLE = range(-50, 51)


def small(numbers):
    """The numbers of a box that answer yes to: is your square less than 5?"""
    return [x for x in numbers if x * x < 5]


IN_N, IN_Z = small(x for x in WHOLE if x >= 0), small(WHOLE)
EMPTY = frozenset()

if __name__ == '__main__':
    assert len(OLIVER) == 6 and len(KITCHEN) == 5
    assert set(OLIVER) == set(ALICE) == set(ABEL) == KITCHEN and 'teapot' not in KITCHEN
    assert ABEL == sorted(KITCHEN)
    assert {x for x in KITCHEN if x in ROLLS} == {'string', 'candle'}
    assert {2, F(4, 2), 1 + 1, 5} == {2, 5} and len({2, F(4, 2), 1 + 1, 5}) == 2
    assert IN_N == [0, 1, 2] and IN_Z == [-2, -1, 0, 1, 2]
    assert (5 ** .5) ** 2 - 5 < 1e-9 and 2.2 < 5 ** .5 < 2.3
    assert 1.5 ** 2 < 5 and 2.2 ** 2 < 5 < 2.3 ** 2 and 3 * 3 == 9
    assert [2 * k for k in range(-2, 3)] == [-4, -2, 0, 2, 4]
    assert not [x for x in WHOLE if x >= 0 and x + 1 == 0]
    assert len(EMPTY) == 0 and len({EMPTY}) == 1 and EMPTY != frozenset({EMPTY})
    box = {1, frozenset({1, 2})}
    assert len(box) == 2 and 1 in box and 2 not in box and frozenset({1, 2}) in box
    # the questions at the end
    assert len({3, 1 + 2, F(6, 2), frozenset({3})}) == 2
    assert [x for x in WHOLE if x * x < 10] == [-3, -2, -1, 0, 1, 2, 3] and [x for x in WHOLE if x >= 0 and x * x < 10] == [0, 1, 2, 3]
    assert {(2 * k) % 10 for k in range(1000)} == {0, 2, 4, 6, 8}
