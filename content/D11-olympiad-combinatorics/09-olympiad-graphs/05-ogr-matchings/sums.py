"""The numbers of tale 9.5: eight cards, a card that nobody shows, and a timetable."""
from itertools import combinations
from math import comb

PACK = range(1, 9)
HAND = (2, 5, 7)
CASES = [(1, 2, 6), (1, 4, 8), (2, 5, 7)]  # the remainders 0, 1, 2
# the lessons of next week: trainer, pupil
LESSONS = {'M': '123', 'B': '124', 'G': '134', 'T': '234'}


def unseen(x, y, pack=PACK):
    return [c for c in pack if c not in (x, y)]


def lay(hand, pack=PACK):
    """What Magnus does: the card that he hides, and the two open cards from left to right."""
    hand = sorted(hand)
    hidden = hand[sum(hand) % 3]
    small, large = (c for c in hand if c != hidden)
    place = unseen(small, large, pack).index(hidden) + 1
    return hidden, (small, large) if place <= 3 else (large, small)


def name(left, right, pack=PACK):
    """What Alice does: the remainder of the two open cards, and the table."""
    table = {0: (3, 6), 1: (2, 5), 2: (1, 4)}
    place = table[(left + right) % 3][left > right]
    return unseen(left, right, pack)[place - 1]


def matching(ropes):
    """A partner for everybody on the left, found by letting people move over."""
    mine = {}

    def find(a, seen):
        for b in ropes[a]:
            if b not in seen:
                seen.add(b)
                if b not in mine or find(mine[b], seen):
                    mine[b] = a
                    return True
        return False
    ok = all([find(a, set()) for a in ropes])
    return {a: b for b, a in mine.items()} if ok else None


def hours():
    left, out = {a: list(b) for a, b in LESSONS.items()}, []
    while any(left.values()):
        m = matching(left)
        out.append(m)
        left = {a: [b for b in left[a] if b != m[a]] for a in left}
    return out


def net(n):
    """Each hand of a pack of n cards, and the ordered pairs that can be laid down from it."""
    return {h: [(a, b) for a in h for b in h if a != b] for h in combinations(range(1, n + 1), 3)}


if __name__ == '__main__':
    hands = list(combinations(PACK, 3))
    assert len(hands) == comb(8, 3) == 56 == 8 * 7 and 56 * 6 == 336 == 8 * 7 * 6
    shown = {}
    for h in hands:
        hidden, pair = lay(h)
        assert pair not in shown and name(*pair) == hidden
        shown[pair] = h
        place = unseen(*pair).index(hidden) + 1
        assert place == hidden - sum(h) % 3 and (place + sum(pair)) % 3 == 0
    assert len(shown) == 56
    assert lay(HAND) == (7, (5, 2)) and unseen(5, 2) == [1, 3, 4, 6, 7, 8]
    assert [lay(h)[0] for h in CASES] == [1, 4, 7] and [sum(h) for h in CASES] == [9, 13, 14]
    assert [unseen(*lay(h)[1]).index(lay(h)[0]) + 1 for h in CASES] == [1, 3, 5]
    # the table of packs
    print([(n, comb(n, 3), n * (n - 1)) for n in range(5, 10)])
    for n in range(4, 9):
        assert matching(net(n)) is not None
    assert matching(net(9)) is None and comb(9, 3) - 9 * 8 == 12
    # each ordered pair lies in six hands
    assert all(sum(p in r for r in net(8).values()) == 6 for p in net(8)[HAND])
    # question 1, question 2
    assert name(4, 8) == 3
    for h in combinations(range(1, 7), 3):
        assert name(*lay(h)[1]) == lay(h)[0]
    # question 3: the hidden card may lie in three places
    assert [n for n in range(3, 40) if 3 * n * (n - 1) >= comb(n, 3)][-1] == 20
    # the timetable
    h = hours()
    assert len(h) == 3 and all(sorted(m) == ['B', 'G', 'M', 'T'] and sorted(m.values()) == list('1234') for m in h)
    assert sorted((a, b) for m in h for a, b in m.items()) == sorted((a, b) for a in LESSONS for b in LESSONS[a])
    print(h)
