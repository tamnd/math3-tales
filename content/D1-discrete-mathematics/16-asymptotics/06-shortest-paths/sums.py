"""The numbers of D1 16.6: the shortest way from the harbour H to each of six islands."""
from itertools import combinations, permutations, product
from math import inf

WAYS = {'HA': 7, 'HB': 3, 'HD': 14, 'AB': 2, 'AC': 4, 'BC': 5, 'CD': 3, 'CE': 5, 'DE': 4, 'DF': 6, 'EF': 2}
PLACES = 'HABCDEF'


def length(ways, a, b):
    return ways.get(a + b, ways.get(b + a, inf))


def rounds(ways, places):
    """For each round: the settled place, its number, and the board after it (number, place before) for the open places."""
    board, before, done, out = {places[0]: 0}, {}, [], []
    while len(done) < len(places):
        u = min((v for v in board if v not in done), key=lambda v: board[v])
        done.append(u)
        for v in places:
            if v not in done and board[u] + length(ways, u, v) < board.get(v, inf):
                board[v], before[v] = board[u] + length(ways, u, v), u
        out.append((u, board[u], {v: (board[v], before[v]) for v in board if v not in done}))
    return out, board, before


def brute(ways, places, v):
    """The shortest of all ways from the first place to v that visit no place twice."""
    best = inf
    others = [p for p in places[1:] if p != v]
    for k in range(len(others) + 1):
        for middle in permutations(others, k):
            row = (places[0], *middle, v)
            best = min(best, sum(length(ways, a, b) for a, b in zip(row, row[1:], strict=False)))
    return best


def joined(edges, places):
    seen = {places[0]}
    while more := {b for e in edges for a, b in (e, e[::-1]) if a in seen} - seen:
        seen |= more
    return len(seen) == len(places)


def cheapest_net(ways, places):
    return min((e for e in combinations(ways, len(places) - 1) if joined(e, places)), key=lambda e: sum(ways[x] for x in e))


STEPS, BOARD, BEFORE = rounds(WAYS, PLACES)
SOUP = {next(e for e in WAYS if set(e) == {v, u}) for v, u in BEFORE.items()}
NET = set(cheapest_net(WAYS, PLACES))

if __name__ == '__main__':
    assert [(u, d) for u, d, _ in STEPS] == [('H', 0), ('B', 3), ('A', 5), ('C', 8), ('D', 11), ('E', 13), ('F', 15)]
    assert [{v: x for v, (x, _) in b.items()} for _, _, b in STEPS] == [
        {'A': 7, 'B': 3, 'D': 14}, {'A': 5, 'D': 14, 'C': 8}, {'D': 14, 'C': 8}, {'D': 11, 'E': 13}, {'E': 13, 'F': 17}, {'F': 15}, {}]
    assert BEFORE == {'A': 'B', 'B': 'H', 'C': 'B', 'D': 'C', 'E': 'C', 'F': 'E'}
    assert all(brute(WAYS, PLACES, v) == BOARD[v] for v in PLACES[1:])
    # many small charts with lengths from 0 to 3, so that ties and zeros are tried too
    names = ['HA', 'HB', 'HC', 'AB', 'AC', 'BC']
    for w in product(range(4), repeat=6):
        ways = dict(zip(names, w, strict=True))
        assert all(brute(ways, 'HABC', v) == rounds(ways, 'HABC')[1][v] for v in 'ABC')
    assert SOUP == {'HB', 'AB', 'BC', 'CD', 'CE', 'EF'} and sum(WAYS[e] for e in SOUP) == 20
    assert NET == {'AB', 'EF', 'HB', 'CD', 'AC', 'DE'} and sum(WAYS[e] for e in NET) == 18 and len(NET & SOUP) == 4
    assert sum(1 for e in combinations(WAYS, 6) if joined(e, PLACES) and sum(WAYS[x] for x in e) == 18) == 1
    net = {e: WAYS[e] for e in NET}
    assert {v: brute(net, PLACES, v) for v in 'ABCDEF'} == {'A': 5, 'B': 3, 'C': 9, 'D': 12, 'E': 16, 'F': 18}
    # one-way tolls: H to A costs 2, H to B costs 3, B to A gives 2 back
    assert min(2, 3 - 2) == 1 < 2
    assert (10**6)**2 == 10**12 and (10**6 + 3 * 10**6) * 20 == 8 * 10**7 and 10**6 < 2**20
    # question 1: the way HA takes 4 instead of 7; question 2: all ways take 1
    s, b, _ = rounds(WAYS | {'HA': 4}, PLACES)
    assert [(u, d) for u, d, _ in s] == [('H', 0), ('B', 3), ('A', 4), ('C', 8), ('D', 11), ('E', 13), ('F', 15)]
    s, b, _ = rounds(WAYS | {'BC': 1}, PLACES)
    assert [(u, d) for u, d, _ in s] == [('H', 0), ('B', 3), ('C', 4), ('A', 5), ('D', 7), ('E', 9), ('F', 11)]
    assert {v: d for v, d in rounds(dict.fromkeys(WAYS, 1), PLACES)[1].items()} == {'H': 0, 'A': 1, 'B': 1, 'D': 1, 'C': 2, 'E': 2, 'F': 2}
    print('16.6: all sums agree')
