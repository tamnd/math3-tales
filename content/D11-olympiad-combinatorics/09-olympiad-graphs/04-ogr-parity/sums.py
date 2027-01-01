"""The numbers of tale 9.4: seven ropes, six posts, and a walk that gives the numbers."""
from itertools import combinations, permutations
from math import gcd

POSTS = 'ABCDEF'
NET = ['AB', 'BC', 'CD', 'DA', 'BE', 'ED', 'CF']
OLIVER = dict(DA=1, AB=2, CD=3, BC=4, ED=5, BE=6, CF=7)
SWAP = OLIVER | dict(BC=5, ED=4)
WALKS = ['ABCDA', 'BED', 'CF']
TWO = ['FCBADEB', 'CD']


def at(tags, v):
    return sorted(k for r, k in tags.items() if v in r)


def bad(tags):
    """Each post with two or more ropes whose numbers have a common divisor larger than 1, with that divisor."""
    out = {}
    for v in sorted(set(''.join(tags))):
        k = at(tags, v)
        if len(k) > 1 and gcd(*k) > 1:
            out[v] = gcd(*k)
    return out


def walk(net, walks):
    """Numbers in the order of the steps. Each walk goes on as long as there is a free rope, and starts at a post that has a number."""
    free, tags, seen = set(net), {}, {walks[0][0]}
    for w in walks:
        assert w[0] in seen
        for a, b in zip(w, w[1:], strict=False):
            r = a + b if a + b in free else b + a
            free.remove(r)
            tags[r] = len(tags) + 1
            seen.add(b)
        assert not [r for r in free if w[-1] in r]
    assert not free
    return tags


def any_walk(net):
    """The rule of the text for any net in one piece: go on while there is a free rope."""
    free, tags, seen = list(net), {}, [net[0][0]]
    while free:
        here = next(v for v in seen if any(v in r for r in free))
        while (r := next((r for r in free if here in r), None)) is not None:
            free.remove(r)
            tags[r] = len(tags) + 1
            here = r[1] if r[0] == here else r[0]
            seen.append(here)
    return tags


def one_piece(net):
    seen, todo = set(), [net[0][0]]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo += [x for r in net if v in r for x in r]
    return all(r[0] in seen for r in net)


def good_numberings(net):
    return sum(not bad(dict(zip(net, p, strict=True))) for p in permutations(range(1, len(net) + 1)))


LOOSE = ['AB', 'BC', 'CA', 'DE', 'EF', 'FD']

if __name__ == '__main__':
    assert {v: at(OLIVER, v) for v in POSTS} == dict(A=[1, 2], B=[2, 4, 6], C=[3, 4, 7], D=[1, 3, 5], E=[5, 6], F=[7])
    assert bad(OLIVER) == {'B': 2} and bad(SWAP) == {'E': 2} and at(SWAP, 'B') == [2, 5, 6] and at(SWAP, 'E') == [4, 6]
    last = SWAP | dict(BE=7, CF=6)
    assert bad(last) == {} and at(last, 'E') == [4, 7]
    mine = walk(NET, WALKS)
    assert {v: at(mine, v) for v in POSTS} == dict(A=[1, 4], B=[1, 2, 5], C=[2, 3, 7], D=[3, 4, 6], E=[5, 6], F=[7]) and not bad(mine)
    print('numberings of the seven ropes:', good_numberings(NET), 'of 5040 are good')
    # two walks are enough, one is not: four posts have an odd number of ropes
    assert not bad(walk(NET, TWO))
    assert [v for v in POSTS if sum(v in r for r in NET) % 2] == ['B', 'C', 'D', 'F']
    # no numbering of two loose triangles
    assert good_numberings(LOOSE) == 0
    assert bad(dict(AB=1, BC=2, CA=3, DE=4, EF=5, FD=6)) == {'D': 2}
    # the rule on every net in one piece with five posts
    pairs, tried = [a + b for a, b in combinations('ABCDE', 2)], 0
    for m in range(1, 11):
        for net in combinations(pairs, m):
            if one_piece(net):
                tried += 1
                assert not bad(any_walk(net))
    print('nets with up to five posts tried:', tried)
    # question 1: the ring of 9.3; question 2; the loop of four with the numbers in turn
    assert not bad(any_walk([a + b for a in 'ABC' for b in 'DEF']))
    assert all(gcd(k, k + 1) == 1 for k in range(1, 1000))
