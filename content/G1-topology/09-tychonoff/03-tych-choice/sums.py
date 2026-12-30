"""What G1 9.3 says about parcels: the rules that choose, the rugs that name one door, and Kelley's card in small palaces."""
from fractions import Fraction as F
from itertools import chain, combinations, product

RUGS = [(1, 'low'), (1, 'high'), (2, 'dark'), (3, 'chair')]   # each rug names one door and one patch there
LOW, HIGH = F(4, 10), F(6, 10)                                  # the patches at door 1: below 0.4 and above 0.6
MARKS = [F(k, 20) for k in range(21)]                           # some marks of the string behind door 1
ROOMS = {1: MARKS, 2: ['dark', 'burning'], 3: ['chair', 'bed']}
CARD = 'sold out'


def on(rug, address):
    door, patch = rug
    place = address[door - 1]
    return place < LOW if patch == 'low' else place > HIGH if patch == 'high' else place == patch


def bare(rugs):
    return [x for x in product(*ROOMS.values()) if not any(on(r, x) for r in rugs)]


def subsets(points):
    points = list(points)
    return [frozenset(c) for c in chain.from_iterable(combinations(points, n) for n in range(len(points) + 1))]


if __name__ == '__main__':
    missed = bare(RUGS)
    assert (F(1, 2), 'burning', 'bed') in missed and all(LOW <= x[0] <= HIGH and x[1:] == ('burning', 'bed') for x in missed)
    assert bare([*RUGS, (3, 'bed')]) == [] and bare([(3, 'chair'), (3, 'bed')]) == []      # two rugs at one door cover everybody
    # rules that choose: the smallest number of a set of numbers, the middle of a string
    assert [min(s) for s in ({7, 3, 9}, {12}, {5, 4})] == [3, 12, 4] and (F(2, 10) + F(6, 10)) / 2 == F(4, 10)
    # a pair of socks and the card: the sets that leave out finitely many things are all eight sets, so each set is open and closed
    pair = frozenset(['this sock', 'that sock', CARD])
    assert len(subsets(pair)) == 8
    # Kelley with five parcels: any of the sets "a sock at door i" share an address that is made by hand for those doors, with cards elsewhere
    parcels = [('this', 'that')] * 5
    palace = set(product(*[(*p, CARD) for p in parcels]))
    assert (CARD,) * 5 in palace and len(palace) == 3**5
    for doors in subsets(range(5)):
        assert tuple('this' if i in doors else CARD for i in range(5)) in {x for x in palace if all(x[i] != CARD for i in doors)}
    choices = [x for x in palace if CARD not in x]
    assert set(choices) == set(product(*parcels)) and len(choices) == 2**5        # an address without a card is a choice, and back
    # Alexander's lemma is thm:tych-alexander, Kelley's theorem is thm:tych-kelley. The bill is the table of section 9.3 of the handbook
