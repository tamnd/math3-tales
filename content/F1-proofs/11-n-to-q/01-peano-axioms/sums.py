"""The numbers of F1 11.1: the boxes, the three wrong streets, four houses, and the bread."""
from itertools import product

RING = {0: 1, 1: 2, 2: 0}
LOOP = {0: 1, 1: 2, 2: 3, 3: 1}


def boxes(n):
    """Box n as a set: it holds all the boxes before it."""
    held = []
    for _ in range(n + 1):
        held.append(frozenset(held))
    return held[n]


def reached(street, start=0):
    seen, here = set(), start
    while here not in seen:
        seen.add(here)
        here = street[here]
    return seen


def rules(street, start=0):
    """Which of the three rules a street with an end keeps."""
    after = list(street.values())
    return len(set(after)) == len(after), start not in after, reached(street, start) == set(street)


def bread(n, first=1):
    return first if n == 0 else 2 * bread(n - 1, first)


if __name__ == '__main__':
    assert [len(boxes(n)) for n in range(5)] == [0, 1, 2, 3, 4]
    assert boxes(4) == boxes(3) | {boxes(3)}
    assert rules(RING) == (True, False, True) and rules(LOOP) == (False, True, True)
    # the row behind: x -> x + 1 on 0, 1, 2, ... and on a row without a first house. On a piece, the front row is closed
    front, behind = {('front', k) for k in range(50)}, {('behind', k) for k in range(-50, 50)}
    after = {(row, k): (row, k + 1) for row, k in front | behind}
    assert len(set(after.values())) == len(after) and ('front', 0) not in after.values() and not front & behind
    # four houses: 256 plans, and none keeps rules 1 and 2 together
    plans = [dict(enumerate(p)) for p in product(range(4), repeat=4)]
    assert len(plans) == 256 and not any(rules(p)[0] and rules(p)[1] for p in plans)
    assert rules(dict(enumerate((1, 2, 3, 0)))) == (True, False, True) and rules(dict(enumerate((1, 2, 3, 1)))) == (False, True, True)
    # bread
    assert [bread(n) for n in range(5)] == [1, 2, 4, 8, 16]
    assert 2 * bread(2) == 8 != bread(0)       # the ring: house 2 leads to house 0
    assert 2 * bread(3) == 16 != bread(1) == 2  # the loop: house 3 leads to house 1
    # think about it
    assert rules({0: 0}) == (True, False, True)
    assert [5 + 3 * n for n in range(5)] == [5, 8, 11, 14, 17]
    print('ok')
