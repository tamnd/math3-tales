"""Checks each number of P1 2.1: the 72 cards, the ring, the washing shed, the dice, the cards and the notes."""
from fractions import Fraction as F
from itertools import permutations, product

# one card is (colour, lamp, place); the register of the cab hall
CABS = ([('yellow', 'round', 'out')] * 5 + [('yellow', 'round', 'shed')] * 4 + [('yellow', 'square', 'out')] * 15
        + [('blue', 'round', 'out')] * 25 + [('blue', 'round', 'shed')] * 2 + [('blue', 'square', 'out')] * 15 + [('blue', 'square', 'shed')] * 6)


def left(*facts, among=CABS):
    return [c for c in among if all(f in c for f in facts)]


def sure(what, *facts):
    """The chance of what among the cards that are left."""
    return F(len(left(what, *facts)), len(left(*facts)))


if __name__ == '__main__':
    assert (len(CABS), len(left('yellow')), len(left('blue'))) == (72, 24, 48)
    # the ring
    assert (len(left('round')), len(left('yellow', 'round')), len(left('blue', 'round'))) == (36, 9, 27)
    assert sure('yellow') == F(1, 3) and sure('yellow', 'round') == F(1, 4)
    assert F(9, 72) == F(1, 8) and F(27, 72) == F(3, 8) and F(1, 8) + F(3, 8) == F(1, 2)
    assert F(9, 72) / F(36, 72) == F(1, 4) and F(1, 36) == 2 * F(1, 72)
    # the wrong question
    assert sure('round', 'yellow') == F(9, 24) == F(3, 8) > F(1, 3)
    # the shed, in both orders
    assert (len(left('shed')), len(left('yellow', 'shed')), len(left('blue', 'shed'))) == (12, 4, 8)
    assert len(left('yellow', 'round', 'shed')) == 4 and len(left('blue', 'round', 'shed')) == 2 and len(left('blue', 'square', 'shed')) == 6
    assert (len(left('round', 'out')), len(left('yellow', 'round', 'out')), len(left('blue', 'round', 'out'))) == (30, 5, 25)
    assert (len(left('out')), len(left('yellow', 'out')), len(left('blue', 'out'))) == (60, 20, 40) and sure('yellow', 'out') == F(1, 3)
    assert sure('yellow', 'round', 'out') == F(1, 6) == len(left('yellow', among=left('round', among=left('out')))) / F(30)
    # at home: a pack of 52 cards with 12 faces, 4 of them kings
    pack = list(product(range(1, 14), 'shdc')); face = [c for c in pack if c[0] > 10]; king = [c for c in pack if c[0] == 13]
    assert (len(face), len(king), F(len(king), len(face))) == (12, 4, F(1, 3)) and all(k in face for k in king)
    red = [c for c in pack if c[1] in 'hd']
    assert F(len([k for k in king if k in red]), len(red)) == F(len(king), 52) == F(1, 13)
    # puzzles
    dice = list(product(range(1, 7), repeat=2)); ten = [d for d in dice if sum(d) >= 10]
    assert len(ten) == 6 and F(sum(d[0] == 6 for d in ten), 6) == F(1, 2)
    fish = list(permutations('SSSFF'))
    first = [p for p in fish if p[0] == 'S']
    assert F(sum(p[1] == 'S' for p in first), len(first)) == F(1, 2) and F(sum(p[1] == 'S' for p in fish), len(fish)) == F(3, 5)
    assert sure('yellow', 'round', 'shed') == F(2, 3) and sure('round', 'yellow', 'shed') == 1 and not left('yellow', 'square', 'shed')
    # the play: the share of yellow for each pair of facts
    assert {(a, b): sure('yellow', *(x for x in (a, b) if x)) for a in ('round', 'square', '') for b in ('out', 'shed', '')} == {
        ('round', 'out'): F(1, 6), ('round', 'shed'): F(2, 3), ('round', ''): F(1, 4), ('square', 'out'): F(1, 2), ('square', 'shed'): 0,
        ('square', ''): F(5, 12), ('', 'out'): F(1, 3), ('', 'shed'): F(1, 3), ('', ''): F(1, 3)}
    print('P1 2.1: all numbers agree')
