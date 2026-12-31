"""The numbers of D1 11.3: eleven bridges, the nets inside them, and the change of one cable."""
from itertools import combinations, product

ISLES = 'ABCDEFG'
BRIDGES = ['AB', 'AD', 'BC', 'BD', 'BE', 'CE', 'CF', 'CG', 'DE', 'EF', 'FG']
NET = ['AB', 'BE', 'DE', 'EF', 'CF', 'FG']
DROPPED = ['AD', 'BC', 'BD', 'CG', 'FG']  # the five of Oliver
RINGS = [('ABD', 'AD'), ('BDE', 'BD'), ('CEF', 'CE'), ('CFG', 'CG'), ('BCFE', 'BC')]  # a ring that is there, and the cable that goes
SMALL = ['AB', 'AD', 'BD', 'BE', 'DE']  # the bridges between A, B, D and E


def part(cables, start='F'):
    """The islands that hang together with start."""
    seen = {start}
    while True:
        more = {v for c in cables if set(c) & seen for v in c} | seen
        if more == seen:
            return ''.join(sorted(seen))
        seen = more


def is_net(isles, cables):
    return len(cables) == len(isles) - 1 and part(cables, isles[0]) == isles


def nets(isles, bridges):
    return [c for c in combinations(bridges, len(isles) - 1) if is_net(isles, c)]


def wide(start='F'):
    """The nearest islands first, by the order of the alphabet."""
    todo, seen, out = [start], {start}, []
    while todo:
        v = todo.pop(0)
        for w in ISLES:
            c = ''.join(sorted(v + w))
            if c in BRIDGES and w not in seen:
                seen.add(w)
                todo.append(w)
                out.append(c)
    return out


def deep(v='F', seen=None):
    """As far as it goes, and back only when nothing new is left."""
    seen = seen if seen is not None else {v}
    out = []
    for w in ISLES:
        c = ''.join(sorted(v + w))
        if c in BRIDGES and w not in seen:
            seen.add(w)
            out += [c, *deep(w, seen)]
    return out


def around(ring):
    return [''.join(sorted(ring[i - 1] + ring[i])) for i in range(len(ring))]


WIDE, DEEP = wide(), deep()
ACROSS = [c for c in BRIDGES if len(set(c) & set('AB')) == 1]  # the bridges between A, B and the others
TEN = list(combinations(SMALL, 3))

if __name__ == '__main__':
    assert len(BRIDGES) == 11 and 11 - 6 == 5
    left = [c for c in BRIDGES if c not in DROPPED]
    assert len(left) == 6 and part(left) == 'ABCDEF' and all(c in left for c in around('CEF'))
    now = list(BRIDGES)
    for ring, cable in RINGS:
        assert all(c in now for c in around(ring)) and cable in around(ring)
        now.remove(cable)
        assert part(now) == ISLES
    assert sorted(now) == sorted(NET) and is_net(ISLES, NET)
    assert WIDE == ['CF', 'EF', 'FG', 'BC', 'DE', 'AB'] and DEEP == ['CF', 'BC', 'AB', 'AD', 'DE', 'CG']
    assert is_net(ISLES, WIDE) and is_net(ISLES, DEEP)
    assert ACROSS == ['AD', 'BC', 'BD', 'BE'] and part([c for c in NET if c != 'BE'], 'A') == 'AB'
    assert all(is_net(ISLES, [c for c in NET if c != 'BE'] + [e]) == (e in ACROSS) for e in BRIDGES if e not in NET or e == 'BE')
    assert [f for f in NET if is_net(ISLES, [c for c in NET + ['AD'] if c != f])] == ['AB', 'BE', 'DE']
    # every net and every bridge outside it: the cables that can go are exactly those of the one ring
    for net in nets(ISLES, BRIDGES):
        for e in set(BRIDGES) - set(net):
            can = [f for f in (*net, e) if is_net(ISLES, [c for c in (*net, e) if c != f])]
            assert len(can) >= 3 and all(sum(v in c for c in can) in (0, 2) for v in ISLES)
    assert len(TEN) == 10 and len(nets('ABDE', SMALL)) == 8
    assert [c for c in TEN if not is_net('ABDE', c)] == [('AB', 'AD', 'BD'), ('BD', 'BE', 'DE')]
    for n in range(3, 8):
        assert len(nets(ISLES[:n], [''.join(sorted(ISLES[i] + ISLES[(i + 1) % n])) for i in range(n)])) == n
    assert len(nets('ABCDE', ['AB', 'AD', 'BD', 'BC', 'BE', 'CE'])) == 9 == len(list(product(range(3), range(3))))
    good = len(nets(ISLES, BRIDGES))
    choices = len(list(combinations(BRIDGES, 5)))
    assert choices == 462 and choices - good == 318 and 318 > 462 / 2
    assert 14 - 10 + 1 == 5
    print('ok')
