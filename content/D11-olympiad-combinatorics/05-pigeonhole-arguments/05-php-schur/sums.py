"""The numbers of D11 5.5. Each number in the text and in the pictures comes from here."""
OLIVER = [[], [], []]  # Oliver puts each tag into the first crate that takes it
LEFT = []
FILLED = [[2, 7, 8, 11, 12, 17], [4, 5, 6, 13, 14, 15], [1, 3, 9, 10, 16]]  # seventeen tags, one mistake
THIRTEEN = [[1, 4, 7, 10, 13], [2, 3, 11, 12], [5, 6, 8, 9]]


def faults(crate):
    """All sums a + b = c with the three tags in one crate. The tag a may be b."""
    return [(a, b, a + b) for a in crate for b in crate if a <= b and a + b in crate]


for n in range(1, 18):
    for c in OLIVER:
        if not faults([*c, n]):
            c.append(n)
            break
    else:
        LEFT.append(n)


def most(crates, twice=True):
    """The largest n for which the tags 1 to n lie in the crates without a fault. All cases.

    Without twice the rule speaks only of sums of two different tags."""
    best = 0
    boxes = [set() for _ in range(crates)]

    def lay(n):
        nonlocal best
        best = max(best, n - 1)
        for k, box in enumerate(boxes):
            if all(n - a not in box or (2 * a == n and not twice) for a in box):
                box.add(n)
                lay(n + 1)
                box.remove(n)
            if not box and k < crates:  # empty crates are alike, one of them is enough
                break

    lay(1)
    return best


def enough(crates):
    """The number of tags for which the way of the tale works."""
    return 2 if crates == 1 else crates * enough(crates - 1) + 1


def rounds(crates):
    """The tags of the first crate, the differences in the second one, those in the third one, the last difference."""
    a, b, c = crates
    one = [x - a[0] for x in a[1:]]
    two = [x for x in one if x in b]
    three = [x - two[0] for x in two[1:]]
    return one, two, three, three[1] - three[0]


if __name__ == '__main__':
    assert OLIVER == [[1, 3, 5, 7, 9, 11, 13, 15, 17], [2, 6, 10, 14], [4, 12]] and LEFT == [8, 16]
    assert 1 + 7 == 2 + 6 == 4 + 4 == 8 and 1 + 15 == 6 + 10 == 4 + 12 == 16
    assert 3**17 == 129140163 and 4 < 3**17 / (365.25 * 24 * 3600) < 4.1
    assert sorted(sum(FILLED, [])) == list(range(1, 18))
    assert [faults(c) for c in FILLED] == [[], [], [(1, 9, 10)]]
    one, two, three, last = rounds(FILLED)
    assert one == [5, 6, 9, 10, 15] and two == [5, 6, 15] and three == [1, 10] and last == 9
    assert [x for x in one if x in FILLED[2]] == [9, 10] and all(x in FILLED[2] for x in three)
    assert 8 - 7 == 1 and 17 - 7 == 10 and 17 - 8 == 9 and 15 - 6 == 9
    assert [faults(c) for c in THIRTEEN] == [[], [], []] and sorted(sum(THIRTEEN, [])) == list(range(1, 14))
    assert all(faults([*c, 14]) for c in THIRTEEN) and not faults([14, 15, 16, 17])
    assert [most(k) for k in (1, 2, 3)] == [1, 4, 13]
    assert most(3, twice=False) == 23
    # in the weaker rule the second round can lose two differences, 2d and 2d + s
    s, d = 2, 5
    assert 2 * d - d == d and (2 * d + s) - d == d + s and d + s + (d + s) == s + (2 * d + s)
    assert [enough(k) for k in (1, 2, 3, 4, 5, 6)] == [2, 5, 16, 65, 326, 1957] and 16 == 3 * 5 + 1 and 5 == 2 * 2 + 1
    print('ok')
