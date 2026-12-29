"""Every number of A1 3.6 that a reader can check. The clockwork has twelve shafts, A to L, in six pairs."""
from itertools import permutations, product


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c, strict=True)) for c in zip(*b, strict=True)] for r in a]


def order(m, names, new):
    """The same table with the names in a new order, down the side and along the top."""
    return [[m[names.index(r)][names.index(c)] for c in new] for r in new]


def parts(m):
    """The sizes of the smallest rooms: who has to do with whom, through any number of steps."""
    n, left, out = len(m), set(range(len(m))), []
    while left:
        room, todo = set(), [min(left)]
        while todo:
            i = todo.pop()
            if i in room: continue
            room.add(i)
            todo += [j for j in range(n) if m[i][j] or m[j][i]]
        left -= room
        out.append(sorted(room))
    return out


def rooms(m):
    """The rooms that one sees in the order as it is: cuts without a number across them."""
    n = len(m)
    cuts = [0, *(k for k in range(1, n) if not any(m[i][j] or m[j][i] for i in range(k) for j in range(k, n))), n]
    return [b-a for a, b in zip(cuts, cuts[1:], strict=False)]


NAMES = 'ABCDEFGHIJKL'
ROOMS = {'AF': [[1, 1], [0, 1]], 'BK': [[3, -1], [0, 2]], 'CH': [[0, -2], [1, 0]], 'DJ': [[0, 1], [1, 0]], 'EL': [[2, 1], [1, 3]], 'GI': [[0, -1], [1, 0]]}
T = [[0]*12 for _ in NAMES]
for pair, m in ROOMS.items():
    for r, c in product((0, 1), (0, 1)): T[NAMES.index(pair[r])][NAMES.index(pair[c])] = m[r][c]

if __name__ == '__main__':
    seen = sum(x != 0 for r in T for x in r)
    assert (seen, 144-seen) == (16, 128)
    assert [''.join(NAMES[i] for i in p) for p in parts(T)] == list(ROOMS) and rooms(T) == [12]
    row_c = [(NAMES[j], x) for j, x in enumerate(T[2]) if x]
    assert row_c == [('H', -2)] and [(NAMES[i], T[i][2]) for i in range(12) if T[i][2]] == [('H', 1)]
    N = order(T, NAMES, ''.join(ROOMS))
    assert rooms(N) == [2]*6
    # which rooms hold a turn: only one of them has the two
    assert [p for p, m in ROOMS.items() if m[0][0] == m[1][1] == 0 and m[0][1] < 0] == ['CH', 'GI']

    # Alice stops at minus two times eight in the third row
    assert T[2][7] == -2 and sum(T[r][c] == 0 for r in range(3) for c in range(12) if (r, c) < (2, 8)) == 27

    # one arrow with twelve numbers, the long way and in six rooms
    v = [[k] for k in range(1, 13)]
    long = [r[0] for r in mul(T, v)]
    assert long == [7, -5, -16, 10, 22, 6, -9, 3, 7, 4, 22, 41]
    for p, m in ROOMS.items():
        i, j = map(NAMES.index, p)
        assert [r[0] for r in mul(m, [v[i], v[j]])] == [long[i], long[j]]
    assert (12*12, 6*4, 12**3, 6*2**3) == (144, 24, 1728, 48)

    # the secret and the puzzles
    M = [[1, 2, 0, 0], [3, 4, 0, 0], [0, 0, 5, 6], [0, 0, 7, 8]]
    assert mul(M, [[1]]*4) == [[3], [7], [11], [15]]
    C = [[1, 2, 5, 0], [3, 4, 0, 0], [0, 0, 1, 1], [0, 0, 0, 1]]
    assert mul(C, [[1], [1], [2], [3]]) == [[13], [7], [5], [3]] and mul([[1, 2], [3, 4]], [[1], [1]]) == [[3], [7]]
    assert mul(mul(C, C), [[1]]*4) == mul(C, mul(C, [[1]]*4))
    A, B, D = [r[:2] for r in C[:2]], [r[2:] for r in C[:2]], [r[2:] for r in C[2:]]
    up = [[x+y for x, y in zip(p, q, strict=True)] for p, q in zip(mul(A, B), mul(B, D), strict=True)]
    assert mul(C, C) == [a+b for a, b in zip(mul(A, A), up, strict=True)]+[[0, 0]+r for r in mul(D, D)]
    assert mul(C, C) == [[7, 10, 10, 5], [15, 22, 15, 0], [0, 0, 1, 2], [0, 0, 0, 1]]

    # the play: the smallest rooms of each job, and that some order shows them
    JOBS = {'four': ('ABCD', 'AC AC2 BD DB'), 'six': ('ABCDEF', 'AE EA BD CF FC'), 'mixed': ('ABCDEF', 'AD DF FA BE EB'),
            'two': ('ABCDEF', 'AC CE EA BD DF'), 'chain': ('ABCDEF', 'AD DB BF FC CE')}
    sizes = {}
    for k, (names, links) in JOBS.items():
        n = len(names)
        m = [[int(i == j) for j in range(n)] for i in range(n)]
        for w in links.split(): m[names.index(w[0])][names.index(w[1])] = 1
        sizes[k] = sorted(map(len, parts(m)))
        assert rooms(m) == [n]
        assert any(sorted(rooms([[m[i][j] for j in p] for i in p])) == sizes[k] for p in permutations(range(n)))
    assert sizes == {'four': [2, 2], 'six': [2, 2, 2], 'mixed': [1, 2, 3], 'two': [3, 3], 'chain': [6]}
    print('3.6 ok')
