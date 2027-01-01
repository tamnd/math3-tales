"""The numbers of D11 2.3: lizards in three colours. A box is (red, yellow, blue)."""
START, MORE, SMALL = (13, 15, 17), (14, 15, 17), (4, 5, 7)
OLIVER = ['RB', 'YB', 'RY']  # his three meetings
NAMES = 'RYB'


def meet(box, pair):
    """One lizard of each of the two colours meets, and both take the third colour. None if one of them is not there."""
    after = tuple(n - 1 if c in pair else n + 2 for c, n in zip(NAMES, box, strict=True))
    return after if min(after) >= 0 and all(n for c, n in zip(NAMES, box, strict=True) if c in pair) else None


def walk(box, meetings):
    boxes = [box]
    for pair in meetings:
        boxes.append(meet(boxes[-1], pair))
    return boxes


def rest(box, by=3):
    return tuple(n % by for n in box)


def reach(box):
    """Each box that can come, with the least number of meetings."""
    found, edge = {box: 0}, [box]
    while edge:
        new = []
        for now in edge:
            for pair in ('RY', 'RB', 'YB'):
                after = meet(now, pair)
                if after and after not in found:
                    found[after] = found[now] + 1
                    new.append(after)
        edge = new
    return found


def alike(box):
    """The colours that all lizards can have at the end, with the number of meetings."""
    got, n = reach(box), sum(box)
    return {c: got[end] for c, end in zip(NAMES, ((n, 0, 0), (0, n, 0), (0, 0, n)), strict=True) if end in got}


if __name__ == '__main__':
    assert sum(START) == 45 and walk(START, OLIVER) == [(13, 15, 17), (12, 17, 16), (14, 16, 15), (13, 15, 17)]
    gaps = [(y - r, b - y, b - r) for r, y, b in walk(START, OLIVER)]
    assert gaps == [(2, 2, 4), (5, -1, 4), (2, -1, 1), (2, 2, 4)]
    for box in reach(START):  # the three remainders are always three different ones
        assert sorted(rest(box)) == [0, 1, 2]
    assert [rest(b) for b in walk(START, OLIVER)] == [(1, 0, 2), (0, 2, 1), (2, 1, 0), (1, 0, 2)]
    assert alike(START) == {}
    # even and odd forbid nothing: one box that can come has the same pattern as 45, 0, 0
    assert any(rest(b, 2) == rest((45, 0, 0), 2) for b in reach(START))
    assert rest(meet(START, 'YB'), 2) == (1, 0, 0) == rest((45, 0, 0), 2)
    # one red lizard more
    assert rest(MORE) == (2, 0, 2) and meet(MORE, 'YB') == (16, 14, 16)
    assert walk(MORE, ['YB'] + ['RB'] * 16)[-1] == (0, 46, 0) and alike(MORE) == {'Y': 17}
    # the small box
    assert rest(SMALL) == (1, 2, 1) and walk(SMALL, ['YB'] + ['RB'] * 6)[-1] == (0, 16, 0) and alike(SMALL) == {'Y': 7}
    # all boxes with up to 30 lizards: a colour can win exactly when the two others have the same remainder
    for n in range(1, 31):
        for r in range(n + 1):
            for y in range(n - r + 1):
                box = (r, y, n - r - y)
                a, b, c = rest(box)
                want = {k for k, same in (('R', b == c), ('Y', a == c), ('B', a == b)) if same}
                assert set(alike(box)) == want or max(box) == n and set(alike(box)) >= {NAMES[box.index(n)]}, box
    # one piece of paper, and each time a piece is torn into four
    pieces = {1 + 3 * k for k in range(40)}
    assert 100 in pieces and (100 - 1) // 3 == 33 and 50 not in pieces and 50 % 3 == 2
    # questions
    assert alike((6, 8, 10)) == {} and set(alike((2, 5, 8))) == set('RYB') and alike((10, 11, 15)) == {}
    print('ok')
