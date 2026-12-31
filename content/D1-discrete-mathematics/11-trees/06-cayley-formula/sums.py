"""Every number of D1 11.6: all nets on a few islands, the telegram of a net, and the net of a telegram."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial

NET = [(1, 2), (2, 5), (4, 5), (5, 6), (3, 6), (6, 7)]  # Arn is 1, Bor is 2, and so on up to Gor, which is 7
BAKER = (4, 4, 1, 4, 7)
STAR, ROW = (5,) * 5, (2, 3, 4, 5, 6)


def pair(a, b):
    return (min(a, b), max(a, b))


def is_tree(isles, net):
    seen, todo = {isles[0]}, [isles[0]]
    while todo:
        v = todo.pop()
        for a, b in net:
            for x, y in ((a, b), (b, a)):
                if x == v and y not in seen:
                    seen.add(y)
                    todo.append(y)
    return len(net) == len(isles) - 1 and len(seen) == len(isles)


def nets(n):
    """All nets on the islands 1 to n, by trying all choices of n - 1 cables."""
    isles = range(1, n + 1)
    return [t for t in combinations(list(combinations(isles, 2)), n - 1) if is_tree(isles, t)]


def degree(net):
    return Counter(v for c in net for v in c)


def write(net):
    """The steps of the telegram: (all leaves, the smallest leaf, its neighbour)."""
    left, steps = [pair(*c) for c in net], []
    while len(left) > 1:
        d = degree(left)
        leaves = sorted(v for v in d if d[v] == 1)
        cable = next(c for c in left if leaves[0] in c)
        steps.append((leaves, leaves[0], sum(cable) - leaves[0]))
        left.remove(cable)
    return steps


def telegram(net):
    return tuple(s[2] for s in write(net))


def read(word):
    """The steps of reading: (the rest of the telegram, the numbers that are missing in it, the cable). The last cable has an empty rest."""
    here, steps = set(range(1, len(word) + 3)), []
    for i in range(len(word)):
        missing = sorted(here - set(word[i:]))
        steps.append((word[i:], missing, pair(missing[0], word[i])))
        here.remove(missing[0])
    steps.append(((), sorted(here), pair(*here)))
    return steps


def net_of(word):
    return [s[2] for s in read(word)]


def shape(net):
    """A name for the form of a net, the same for two nets if one becomes the other by new numbers."""
    near = {}
    for a, b in net:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)

    def tell(v, back):
        return '(' + ''.join(sorted(tell(w, v) for w in near[v] if w != back)) + ')'
    return min(tell(v, None) for v in near)


# The six forms on six islands, each drawn from one net, with the number of nets of this form.
FORMS = {
    'row': ((1, 2), (2, 3), (3, 4), (4, 5), (5, 6)),
    'near': ((1, 2), (2, 3), (3, 4), (4, 5), (2, 6)),
    'middle': ((1, 2), (2, 3), (3, 4), (4, 5), (3, 6)),
    'cross': ((1, 2), (2, 3), (3, 4), (2, 5), (2, 6)),
    'double': ((1, 2), (2, 3), (3, 4), (2, 5), (3, 6)),
    'star': ((1, 2), (1, 3), (1, 4), (1, 5), (1, 6)),
}
SIX = Counter(map(shape, nets(6)))
MANY = {name: SIX[shape(net)] for name, net in FORMS.items()}
FOUR = nets(4)

if __name__ == '__main__':
    assert write(NET) == [([1, 3, 4, 7], 1, 2), ([2, 3, 4, 7], 2, 5), ([3, 4, 7], 3, 6), ([4, 7], 4, 5), ([5, 7], 5, 6)]
    assert telegram(NET) == (2, 5, 6, 5, 6)
    def table(word):
        return [(m, c) for _, m, c in read(word)]
    assert table((2, 5, 6, 5, 6)) == [([1, 3, 4, 7], (1, 2)), ([2, 3, 4, 7], (2, 5)), ([3, 4, 7], (3, 6)), ([4, 7], (4, 5)),
                                       ([5, 7], (5, 6)), ([6, 7], (6, 7))]
    assert table(BAKER) == [([2, 3, 5, 6], (2, 4)), ([3, 5, 6], (3, 4)), ([5, 6], (1, 5)), ([1, 6], (1, 4)), ([4, 6], (4, 7)), ([6, 7], (6, 7))]
    assert is_tree(range(1, 8), net_of(BAKER)) and telegram(net_of(BAKER)) == BAKER
    assert set(net_of(STAR)) == {pair(5, v) for v in (1, 2, 3, 4, 6, 7)} and net_of(ROW) == [(k, k + 1) for k in range(1, 7)]

    for n in range(2, 7):  # each net has one telegram and each telegram has one net
        all_nets = nets(n)
        assert len(all_nets) == n**(n - 2) == [1, 3, 16, 125, 1296][n - 2]
        words = {telegram(t) for t in all_nets}
        assert words == set(product(range(1, n + 1), repeat=n - 2)) and len(words) == len(all_nets)
        for t in all_nets:
            assert sorted(net_of(telegram(t))) == sorted(t)
            assert all(telegram(t).count(v) == degree(t)[v] - 1 for v in range(1, n + 1))
    assert 7**5 == 16807 == len({tuple(sorted(net_of(w))) for w in product(range(1, 8), repeat=5)}) and 7**4 == 2401
    assert sorted(max(degree(t).values()) for t in FOUR) == [2] * 12 + [3] * 4 and factorial(4) // 2 == 12

    assert len(SIX) == len(FORMS) == 6 and sum(MANY.values()) == 1296
    assert MANY == dict(row=360, near=360, middle=360, cross=120, double=90, star=6) and factorial(6) == 720
    assert len({tuple(sorted(pair(p[a - 1], p[b - 1]) for a, b in FORMS['row'])) for p in permutations(range(1, 7))}) == 360
    print('ok')
