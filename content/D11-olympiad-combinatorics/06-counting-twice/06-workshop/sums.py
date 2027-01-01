"""The numbers of the workshop of D11 6: ropes between six posts, an egg cup in a queue, cards that share one number, and eight puzzles."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb

POSTS = 'ABCDEF'
RING = ('AB', 'BC', 'CD', 'AD', 'EF')  # the plan of Figure 1: five ropes, one ring of four
SEVEN, THIRTEEN = (1, 2, 4), (1, 2, 4, 10)
# The four kinds of plans with seven ropes on six posts, and how many plans are of each kind.
KINDS = ((('AB', 'BC', 'CD', 'DE', 'EF', 'AF', 'AC'), 360), (('AB', 'BC', 'AC', 'AD', 'DE', 'AE', 'AF'), 90),
         (('AB', 'BC', 'AC', 'AD', 'DE', 'AE', 'BF'), 360), (('AB', 'BC', 'AC', 'DE', 'EF', 'DF', 'CD'), 90))


def elbows(ropes, posts=POSTS):
    """For each pair of outer posts the middle posts between them."""
    near = {p: {q for r in ropes if p in r for q in r if q != p} for p in posts}
    return {a + b: sorted(near[a] & near[b]) for a, b in combinations(posts, 2)}


def free(ropes, posts=POSTS):
    return all(len(m) < 2 for m in elbows(ropes, posts).values())


def plans(number, posts=POSTS):
    """All choices of so many ropes that have no ring of four."""
    return [p for p in combinations([a + b for a, b in combinations(posts, 2)], number) if free(p, posts)]


def shape(ropes, posts=POSTS):
    """The same word for two plans that differ only in the names of the posts."""
    return min(tuple(sorted(''.join(sorted(r.translate(str.maketrans(posts, ''.join(q))))) for r in ropes)) for q in permutations(posts))


def heads(queue):
    return sum(h == max(queue[:i + 1]) for i, h in enumerate(queue))


def spread(n):
    """How many queues of n people show 1, 2, ..., n heads."""
    c = Counter(heads(q) for q in permutations(range(n)))
    return [c[k] for k in range(1, n + 1)]


def cards(beans, places):
    return [sorted((b - 1 + k) % places + 1 for b in beans) for k in range(places)]


def gaps(beans, places):
    """The distances between two beans, on the shorter way round."""
    return sorted(min((a - b) % places, (b - a) % places) for a, b in combinations(beans, 2))


def once(hand):
    return all(len(set(a) & set(b)) == 1 for a, b in combinations(hand, 2))


if __name__ == '__main__':
    # Experiment 1: six posts
    assert [k for k, m in elbows(RING).items() if len(m) > 1] == ['AC', 'BD'] and sum(map(len, elbows(RING).values())) == 4
    seven, count = plans(7), Counter()
    for p in seven:
        count[shape(p)] += 1
    print(len(seven), 'of', comb(15, 7), 'plans of seven ropes;', count)
    assert not plans(8) and comb(15, 8) == 6435
    print([count[shape(p)] for p, _ in KINDS])
    assert {shape(p): n for p, n in KINDS} == count and sum(n for _, n in KINDS) == len(seven) == 900 and all(free(p) for p, _ in KINDS)
    # Puzzle 5: one post after the other
    assert len(plans(4, 'ABCD')) == 12 and {shape(p, 'ABCD') for p in plans(4, 'ABCD')} == {shape(('AB', 'BC', 'AC', 'AD'), 'ABCD')} and not plans(5, 'ABCD')
    assert [k for k, m in elbows(('AB', 'BC', 'AC', 'AD'), 'ABCD').items() if not m] == ['AD']
    assert {shape(p, 'ABCDE') for p in plans(6, 'ABCDE')} == {shape(('AB', 'BC', 'AC', 'AD', 'DE', 'AE'), 'ABCDE')}
    assert all(len(m) == 1 for m in elbows(('AB', 'BC', 'AC', 'AD', 'DE', 'AE'), 'ABCDE').values())
    # Experiment 2: the smallest thing is pushed into each queue
    for n in (4, 5):
        old, new = spread(n - 1), spread(n)
        assert new == [(n - 1) * (old + [0])[k] + ([0] + old)[k] for k in range(n)]
    assert (spread(3), spread(4), spread(5)) == ([2, 3, 1], [6, 11, 6, 1], [24, 50, 35, 10, 1])
    assert sum((k + 1) * v for k, v in enumerate(spread(5))) == 274 and F(274, 120) == sum(F(1, k) for k in range(1, 6))
    for q in permutations((2, 3, 4)):
        assert [heads(q[:i] + (1,) + q[i:]) - heads(q) for i in range(4)] == [1, 0, 0, 0]
    # Experiment 3: cards
    assert gaps(SEVEN, 7) == [1, 2, 3] and gaps(THIRTEEN, 13) == [1, 2, 3, 4, 5, 6]
    assert once(cards(SEVEN, 7)) and once(cards(THIRTEEN, 13))
    assert [x for x in range(1, 14) if x not in (1, 2, 4) and once(cards((1, 2, 4, x), 13))] == [10]
    good = [b for b in combinations(range(1, 8), 3) if once(cards(b, 7))]
    assert len(good) == 14
    for t in range(1, 13):  # from one card to another, t places on, one bean comes to the old place of exactly one other bean
        assert sum((a + t - b) % 13 == 0 for a in THIRTEEN for b in THIRTEEN if a != b) == 1
    assert set(THIRTEEN) & set(cards(THIRTEEN, 13)[9]) == {10} and set(THIRTEEN) & set(cards(THIRTEEN, 13)[4]) == {1}
    print(cards(SEVEN, 7), cards(THIRTEEN, 13), sep='\n')
    # Puzzles
    assert (14 // 2, 15 * 7 // 3, comb(15, 2) // 3) == (7, 35, 35)
    assert 9 * 3 % 2 == 1
    assert 9 * (comb(4, 2) + comb(3, 2)) == 81 and comb(7, 2) == 21 and 3 * 21 < 81 <= 4 * 21
    five = [a + b for a, b in combinations('ABCDE', 2)]
    no3 = max(k for k in range(11) if any(not any(elbows(p, 'ABCDE')[r] for r in p) for p in combinations(five, k)))
    assert no3 == 6
    assert all(d * d >= 5 * d - 6 for d in range(5)) and 5 * 14 - 5 * 6 == 40 > 7 * 5
    assert all(d * (d - 1) // 2 >= 3 * d - 6 for d in range(9)) and 3 * 24 - 7 * 6 == 30 > comb(8, 2) == 28
    pairs = list(combinations(range(5), 2))
    book = max((c for n in range(11) for c in combinations(pairs, n) if all(set(a) & set(b) for a, b in combinations(c, 2))), key=len)
    assert len(book) == 4
    rounds = [(0, *q) for q in permutations(range(1, 5))]
    sits = {p: sum(abs(r.index(p[0]) - r.index(p[1])) in (1, 4) for r in rounds) for p in pairs}
    assert len(rounds) == 24 and set(sits.values()) == {12}
    side = [[p for p in pairs if abs(r.index(p[0]) - r.index(p[1])) in (1, 4)] for r in rounds]
    assert all(len(s) == 5 for s in side) and not any(a & b and a & c and b & c for s in side for a, b, c in combinations(map(set, s), 3))
