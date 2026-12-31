"""The numbers of D1 11.4: the prices of the eleven cables, two ways to the cheapest net, and all 144 nets as a test."""
from itertools import combinations, combinations_with_replacement

ISLES = 'ABCDEFG'
PRICE = dict(DE=2, BE=3, BD=4, FG=5, CF=6, CG=7, AB=8, EF=9, AD=10, BC=11, CE=12)
START = 'A'


def part(cables, start):
    seen = {start}
    while True:
        more = {v for c in cables if set(c) & seen for v in c} | seen
        if more == seen:
            return ''.join(sorted(seen))
        seen = more


def groups(cables):
    return sorted({part(cables, v) for v in ISLES})


def kruskal(price):
    """The steps (cable, price, taken or not, groups after it)."""
    taken, out = [], []
    for c in sorted(price, key=lambda c: (price[c], c)):
        new = c[1] not in part(taken, c[0])
        taken += [c] * new
        out.append((c, price[c], new, groups(taken)))
    return out


def prim(price, start):
    """The steps (group before it, bridges across the border by price, cable)."""
    inside, out = start, []
    while len(inside) < len(ISLES):
        cut = sorted((c for c in price if len(set(c) & set(inside)) == 1), key=price.get)
        out.append((inside, cut, cut[0]))
        inside = ''.join(sorted(set(inside) | set(cut[0])))
    return out


def nets(price):
    """All nets with their sums, the cheapest first."""
    good = [c for c in combinations(sorted(price), 6) if part(c, 'A') == ISLES]
    return sorted((sum(price[e] for e in c), c) for c in good)


def fewest(pay, coins):
    return next(n for n in range(1, pay + 1) if any(sum(c) == pay for c in combinations_with_replacement(coins, n)))


def flags():
    """How often each island changes its flag, if the smaller group takes the flag of the larger one."""
    flag, changes = {v: v for v in ISLES}, dict.fromkeys(ISLES, 0)
    for (a, b), _, new, _ in STEPS:
        if new:
            one, two = ([v for v in ISLES if flag[v] == flag[w]] for w in (a, b))
            small, large = sorted((one, two), key=len)
            f = flag[large[0]]
            for v in small:
                flag[v] = f
                changes[v] += 1
    return changes


STEPS = kruskal(PRICE)
NET = [c for c, _, new, _ in STEPS if new]
GROWN = prim(PRICE, START)
TWIN = PRICE | {'CG': 6}  # two cables with the same price

if __name__ == '__main__':
    assert fewest(6, (1, 3, 4)) == 2 and 4 + 1 + 1 == 6 == 3 + 3
    assert NET == ['DE', 'BE', 'FG', 'CF', 'AB', 'EF'] and sum(PRICE[c] for c in NET) == 2 + 3 + 5 + 6 + 8 + 9 == 33
    assert [c for c, _, new, _ in STEPS if not new] == ['BD', 'CG', 'AD', 'BC', 'CE']
    assert [g for *_, g in STEPS][:8] == [
        ['A', 'B', 'C', 'DE', 'F', 'G'], ['A', 'BDE', 'C', 'F', 'G'], ['A', 'BDE', 'C', 'F', 'G'], ['A', 'BDE', 'C', 'FG'], ['A', 'BDE', 'CFG'],
        ['A', 'BDE', 'CFG'], ['ABDE', 'CFG'], ['ABCDEFG']]
    assert [(g, c) for g, _, c in GROWN] == [('A', 'AB'), ('AB', 'BE'), ('ABE', 'DE'), ('ABDE', 'EF'), ('ABDEF', 'FG'), ('ABDEFG', 'CF')]
    assert GROWN[0][1] == ['AB', 'AD'] and GROWN[3][1] == ['EF', 'BC', 'CE'] and GROWN[4][1] == ['FG', 'CF', 'BC', 'CE']
    all_nets = nets(PRICE)
    assert len(all_nets) == 144 and all_nets[0] == (33, tuple(sorted(NET))) and all_nets[1][0] == 34 and all_nets[-1][0] == 57
    # the example of the swap: C to E instead of E to F
    dear = [c for c in NET if c != 'EF'] + ['CE']
    assert part(dear, 'A') == ISLES and sum(PRICE[c] for c in dear) == 36 and 36 - 12 + 9 == 33
    # each border: its cheapest bridge is in the cheapest net
    for n in range(1, 7):
        for inside in combinations(ISLES, n):
            cut = [c for c in PRICE if len(set(c) & set(inside)) == 1]
            assert min(cut, key=PRICE.get) in NET and set(cut) & set(NET)
    # equal prices
    twins = nets(TWIN)
    assert [t[0] for t in twins[:3]] == [33, 33, 34] and {c for t in twins[:2] for c in t[1]} == set(NET) | {'CG'}
    # C to B: by the net and by the bridge, in hundreds of metres
    assert PRICE['CF'] + PRICE['EF'] + PRICE['BE'] == 18 and PRICE['BC'] == 11
    assert max(flags().values()) <= 2 and 2 ** 9 <= 1000 < 2 ** 10
    # question 1: with the bridge from Eld to Fyr closed
    closed = nets({c: p for c, p in PRICE.items() if c != 'EF'})
    assert closed[0][0] == 35 and set(closed[0][1]) == set(NET) - {'EF'} | {'BC'} and closed[1][0] > 35
    print('ok', flags())
