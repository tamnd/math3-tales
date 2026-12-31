"""The numbers of the workshop of D1 Chapter 12: the three drawings of the play, cards in thirteen heaps, spoons and cups, and the puzzles."""
from functools import cache
from itertools import combinations, permutations
from random import Random

HALL = {'A': [2, 4], 'B': [1, 2, 3], 'C': [2, 4], 'D': [3, 4, 5], 'E': [4]}
KITCHEN = {'A': [2, 4], 'B': [1, 3], 'C': [4], 'D': [2, 5], 'E': [3, 5]}
RING = [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'E'), ('E', 'A')]
SPOONS = {'A': [4, 2, 1, 3], 'B': [2, 1, 3, 4], 'C': [2, 1, 3, 4], 'D': [1, 4, 2, 3]}
CUPS = {1: list('BDCA'), 2: list('ADBC'), 3: list('BADC'), 4: list('CDAB')}
TABLE = [[0, 1, 0, 0], [1, 1, 1, 1], [0, 1, 0, 1], [0, 0, 0, 1]]


def lines(lists):
    return [(p, j) for p, js in lists.items() for j in js]


def pairs(ls):
    """The largest matching, by trying everything."""
    @cache
    def best(i, used):
        if i == len(ls):
            return 0
        a, b = ls[i]
        with_it = 0 if a in used or b in used else 1 + best(i + 1, used | {a, b})
        return max(best(i + 1, used), with_it)
    return best(0, frozenset())


def guards(ls):
    """The smallest vertex cover, by trying everything, and all covers of that size."""
    dots = sorted({v for e in ls for v in e}, key=str)
    for k in range(len(dots) + 1):
        found = [c for c in combinations(dots, k) if all(a in c or b in c for a, b in ls)]
        if found:
            return k, found


def take(heaps):
    """One card from each heap so that all values are there, or None: chains as in the night of the miller."""
    who = {}

    def seat(h, seen):
        for v in heaps[h]:
            if v not in seen:
                seen.add(v)
                if v not in who or seat(who[v], seen):
                    who[v] = h
                    return True
        return False
    return who if all(seat(h, set()) for h in range(len(heaps))) else None


def ask(a, b):
    """The method of Gale and Shapley: everybody in a asks. It gives the plan and the number of questions."""
    at, holds, free, n = dict.fromkeys(a, 0), {}, list(a), 0
    while free:
        p = free.pop(0)
        q = a[p][at[p]]
        at[p] += 1
        n += 1
        old = holds.get(q)
        if old is None or b[q].index(p) < b[q].index(old):
            holds[q], p = p, old
        if p is not None:
            free.append(p)
    return {p: q for q, p in holds.items()}, n


def places(plan):
    """The sum of the places on the lists of the spoons and on those of the cups."""
    return sum(SPOONS[s].index(c) + 1 for s, c in plan.items()), sum(CUPS[c].index(s) + 1 for s, c in plan.items())


def blocks(plan, a=SPOONS, b=CUPS):
    back = {q: p for p, q in plan.items()}
    return [(p, q) for p in a for q in a[p] if a[p].index(q) < a[p].index(plan[p]) and b[q].index(p) < b[q].index(back[q])]


if __name__ == '__main__':
    assert pairs(lines(HALL)) == 4 and guards(lines(HALL))[0] == 4 and {'B', 'D', 2, 4} in map(set, guards(lines(HALL))[1])
    assert {j for p in 'ACE' for j in HALL[p]} == {2, 4}
    assert pairs(lines(KITCHEN)) == 5 == guards(lines(KITCHEN))[0]
    whole = [dict(zip('ABCDE', c, strict=True)) for c in permutations(range(1, 6)) if all(j in KITCHEN[p] for p, j in zip('ABCDE', c, strict=True))]
    assert whole == [{'A': 2, 'B': 1, 'C': 4, 'D': 5, 'E': 3}]
    assert pairs(RING) == 2 and guards(RING)[0] == 3
    # the cards: a thousand deals, four times in a row
    luck = Random(12)
    for _ in range(1000):
        cards = [v for v in range(13) for _ in range(4)]
        luck.shuffle(cards)
        heaps = [cards[4 * h:4 * h + 4] for h in range(13)]
        for _ in range(4):
            who = take(heaps)
            assert who is not None and len(who) == 13
            for v, h in who.items():
                heaps[h].remove(v)
        assert heaps == [[]] * 13
    # spoons and cups: six questions each way, the sums of the places, and three stable plans
    first, asked = ask(SPOONS, CUPS)
    back, asked2 = ask(CUPS, SPOONS)
    second = {s: c for c, s in back.items()}
    assert (first, asked) == ({'A': 4, 'B': 2, 'C': 3, 'D': 1}, 6) and (second, asked2) == ({'A': 2, 'B': 1, 'C': 4, 'D': 3}, 6)
    assert places(first) == (6, 12) and places(second) == (12, 6)
    where = {c: s for s, c in first.items()}
    assert [CUPS[c].index(where[c]) + 1 for c in (1, 2, 3, 4)] == [2, 3, 4, 3]
    stable = [p for c in permutations(CUPS) if not blocks(p := dict(zip(SPOONS, c, strict=True)))]
    assert len(stable) == 3 and first in stable and second in stable
    # puzzles: a board without two corners, the table, twelve people and nine jobs, equal lists, a second trip
    board = [(x, y) for x in range(8) for y in range(8) if (x, y) not in ((0, 0), (7, 7))]
    assert sorted(sum((x + y) % 2 == c for x, y in board) for c in (0, 1)) == [30, 32]
    ones = [(f'r{i}', f'c{j}') for i in range(4) for j in range(4) if TABLE[i][j]]
    assert pairs(ones) == 3 and ('c1', 'c3', 'r1') in guards(ones)[1]
    assert 12 * 3 == 9 * 4
    for n in (3, 4, 5):
        same = {i: list(range(n)) for i in range(n)}
        for _ in range(50):
            other = {j: luck.sample(range(n), n) for j in range(n)}
            assert ask(same, other)[1] == n * (n + 1) // 2
            assert sum(not blocks(dict(enumerate(c)), same, other) for c in permutations(range(n))) == 1
    left = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    assert pairs(left) == 4
    print('ok')
