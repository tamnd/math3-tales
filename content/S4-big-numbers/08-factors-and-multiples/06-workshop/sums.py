"""Each number of the workshop of S4 chapter 8."""
from pathlib import Path


def factors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def frames(n):
    return [(a, n // a) for a in factors(n) if a * a <= n]


if __name__ == '__main__':
    assert divmod(20, 6) == (3, 2) and 20 - 6 == 14 and divmod(12, 5) == (2, 2) and divmod(36, 8) == (4, 4)
    assert frames(12) == [(1, 12), (2, 6), (3, 4)] and frames(16) == [(1, 16), (2, 8), (4, 4)] and frames(20) == [(1, 20), (2, 10), (4, 5)]
    assert frames(30) == [(1, 30), (2, 15), (3, 10), (5, 6)] and frames(36) == [(1, 36), (2, 18), (3, 12), (4, 9), (6, 6)]
    for n in (12, 16, 20, 30, 36):                                          # the reason of the play: the next short side is too long
        m = next(k for k in range(1, n) if k * k > n)
        assert all(a < m for a, _ in frames(n)) and m * m > n
    cards = 12, 16, 18, 20, 24, 28, 30, 36, 40, 48
    assert len(cards) == 10 and [n for n in cards if len(factors(n)) % 2] == [16, 36]
    beans = sorted((len(frames(n)) + 1 for n in cards), reverse=True)       # one for each pair and one for the full floor
    assert beans[0] == 6 and sum(beans[:6]) <= 40                           # five cards, and one more when it is a draw
    strip = factors(24)
    assert strip == [1, 2, 3, 4, 6, 8, 12, 24] and [(a, b) for a, b in zip(strip[:4], strip[::-1], strict=False)] == [(1, 24), (2, 12), (3, 8), (4, 6)]
    assert len(factors(36)) == 9 and factors(36)[4] == 6 and factors(12)[-1] == 12 and 9 * 3 == 27
    gap = [n for n in strip if n not in (3, 8)]                              # two partners forgotten: the strip does not notice
    assert all(a * b == 24 for a, b in zip(gap, gap[::-1], strict=True))
    for out in strip:                                                       # one forgotten: it does
        rest = [n for n in strip if n != out]
        assert any(a * b != 24 for a, b in zip(rest, rest[::-1], strict=True))
    assert [n for n in (18, 26, 30, 44, 60) if n % 6] == [26, 44] and 26 - 24 == 44 - 42 == 2
    assert [f for f in frames(20) if f[1] <= 6] == [(4, 5)]
    assert factors(18) == [1, 2, 3, 6, 9, 18]
    assert [n for n in range(1, 200) if len(factors(n)) == 6 and {1, 2, 6, 9} <= set(factors(n)) and factors(n)[3:5] == [6, 9]] == [18]
    assert [n for n in (40, 49, 56, 64, 72) if len(factors(n)) % 2] == [49, 64]
    assert next(n for n in range(1, 100) if n % 8 == 0 == n % 12) == 24 and 24 // 8 == 3 and 24 // 12 == 2
    both = [k for k in factors(16) if 24 % k == 0]
    assert both == [1, 2, 4, 8] and 16 // 8 + 24 // 8 == 5
    assert [n for n in range(1, 50) if n % 2 == n % 3 == n % 5 == 0] == [30]
    assert frames(23) == [(1, 23)] and 5 * 5 > 23
    here = Path(__file__).parent                                            # the list of pairs in the answers
    for lang, word, glass in (('en', 'and', 'the mirror'), ('vi', 'với', 'gương')):
        text = (here / f'{lang}.md').read_text()
        for n in cards:
            assert f'\n- {n}: ' + ', '.join(f'{a} {word} {glass if a == b else b}' for a, b in frames(n)) + '\n' in text
