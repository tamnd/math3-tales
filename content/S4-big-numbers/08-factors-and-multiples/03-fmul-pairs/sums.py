"""Each number of tale S4 8.3."""


def dance(n):
    """The pairs of the dance list: ask 1, 2, 3 and so on, and stop at the first number that dances already, or that dances with the mirror."""
    pairs, taken, ask = [], set(), 1
    while ask not in taken:
        if n % ask == 0:
            pairs.append((ask, n // ask))
            taken |= {ask, n // ask}
            if ask * ask == n:
                break
        ask += 1
    return pairs, ask


if __name__ == '__main__':
    for n in range(1, 400):                                                         # the rule of the tale finds all factors of each number
        assert sorted({x for p in dance(n)[0] for x in p}) == [d for d in range(1, n + 1) if n % d == 0]
    assert dance(36)[0] == [(1, 36), (2, 18), (3, 12), (4, 9), (6, 6)] and len({x for p in dance(36)[0] for x in p}) == 9
    assert [n for n in range(1, 10) if 36 % n] == [5, 7, 8] and 5 * 7 == 35 and 5 * 8 == 40 and 6 * 5 == 30 and 6 * 7 == 42
    assert dance(28) == ([(1, 28), (2, 14), (4, 7)], 7) and [n for n in range(1, 7) if 28 % n] == [3, 5, 6]
    assert dance(48) == ([(1, 48), (2, 24), (3, 16), (4, 12), (6, 8)], 8) and [n for n in range(1, 8) if 48 % n] == [5, 7]
    assert 20 // 4 == 5 and (5, 8) in dance(40)[0]
    assert dance(30)[0] == [(1, 30), (2, 15), (3, 10), (5, 6)] and 30 % 4
    assert [n for n in range(1, 31) if any(a == b for a, b in dance(n)[0])] == [1, 4, 9, 16, 25]
    assert 1 + 2 + 3 == 6 and 1 + 2 + 4 + 7 + 14 == 28 and 36 - 6 == 30
    assert sum(d for d in range(1, 12) if 12 % d == 0) == 16
