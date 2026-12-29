"""Every number and every claim of F1 8.2 that a reader can check."""
ROD, ROW, RIGHT = 6, 252, 198
SEEN, HIDDEN = [60, 54, 48, 48], 42                               # the foot row from the old wall to the gate, in fingers


def rods(n): return [d for d in range(1, n+1) if n % d == 0]
def pairs(n): return [(d, n//d) for d in rods(n) if d*d <= n]


if __name__ == '__main__':
    assert rods(60) == [1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60] and len(rods(60)) == 12 and rods(61) == [1, 61] and rods(53) == [1, 53]
    assert divmod(60, 7) == (8, 4) and all(61 % d == 1 for d in (2, 3, 4, 5, 6, 10, 12))
    assert sum(SEEN)+HIDDEN == ROW and [s//ROD for s in SEEN] == [10, 9, 8, 8] and not any(s % ROD for s in [*SEEN, HIDDEN, ROW, RIGHT])
    assert sum(SEEN) == 210 == 6*35 and ROW == 6*42 and HIDDEN == 6*7 and RIGHT == 6*33
    assert divmod(20, 6) == (3, 2) and divmod(22, 6) == (3, 4) and 20+22 == 42 == 6*7 and 2+4 == 6
    assert 4*9 % 6 == 0 and 4 % 6 and 9 % 6
    # puzzles
    assert not [(a, b) for a in range(12) for b in range(6) if 4*a+10*b == 37]
    assert all((5*n+4) % 7 == 0 for n in range(-700, 700) if (2*n+3) % 7 == 0) and (2*2+3, 5*2+4) == (7, 14)
    assert set(rods(60)) & set(rods(61)) == {1}
    # the seven rows of the play: what the rests at the scratches allow for the hidden stone
    for d, whole, seen, want in ((6, 0, (0, 0), {True}), (6, 1, (0, 0), {False}), (6, 0, (1, 0), {False}), (6, 0, (1, 1), {True, False}),
                                 (6, 1, (1, 0), {True, False}), (5, 0, (0, 0, 0), {True}), (2, 0, (1, 1), {True})):
        got = set()
        def walk(k, s, seen=seen, d=d, whole=whole, got=got):
            if k == len(seen):
                got.update((h % d == 0) for h in range(1, 4*d+1) if ((s+h) % d != 0) == bool(whole))
                return
            for a in range(1, 3*d+1):
                if (a % d != 0) == bool(seen[k]): walk(k+1, s+a)
        walk(0, 0)
        assert got == want, (d, whole, seen, got)
