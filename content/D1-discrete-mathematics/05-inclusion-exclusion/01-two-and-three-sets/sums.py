"""The numbers of 5.1: the small storm with twelve envelopes, the hundred pigeonholes and the 175 letters."""

# the small storm: which of the envelopes 1 to 12 are wet, torn, or have paw prints
ALL = range(1, 13)
WET, TORN, PAWS = {1, 2, 3, 4, 5, 6, 7}, {5, 6, 7, 8, 9, 10}, {4, 7, 10, 11}

# the wall: every fourth hole is wet, every sixth has lost its door
HOLES = range(1, 101)
FOURTH, SIXTH = {h for h in HOLES if h % 4 == 0}, {h for h in HOLES if h % 6 == 0}

# the report
LETTERS, A, B, C = 175, 102, 88, 50
AB, AC, BC, ABC = 60, 32, 28, 20


def regions():
    """The letters in each of the seven parts of three rings."""
    return dict(a=A - AB - AC + ABC, b=B - AB - BC + ABC, c=C - AC - BC + ABC, ab=AB - ABC, ac=AC - ABC, bc=BC - ABC, abc=ABC)


if __name__ == '__main__':
    assert len(WET) == 7 and len(TORN) == 6 and len(WET & TORN) == 3
    assert len(WET | TORN) == 10 == 7 + 6 - 3 and set(ALL) - WET - TORN == {11, 12}
    assert WET & TORN == {5, 6, 7}
    assert len(PAWS) == 4 and WET & PAWS == {4, 7} and TORN & PAWS == {7, 10} and WET & TORN & PAWS == {7}
    assert 7 + 6 + 4 == 17 and 3 + 2 + 2 == 7 and 17 - 7 == 10 and 17 - 7 + 1 == 11 == len(WET | TORN | PAWS)
    assert set(ALL) - WET - TORN - PAWS == {12}
    # each envelope is counted once: lists, minus pairs of lists, plus all three
    for e in WET | TORN | PAWS:
        on = [e in s for s in (WET, TORN, PAWS)]
        m = sum(on)
        assert m - m * (m - 1) // 2 + (m == 3) == 1
    assert len(FOURTH) == 25 and len(SIXTH) == 16 and sorted(FOURTH & SIXTH) == [12, 24, 36, 48, 60, 72, 84, 96]
    assert len(FOURTH | SIXTH) == 33 == 25 + 16 - 8 and 25 + 16 - 4 == 37 and 100 - 33 == 67
    assert A + B == 190 and 190 - LETTERS == 15 and A + B - AB == 130 and LETTERS - 130 == 45
    assert A + B + C == 240 and AB + AC + BC == 120 and 240 - 120 + ABC == 140 and LETTERS - 140 == 35
    r = regions()
    assert r == dict(a=30, b=20, c=10, ab=40, ac=12, bc=8, abc=20) and sum(r.values()) == 140
    # the questions: the least and the greatest number of letters on both lists, and 1 to 100 without a divisor 2, 3, 5
    assert max(0, A + B - LETTERS) == 15 and min(A, B) == 88
    m = [[k for k in range(1, 31) if k % d == 0] for d in (2, 3, 5)]
    assert [len(x) for x in m] == [15, 10, 6]
    assert [len(set(m[0]) & set(m[1])), len(set(m[0]) & set(m[2])), len(set(m[1]) & set(m[2])), len(set(m[0]) & set(m[1]) & set(m[2]))] == [5, 3, 2, 1]
    assert 15 + 10 + 6 - 5 - 3 - 2 + 1 == 22 == len(set(m[0]) | set(m[1]) | set(m[2]))
    assert 70 + 75 + 80 + 85 == 310  # the note on the pensioners
    print('ok')
