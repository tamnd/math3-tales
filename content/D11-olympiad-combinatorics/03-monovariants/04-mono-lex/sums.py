"""The numbers of D11 3.4: the evening of Oliver's bag, the order of the lists, and the runs of a small bag."""
from functools import cache
from itertools import product

CUP = 100
LOADS = (9*CUP, 21*CUP, 90*CUP)      # peas after the first, the second and the third walnut
NINE = 21*3600


def clock(sec): return f'{sec//3600 % 24:02d}:{sec//60 % 60:02d}:{sec % 60:02d}'


def evening():
    """(second, what fell, bag after Oliver has put in). The peas slip through first, so a walnut falls only when no pea is left."""
    bag, out, t, loads = [1, 0, 0], [], NINE, iter(LOADS)
    while any(bag):
        k = 2 if bag[2] else 1 if bag[1] else 0
        bag[k] -= 1
        if k == 0: bag[1] += 3
        if k == 1: bag[2] += next(loads)
        out.append((t, k, tuple(bag))); t += 1
    return out


@cache
def runs(bag, most):
    """All possible numbers of balls that fall, when one may put in at most so many of each smaller kind."""
    if not any(bag): return frozenset([0])
    out = set()
    for k in range(3):
        if not bag[k]: continue
        for put in product(range(most+1), repeat=2-k):
            new = tuple(v-(i == k)+(put[i-k-1] if i > k else 0) for i, v in enumerate(bag))
            assert new < bag
            out |= {1+n for n in runs(new, most)}
    return frozenset(out)


if __name__ == '__main__':
    e = evening(); lists = [(1, 0, 0)]+[b for *_, b in e]
    assert all(b < a for a, b in zip(lists, lists[1:], strict=False))
    print('walnuts at', [clock(t) for t, k, _ in e if k == 1], 'last pea', clock(e[-1][0]), 'balls', len(e), 'peas', sum(LOADS))
    assert [clock(t)[:5] for t, k, _ in e if k == 1] == ['21:00', '21:15', '21:50'] and clock(e[-1][0])[:5] == '00:20' and len(e) == 12004
    print('first lists', lists[:4], '... second walnut', [b for t, k, b in e if k == 1][1], 'third', [b for t, k, b in e if k == 1][2])
    # no single number goes one way: the balls, and the sum of the labels
    print('balls', [sum(b) for b in lists[:4]], 'labels', [3*a+2*b+c for a, b, c in lists[:4]])
    print('from ten to ten until midnight', 130*60, 'peas; 9,000 seconds are', 9000/3600, 'hours')
    # a small bag: each run stops, whatever falls first
    print('one walnut, at most 6 peas', sorted(runs((0, 1, 0), 6)))
    print('one apple, at most 2 of each kind', min(runs((1, 0, 0), 2)), 'to', max(runs((1, 0, 0), 2)))
    assert all(runs((0, 1, 0), m) == set(range(1, m+2)) for m in range(12))
    # puzzles
    print(sorted([(1, 5, 2), (1, 4, 9), (0, 9, 9), (1, 5, 0)], reverse=True)); assert 5 in runs((1, 0, 0), 4)
    # the warning: words of any length fall for ever
    words = ['a'*n+'b' for n in range(8)]
    assert all(v < u for u, v in zip(words, words[1:], strict=False)); print(words[:5])
