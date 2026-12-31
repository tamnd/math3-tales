"""The numbers of D1 13.8: painted bridges, eight rowing teams on a wheel, Oliver's plan that gets stuck, and five teams."""
import runpy
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-vertex-colorings') / 'sums.py'))
SIX = runpy.run_path(str(HERE.with_name('06-nonplanar-graphs') / 'sums.py'))
WANTED = ('FILL', 'LETTER', 'DARK', 'spot', 'chart', 'bucket', 'painter', 'least', 'ring')
FILL, LETTER, DARK, spot, chart, bucket, painter, least, ring = (ONE[k] for k in WANTED)
HOUSES, WELLS, PATHS = (SIX[k] for k in ('HOUSES', 'WELLS', 'PATHS'))

FOUR = {('a', 'b'): 1, ('c', 'd'): 1, ('b', 'c'): 2, ('a', 'd'): 2, ('a', 'c'): 3, ('b', 'd'): 3}
MEADOW = {(h, w): (i + j) % 3 + 1 for i, h in enumerate(HOUSES) for j, w in enumerate(WELLS)}
TEAMS = range(1, 9)
LEFT = [*ring((1, 2, 3)), *ring((4, 5, 6, 7, 8))]  # the races that Oliver has after five full days


def proper(paint):
    """No two bridges of one colour meet at an island."""
    return all(not set(p) & set(q) for (p, k), (q, m) in combinations(paint.items(), 2) if k == m)


def fewest(lines):
    lines = [tuple(p) for p in lines]
    return next(k for k in range(1, len(lines) + 1) if any(proper(dict(zip(lines, c, strict=True))) for c in product(range(k), repeat=len(lines))))


def days(pairs, teams=TEAMS):
    """Split the pairs into days on which each team rows once."""
    if not pairs:
        return []

    def full(rest, chosen):
        if not rest:
            yield chosen
            return
        for b in rest[1:]:
            if (rest[0], b) in pairs:
                yield from full([t for t in rest[1:] if t != b], [*chosen, (rest[0], b)])
    for day in full(list(teams), []):
        more = days(pairs - set(day), teams)
        if more is not None:
            return [day, *more]
    return None


def wheel(n):
    """The plan for an even number n of teams: day r has n against r, and then the pairs straight across."""
    m = n - 1
    return [[(n, r)] + [((r + k - 1) % m + 1, (r - k - 1) % m + 1) for k in range(1, n // 2)] for r in range(1, n)]


if __name__ == '__main__':
    assert proper(FOUR) and proper(MEADOW) and len(MEADOW) == len(PATHS) == 9
    four = list(combinations('abcd', 2))
    assert (least('abcd', four), fewest(four)) == (4, 3)
    for n, k in ((3, 3), (4, 2), (5, 3)):
        assert least(range(n), ring(range(n))) == fewest(ring(range(n))) == k
    star = [('m', i) for i in range(7)]
    assert least(['m', *range(7)], star) == 2 and all('m' in p for p in star)
    assert fewest(PATHS) == 3 and 2 * 7 - 1 == 13
    everything = set(combinations(TEAMS, 2))
    assert len(everything) == 28 == 8 * 7 // 2 and 28 // 4 == 7
    # Oliver: five full days, and what is left are a ring of three and a ring of five
    left = {tuple(sorted(p)) for p in LEFT}
    plan = days(everything - left)
    assert len(plan) == 5 and all(len(d) == 4 for d in plan) and len(left) == 8 and days(left) is None
    print('Oliver', plan)
    for n in (4, 6, 8, 10):
        w = wheel(n)
        assert {tuple(sorted(p)) for d in w for p in d} == set(combinations(range(1, n + 1), 2)) and len(w) == n - 1
        assert all(sorted(t for p in d for t in p) == list(range(1, n + 1)) for d in w)
    for r, d in enumerate(wheel(8), 1):
        print(r, d)
    steps = [sorted(min((a - b) % 7, (b - a) % 7) for a, b in d[1:]) for d in wheel(8)]
    assert steps == [[1, 2, 3]] * 7
    assert [d[1] for d in wheel(8)][:3] == [(2, 7), (3, 1), (4, 2)]
    for n in (6, 8, 10, 12):
        assert sorted(min(k, n - 1 - k) for k in range(2, n - 1, 2)) == list(range(1, n // 2))
    five = list(combinations(range(5), 2))
    assert len(five) == 10 and 5 // 2 == 2 and fewest(five) == 5
    print([d[1:] + [d[0][1]] for d in wheel(6)])
    print('ok')
