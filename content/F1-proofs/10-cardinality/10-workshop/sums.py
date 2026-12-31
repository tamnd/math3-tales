"""The six cards of the drummer, the slips under knife, fork and spoon, the two walks, and the answers to the puzzles, for the workshop of F1 10."""
from itertools import combinations, product

CARDS = ['101101', '110010', '011011', '001001', '100111', '010100']
THINGS = 'KFS'
CHASE = [('KF', 'S', ''), ('KF', 'S', 'FS'), ('KF', 'F', 'FS'), ('', 'F', 'FS')]


def opposite(cards):
    return ''.join('10'[int(c[k])] for k, c in enumerate(cards))


def plate(slips):
    """All things that do not stand on the slip under themselves."""
    return ''.join(x for x, slip in zip(THINGS, slips, strict=True) if x not in slip)


def slants(row, col):
    """From the right above to the left below, like the cat in Tale 10.3."""
    d = row + col
    return d * (d + 1) // 2 + row


def squares(row, col):
    """Down the new column, then along the new row."""
    return col * col + row if row < col else row * row + row + col


if __name__ == '__main__':
    assert opposite(CARDS) == '000101' and opposite(CARDS) not in CARDS
    assert 2 ** 6 - len(set(CARDS)) == 58
    cells = list(product(range(6), repeat=2))
    assert all(len({r for r, _ in seen}) < 6 for seen in combinations(cells[:18], 5))
    assert {c[0] for c in CARDS} == {'0', '1'}  # beat 0 alone settles nothing
    assert [plate(s) for s in CHASE] == ['FS', 'F', '', 'K']
    assert all(plate(s) not in s for s in CHASE)
    clubs = ['', 'K', 'F', 'S', 'KF', 'KS', 'FS', 'KFS']
    assert len(list(product(clubs, repeat=3))) == 512
    assert all(plate(s) not in s for s in product(clubs, repeat=3))
    for walk in (slants, squares):
        assert sorted(walk(r, c) for r in range(60) for c in range(60))[:900] == list(range(900))
    assert [(slants(*p), squares(*p)) for p in ((0, 3), (3, 0), (3, 3), (9, 9))] == [(6, 9), (9, 12), (24, 15), (180, 99)]
    # puzzles
    assert 12 + 5 == 17
    assert slants(2, 5) == 30 and slants(5, 4) == 50
    four = ['1001', '0110', '1100', '0011']
    back = ''.join('10'[int(four[3 - b][b])] for b in range(4))  # card 3 - b decides beat b
    assert back == '1000' and back not in four
    print('ok')
