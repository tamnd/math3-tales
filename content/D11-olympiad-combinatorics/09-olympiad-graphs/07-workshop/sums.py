"""The numbers of the workshop of D11 Chapter 9: fifteen lines, even company, the pack of 52, and the puzzles."""
from itertools import combinations, permutations, product
from random import Random

# the full board of the play, as it stands at the start: its red strings
BOARD = {(1, 2), (1, 4), (1, 6), (2, 4), (3, 4), (3, 5), (4, 5)}
GAME = ({(1, 2), (2, 3), (4, 5), (2, 6)}, {(1, 3), (1, 4), (3, 5), (4, 6)})  # a game after eight lines
LOOP = {(1, 2), (2, 3), (3, 4), (4, 5), (1, 5)}
# the net of the second experiment, five guests and who knows whom
GUESTS = {'A': 'B', 'B': 'ACD', 'C': 'BD', 'D': 'BCE', 'E': 'D'}
LOW = ('LMH', 'LHM', 'MLH', 'MHL', 'HLM', 'HML')  # the orders for 1 to 6 steps
VALUES, SUITS = ('A', *map(str, range(2, 11)), 'J', 'Q', 'K'), '♣♦♥♠'
# puzzle 4: three walks that use each of the 15 lines once
WALKS = ((1, 2, 3, 1, 4, 2, 5, 1, 6, 2), (3, 4, 5, 3, 6, 4), (5, 6))


def same(red, n, gone=()):
    """Triangles of one colour; the strings in `gone` are missing."""
    out = []
    for t in combinations(range(1, n + 1), 3):
        p = list(combinations(t, 2))
        if not any(x in gone for x in p) and sum(x in red for x in p) in (0, 3):
            out.append(t)
    return out


def doubles(pairs):
    """Five nails with a red loop and a blue star; some nails get a double, which hangs like the nail itself."""
    of = {v: v for v in range(1, 6)} | {5 + i + 1: v for i, v in enumerate(pairs)}
    red = {(a, b) for a, b in combinations(sorted(of), 2) if tuple(sorted((of[a], of[b]))) in LOOP}
    gone = {(a, b) for a, b in combinations(sorted(of), 2) if of[a] == of[b]}
    return red, gone, len(of)


def tables(net, steps=None):
    """Two tables so that each guest knows an even number at his own table. The recipe of the second experiment."""
    odd = [v for v in sorted(net) if len(net[v]) % 2]
    if not odd:
        return dict.fromkeys(net, 0)
    v = next((w for w in odd if len(net[w]) > 1), odd[0])
    near = set(net[v])
    small = {u: set(net[u]) - {v} for u in net if u != v}
    for a, b in combinations(sorted(near), 2):
        small[a] ^= {b}
        small[b] ^= {a}
    if steps is not None:
        steps.append((v, {u: ''.join(sorted(w)) for u, w in small.items()}))
    side = tables(small, steps)
    heads = sum(side[u] == 0 for u in near)
    return side | {v: 0 if heads % 2 == 0 else 1}


def even(net, side):
    return all(sum(side[u] == side[v] for u in net[v]) % 2 == 0 for v in net)


def show(hand):
    """The hidden card and the four open ones. A card is (value 0 to 12, suit 0 to 3)."""
    for a, b in permutations(sorted(hand), 2):
        steps = (b[0] - a[0]) % 13
        if a[1] == b[1] and 1 <= steps <= 6:
            rest = sorted(c for c in hand if c not in (a, b))
            return b, (a, *(rest['LMH'.index(x)] for x in LOW[steps - 1]))


def name(open_cards):
    first, *rest = open_cards
    order = ''.join('LMH'[sorted(rest).index(c)] for c in rest)
    return (first[0] + LOW.index(order) + 1) % 13, first[1]


def card(words):
    return VALUES.index(words[:-1]), SUITS.index(words[-1])


def one_each(heaps):
    """A card of each value, one from each heap: the value that heap i gives, or None."""
    owner = {}

    def find(i, seen):
        for v in heaps[i]:
            if v not in seen:
                seen.add(v)
                if v not in owner or find(owner[v], seen):
                    owner[v] = i
                    return True
        return False

    return owner if all(find(i, set()) for i in range(len(heaps))) else None


if __name__ == '__main__':
    # first experiment: 14 lines without a loser, 7 of each colour
    red, gone, n = doubles([1])
    assert n == 6 and gone == {(1, 6)} and len(red) == 7 and 15 - 1 - 7 == 7 and same(red, n, gone) == []
    assert same(red | gone, 6) and same(red, 6)  # the fifteenth line ends it in both colours
    for lines in GAME:
        assert len(lines) == 4 and not any(all(p in lines for p in combinations(t, 2)) for t in combinations(range(1, 7), 3))
    # the play: its first board, and which numbers can occur
    print('play', [sum(v in p for p in BOARD) for v in range(1, 7)], same(BOARD, 6))
    assert len(BOARD) == 7 and len(same(BOARD, 6)) == 4
    pairs, found = list(combinations(range(1, 7), 2)), set()
    for bits in product((0, 1), repeat=15):
        found.add(len(same({p for p, b in zip(pairs, bits, strict=True) if b}, 6)))
    assert found == {*range(2, 14), 16, 20}
    # second experiment: the recipe for the net of the page and for all nets with six guests
    steps = []
    side = tables({v: set(w) for v, w in GUESTS.items()}, steps)
    print('tables', side, steps)
    assert even(GUESTS, side)
    assert steps[0] == ('B', dict(A='CD', C='A', D='AE', E='D')) and side == dict(A=0, E=0, B=1, C=1, D=1)
    assert [sum(side[v] == side[w] for w in steps[0][1][v]) for v in 'ACDE'] == [0, 0, 0, 0]
    assert [sum(side[v] == side[w] for w in GUESTS[v]) for v in 'ABCDE'] == [0, 2, 2, 2, 0]
    for bits in product((0, 1), repeat=15):
        net = {v: set() for v in range(1, 7)}
        for (a, b), x in zip(pairs, bits, strict=True):
            if x:
                net[a].add(b)
                net[b].add(a)
        assert even(net, tables(net))
    # third experiment
    hand = [card(w) for w in ('4♣', 'J♣', '7♦', 'Q♠', '2♥')]
    hidden, four = show(hand)
    assert hidden == card('4♣') and four == tuple(card(w) for w in ('J♣', 'Q♠', '7♦', '2♥'))
    pack, chance = [(v, s) for v in range(13) for s in range(4)], Random(9)
    for _ in range(20000):
        hidden, four = show(chance.sample(pack, 5))
        assert name(four) == hidden
    # puzzles
    for bits in product((0, 1), repeat=15):  # six guests with 1 to 6 hands, and the seventh shakes what is missing
        d = [sum(x for p, x in zip(pairs, bits, strict=True) if v in p) for v in range(1, 7)]
        rest = [v - x for v, x in zip(range(1, 7), d, strict=True)]
        if set(rest) <= {0, 1}:
            assert sum(rest) == 3
    assert 10 - (3 * 2 // 2 + 3 * 1 + 0) == 4
    used = [tuple(sorted(p)) for w in WALKS for p in zip(w, w[1:], strict=False)]
    assert sorted(used) == pairs
    for _ in range(300):
        cards = [v for v in range(13) for _ in range(4)]
        chance.shuffle(cards)
        assert one_each([cards[4 * i:4 * i + 4] for i in range(13)])
    print('puzzle 6', VALUES[name([card(w) for w in ('9♥', '2♠', 'K♦', '5♣')])[0]])
    red, gone, n = doubles([1, 2, 3, 4])
    assert n == 9 and len(gone) == 4 and same(red, n, gone) == []
