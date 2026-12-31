"""The numbers of the workshop of F1 Chapter 6: twelve buttons, the 512 relations on three things, and getting dressed."""
from itertools import permutations, product

# colour, holes: three white with two holes, two white with four, one blue with two, three blue with four, three brown with four
BUTTONS = [('white', 2)] * 3 + [('white', 4)] * 2 + [('blue', 2)] + [('blue', 4)] * 3 + [('brown', 4)] * 3
SIZES = [12, 13, 14, 15]
THREE = (1, 2, 3)
CELLS = [(a, b) for a in THREE for b in THREE]
CLOTHES = ['left sock', 'right sock', 'trousers', 'left shoe', 'right shoe', 'shirt', 'coat']
FIRST = [('left sock', 'left shoe'), ('right sock', 'right shoe'), ('trousers', 'left shoe'), ('trousers', 'right shoe'), ('shirt', 'coat')]
WISHES = [[(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)], [(1, 1)], [(1, 1), (2, 2), (3, 3), (1, 2), (1, 3)], [(1, 1), (2, 2), (3, 3)]]


def reflexive(r, things=THREE):
    return all((a, a) in r for a in things)


def symmetric(r):
    return all((b, a) in r for a, b in r)


def antisymmetric(r):
    return all(a == b for a, b in r if (b, a) in r)


def transitive(r):
    return all((a, d) in r for a, b in r for c, d in r if b == c)


def answers(r):
    r = set(r)
    return reflexive(r), symmetric(r), antisymmetric(r), transitive(r)


def cuts(n):
    """All partitions of the numbers 1 to n."""
    if n == 0:
        return [[]]
    return [new for p in cuts(n - 1) for new in [[*p, [n]], *([*p[:i], [*p[i], n], *p[i + 1:]] for i in range(len(p)))]]


if __name__ == '__main__':
    assert len(BUTTONS) == 12 and [sum(b[0] == c for b in BUTTONS) for c in ('white', 'blue', 'brown')] == [5, 4, 3]
    assert [sum(b[1] == h for b in BUTTONS) for h in (2, 4)] == [4, 8] and len(set(BUTTONS)) == 5
    either = {(a, b) for a in BUTTONS for b in BUTTONS if a[0] == b[0] or a[1] == b[1]}
    assert not transitive(either) and (('white', 2), ('blue', 4)) not in either
    every = [{c for c, on in zip(CELLS, bits, strict=True) if on} for bits in product((0, 1), repeat=9)]
    count = {n: sum(answers(r)[i] for r in every) for i, n in enumerate(('reflexive', 'symmetric', 'antisymmetric', 'transitive'))}
    count['equivalence'] = sum(answers(r)[0] and answers(r)[1] and answers(r)[3] for r in every)
    count['order'] = sum(answers(r)[0] and answers(r)[2] and answers(r)[3] for r in every)
    count['total'] = sum(answers(r)[0] and answers(r)[2] and answers(r)[3] and all((a, b) in r or (b, a) in r for a in THREE for b in THREE) for r in every)
    count['both'] = sum(all(answers(r)) for r in every)
    print(len(every), count)
    assert list(count.values()) == [64, 64, 216, 171, 5, 19, 6, 1]
    assert [answers(w) for w in WISHES] == [(True, True, False, True), (False, True, True, True), (True, False, True, True), (True, True, True, True)]
    print('symmetric and transitive, not reflexive:', sum(answers(r)[1] and answers(r)[3] and not answers(r)[0] for r in every))
    print('two classes:', sum(answers(r)[0] and answers(r)[1] and answers(r)[3] and len(r) == 5 for r in every))
    first = [r for r in every if answers(r)[0] and answers(r)[2] and answers(r)[3] and len(r) == 5]
    low = [r for r in first if any(all((a, b) in r for b in THREE) for a in THREE)]
    print('orders with one below two others that are not comparable:', len(low))
    none = [r for r in every if not any(answers(r))]
    print('four times no:', len(none), sorted(map(sorted, none), key=len)[:3])
    good = sum(all(p.index(a) < p.index(b) for a, b in FIRST) for p in permutations(CLOTHES))
    legs = CLOTHES[:5]
    small = sum(all(p.index(a) < p.index(b) for a, b in FIRST[:4]) for p in permutations(legs))
    print('dressing', good, 'of', 5040, 'legs', small)
    assert good == 21 * small == 336
    sizes = {}
    for p in cuts(4):
        k = tuple(sorted(map(len, p), reverse=True))
        sizes[k] = sizes.get(k, 0) + 1
    assert [len(cuts(n)) for n in range(1, 5)] == [1, 2, 5, 15]
    print('four beans', sizes)
    assert {n * n % 4 for n in range(100)} == {0, 1}
    top = [n for n in range(1, 9) if not any(m % n == 0 for m in range(n + 1, 9))]
    assert top == [5, 6, 7, 8]
    print('ok')
