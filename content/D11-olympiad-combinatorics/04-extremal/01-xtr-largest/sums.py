"""The numbers of D11 4.1: ten heads round the mast, Oliver's cushions, Edmund's weights, and the two benches of the play."""
from itertools import product

RING = 'FESCMPHOTL'                     # the order on the bench at six o'clock; the letters are in the plan of the chapter
TALL = dict(F=20, E=17, S=11, C=18, M=19, P=16, H=17, O=14, T=15, L=13)   # the height of each head, in cushions
QUARRELS = 'FC FP FH FL ES EH EO ET SO ST SL CM CP CL MP MO MT PH HL OT'.split()


def halfway(h):
    """For a ring of heads: who is exactly halfway between the two neighbours?"""
    n = len(h)
    return [2*h[i] == h[i-1]+h[(i+1) % n] for i in range(n)]


def round_once(h):
    """Oliver goes round once. Whoever sits too low gets as many cushions as the middle allows."""
    h, n = list(h), len(h)
    for i in range(1, n): h[i] = max(h[i], (h[i-1]+h[(i+1) % n]) // 2)
    return h


def quarrels(order):
    return [a+b for a, b in zip(order, order[1:]+order[:1], strict=True) if a+b in QUARRELS or b+a in QUARRELS]


START = [TALL[c] for c in RING]
ROUNDS = [START]
for _ in range(3): ROUNDS.append(round_once(ROUNDS[-1]))
NEED = {c: max(START)-TALL[c] for c in RING}

# the play: six heads on a round bench, and the same six on a straight one
SIX = (4, 2, 5, 5, 8, 7)


def best_bench(h):
    """The straight bench: the heads lie on a stair a, a+d, a+2d ... and nobody can be lowered. The fewest cushions."""
    n, out = len(h), []
    for a, d in product(range(0, 30), range(-5, 6)):
        s = [a+d*i for i in range(n)]
        if all(x >= y for x, y in zip(s, h, strict=True)): out.append((sum(s)-sum(h), s))
    return min(out)


if __name__ == '__main__':
    print(START, [sum(r)-sum(START) for r in ROUNDS], [sum(halfway(r)) for r in ROUNDS])
    for r in ROUNDS: print(r)
    print(NEED, sum(NEED.values()))
    assert sum(NEED.values()) == 40 and NEED['S'] == 9 and all(halfway([20]*10))
    print(quarrels(RING)); assert len(quarrels(RING)) == 6
    print([6*max(SIX)-sum(SIX), best_bench(SIX)]); assert best_bench(SIX) == (8, [4, 5, 6, 7, 8, 9])
