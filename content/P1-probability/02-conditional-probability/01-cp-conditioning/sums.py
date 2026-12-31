"""The numbers of P1 2.1: 100 cabs with a colour, a lamp and a bell, a list of suspects, and two tokens from a bag."""
from fractions import Fraction as F
from itertools import permutations

# (colour, lamp, bell) -> how many cabs
CABS = {('yellow', 'round', True): 3, ('yellow', 'round', False): 3, ('yellow', 'square', True): 2, ('yellow', 'square', False): 2,
        ('blue', 'round', True): 9, ('blue', 'round', False): 15, ('blue', 'square', True): 16, ('blue', 'square', False): 50}
BUN = {'cat': F(1, 2), 'doorman': F(1, 4), 'clerk': F(1, 8), 'oliver': F(1, 8)}
BAG = 'rrrbb'
FLEET = [kind for kind, n in CABS.items() for _ in range(n)]


def count(*tests):
    return sum(all(t(c) for t in tests) for c in FLEET)


def yellow(c):
    return c[0] == 'yellow'


def round_lamp(c):
    return c[1] == 'round'


def bell(c):
    return c[2]


def given(weights, stay):
    """Cross out all others and divide by the sum of what stays."""
    total = sum(weights[k] for k in stay)
    return {k: weights[k] / total for k in stay}


AFTER = given(BUN, ['doorman', 'clerk', 'oliver'])
PAIRS = list(permutations(range(5), 2))

if __name__ == '__main__':
    assert len(FLEET) == 100 and count(yellow) == 10 and count(round_lamp) == 30 and count(bell) == 30
    assert count(yellow, round_lamp) == 6 and count(round_lamp) - 6 == 24 and 10 - 6 == 4 and 90 - 24 == 66
    assert F(6, 100) / F(30, 100) == F(6, 30) == F(1, 5) and F(24, 30) == F(4, 5) == 1 - F(1, 5)
    # the same by the rule for weights, cab by cab
    weights = given({i: F(1, 100) for i in range(100)}, [i for i, c in enumerate(FLEET) if round_lamp(c)])
    assert set(weights.values()) == {F(1, 30)} and sum(w for i, w in weights.items() if yellow(FLEET[i])) == F(1, 5)
    # the poster: the other direction
    assert F(count(yellow, round_lamp), count(yellow)) == F(6, 10)
    # lamp and bell in both orders
    assert count(yellow, bell) == 5 and F(5, 30) == F(1, 6)
    assert count(round_lamp, bell) == 12 and count(yellow, round_lamp, bell) == 3 and F(3, 12) == F(1, 4)
    # the bun
    assert sum(BUN.values()) == 1 and AFTER == {'doorman': F(1, 2), 'clerk': F(1, 4), 'oliver': F(1, 4)}
    assert AFTER['doorman'] / AFTER['oliver'] == BUN['doorman'] / BUN['oliver'] == 2 and AFTER['oliver'] == 2 * BUN['oliver']
    # the bag: 20 pairs
    second = [p for p in PAIRS if BAG[p[1]] == 'r']
    both = [p for p in second if BAG[p[0]] == 'r']
    assert len(PAIRS) == 20 and len(second) == 12 and len(both) == 6 and F(6, 12) == F(1, 2) == F(2, 4)
    assert F(sum(BAG[p[0]] == 'r' for p in PAIRS), 20) == F(3, 5) == F(12, 20)
    # think about it: a square lamp, and a condition that contains the event
    assert F(4, 70) == F(2, 35) and round(4 / 70, 3) == .057 and F(4, 70) < F(1, 10)
