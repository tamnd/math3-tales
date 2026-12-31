"""The numbers of F1 10.6: clubs, rooms and the club of the sleepless."""
from itertools import combinations, product


def clubs(guests):
    """All clubs of these guests, the small ones first."""
    guests = list(guests)
    return [frozenset(c) for k in range(len(guests) + 1) for c in combinations(guests, k)]


def sleepless(plan):
    """The guests who do not belong to the club in their own room. plan[r] is the club in room r."""
    return frozenset(r for r in range(len(plan)) if r not in plan[r])


GATE = [frozenset({0, 1}), frozenset({0, 2}), frozenset({1})]
RULES = [lambda n: True, lambda n: False, lambda n: n % 2 == 0, lambda n: n % 3 == 0,
         lambda n: n in (2, 3, 5, 7), lambda n: n % 4 < 2, lambda n: n % 3 == 1, lambda n: n == 0]
HOUSE = [frozenset(n for n in range(8) if rule(n)) for rule in RULES]

if __name__ == '__main__':
    assert [len([c for c in clubs(range(3)) if len(c) == k]) for k in range(4)] == [1, 3, 3, 1]
    assert [len(clubs(range(n))) for n in (0, 1, 2, 3, 4, 10)] == [1, 2, 4, 8, 16, 1024]
    # a new guest doubles the clubs
    for n in range(8):
        old = clubs(range(n))
        assert set(clubs(range(n + 1))) == set(old) | {c | {n} for c in old}
    assert sleepless(GATE) == {1, 2} and sleepless(GATE) not in GATE
    # all plans of a small house
    count = 0
    for n in range(4):
        for plan in product(clubs(range(n)), repeat=n):
            assert sleepless(plan) not in plan
            count += n == 3
    assert count == 8 ** 3 == 512
    # room n gets the club of the guests 0 to n: nobody is sleepless, and the club of nobody has no room
    plan = [frozenset(range(n + 1)) for n in range(50)]
    assert sleepless(plan) == frozenset() and frozenset() not in plan
    # each guest has a club alone: all rooms are used, and the other clubs are left over
    plan = [frozenset({n}) for n in range(3)]
    assert len(set(plan)) == 3 and sleepless(plan) == frozenset() and len(set(clubs(range(3))) - set(plan)) == 5
    # the book of the drummer as a plan
    assert [int(k in HOUSE[k]) for k in range(8)] == [1, 0, 1, 1, 0, 1, 0, 0]
    assert sleepless(HOUSE) == {1, 4, 6, 7}
    # two guests, four clubs, sixteen leagues
    assert len(clubs(clubs(range(2)))) == 16 and 2 ** 16 == 65536
    # exercises
    assert sleepless([frozenset({0, 2}), frozenset(), frozenset({2, 3}), frozenset({0, 1, 2})]) == {1, 3}
    assert 2 ** 5 == 32
    plan = [frozenset(range(n)) for n in range(50)]
    assert sleepless(plan) == set(range(50))
    print('ok')
