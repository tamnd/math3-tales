"""The towns, the noise and the two stamps of G1 1.2. A space is finite, or it is the road cut into finitely many pieces."""
from itertools import chain, combinations, product


def subsets(xs):
    xs = sorted(xs)
    return [frozenset(c) for c in chain.from_iterable(combinations(xs, k) for k in range(len(xs) + 1))]


def unions(points, tiles):
    """All districts of a finite town with these smallest districts."""
    out = {frozenset()}
    for t in tiles:
        out |= {u | frozenset(t) for u in out}
    return out | {frozenset(points)}


def closure(points, opens, m):
    """All houses without a quiet district."""
    quiet = frozenset().union(*(u for u in opens if not u & m))
    return frozenset(points) - quiet


def interior(points, opens, m):
    return frozenset().union(*(u for u in opens if u <= m))


def boundary(points, opens, m):
    return closure(points, opens, m) - interior(points, opens, m)


SHOP = 'ABCD', unions('ABCD', ('AB', 'CD'))               # the town on the rubber map
KEYS = '01', unions('01', ('1', '01'))                    # the town with the trumpeter
LANE = 'ABCD', unions('ABCD', ('AB', 'B', 'BC', 'D'))     # Margaret's lane, by the smallest district of each house


def is_open(town, m):
    return frozenset(m) in town[1]


def is_closed(town, m):
    return frozenset(town[0]) - frozenset(m) in town[1]


# The road in 14 pieces. A piece is a point or an open interval, and the interval from 4 to 5 has two parts: the fractions and the others.
PIECES = ['left', '0', '01', '1', '12', '2', '23', '3', '34', '4', 'Q', 'R', '5', 'right']
ENDS = {'left': '0', '01': '01', '12': '12', '23': '23', '34': '34', 'right': '5'}


def close(m):
    """The closure on the road: an interval gets its ends. The fractions between 4 and 5 are near each number from 4 to 5, and so are the others."""
    out = set(m)
    for p in m:
        out |= set(ENDS.get(p, ''))
        if p in 'QR':
            out |= {'4', '5', 'Q', 'R'}
    return frozenset(out)


def swap(m):
    return frozenset(PIECES) - m


START = frozenset({'01', '12', '3', 'Q'})                 # 0 to 1 and 1 to 2 without ends, the point 3, the fractions between 4 and 5


def chain7(m):
    """m and the sheets that come from it if one stamps CLOSE, SWAP, CLOSE and so on, seven in all."""
    out = [m]
    for k in range(6):
        out.append(swap(out[-1]) if k % 2 else close(out[-1]))
    return out


FIRST, OTHERS = chain7(START), chain7(swap(START))


def orbit(m, close, swap):
    seen, todo = {m}, [m]
    while todo:
        s = todo.pop()
        for n in (close(s), swap(s)):
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return seen


if __name__ == '__main__':
    # the four cases of the table
    assert is_open(SHOP, 'AB') and is_closed(SHOP, 'AB')
    assert not is_open(SHOP, 'A') and not is_closed(SHOP, 'A')
    assert is_open(KEYS, '1') and not is_closed(KEYS, '1')
    assert is_closed(KEYS, '0') and not is_open(KEYS, '0')
    for town in (SHOP, KEYS, LANE):
        assert all(is_open(town, m) and is_closed(town, m) for m in ('', town[0]))

    # the lane
    points, opens = LANE
    assert len(opens) == 10 and all(u & v in opens and u | v in opens for u in opens for v in opens)
    heard = {h: ''.join(sorted(closure(points, opens, frozenset(h)))) for h in points}
    assert heard == dict(A='A', B='ABC', C='C', D='D')
    assert ''.join(sorted(interior(points, opens, frozenset('B')))) == 'B' and boundary(points, opens, frozenset('B')) == set('AC')
    assert interior(points, opens, frozenset('A')) == frozenset() and boundary(points, opens, frozenset('A')) == set('A')
    assert interior(points, opens, frozenset('AB')) == set('AB') and closure(points, opens, frozenset('AB')) == set('ABC')

    # the four rules, and what lies outside the closure is the interior of the others
    for points, opens in (SHOP, KEYS, LANE):
        cl = lambda m, p=points, o=opens: closure(p, o, m)
        for m in subsets(points):
            assert m <= cl(m) == cl(cl(m)) and all(cl(m | n) == cl(m) | cl(n) for n in subsets(points))
            assert frozenset(points) - cl(m) == interior(points, opens, frozenset(points) - m)
        assert cl(frozenset()) == frozenset()

    # the two stamps: seven sheets from the set, seven from the others, all different, and the next stamp gives sheet 4 again
    assert len(set(FIRST) | set(OTHERS)) == 14 == len(orbit(START, close, swap))
    assert close(FIRST[6]) == FIRST[3] and close(OTHERS[6]) == OTHERS[3]
    assert FIRST[1] == close(START) == {'0', '01', '1', '12', '2', '3', '4', 'Q', 'R', '5'}

    # never more than 14: each town with up to four houses and each set in it
    most = {}
    for n in range(1, 5):
        points = 'ABCD'[:n]
        full, best = frozenset(points), 0
        for below in ([set(s) | {p} for p, s in zip(points, c, strict=True)] for c in product(subsets(points), repeat=n)):
            near = dict(zip(points, below, strict=True))
            if all(near[q] <= near[p] for p in points for q in near[p]):
                shut = lambda m, near=near: frozenset(p for p in near if near[p] & m)
                best = max(best, *(len(orbit(m, shut, lambda m, full=full: full - m)) for m in subsets(points)))
        most[n] = best
    assert most == {1: 2, 2: 4, 3: 6, 4: 8}
    # For all spaces this is the theorem in section 1.2 of the handbook, "Fourteen sets".
    print('the noise of 1.2 obeys the four rules')
