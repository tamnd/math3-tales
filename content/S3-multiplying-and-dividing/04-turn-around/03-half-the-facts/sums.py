"""Each number of S3 4.3."""

if __name__ == '__main__':
    def cloth(n):
        return {(r, c): r * c for r in range(1, n + 1) for c in range(1, n + 1)}

    def crease(n):
        return {(r, c) for r, c in cloth(n) if r == c}

    def pairs(n):
        return {frozenset({(r, c), (c, r)}) for r, c in cloth(n) if r != c}

    big = cloth(10)
    assert len(big) == 10 * 10 == 100
    assert all(big[r, c] == big[c, r] for r, c in big)                             # the corner comes down on equal numbers
    assert big[4, 7] == big[7, 4] == 28 and big[3, 5] == big[5, 3] == 15 and big[6, 9] == big[9, 6] == 54 and big[7, 7] == 49
    assert len(crease(10)) == 10 and len(pairs(10)) == 45 and 100 - 10 == 90 == 45 * 2 and 45 + 10 == 55
    assert 55 - 50 == 5 and 100 - 55 == 45                                         # five more than hoped, forty-five fewer than feared
    assert len(crease(5)) == 5 and len(pairs(5)) == 10 and 25 - 5 == 20 and 10 + 5 == 15
    assert sorted(cloth(5)[place] for place in crease(5)) == [1, 4, 9, 16, 25]
    assert len(crease(3)) == 3 and len(pairs(3)) == 3 and 9 - 3 == 6
    assert sorted(place for place, n in big.items() if n == 36) == [(4, 9), (6, 6), (9, 4)]
    assert [place for place, n in big.items() if n == 49] == [(7, 7)] and big[7, 5] == big[5, 7] == 35
    assert big[3, 4] == big[2, 6] == 12
    new = {frozenset(place) for place in big if not set(place) & {1, 2, 5, 10}}
    assert len(new) == 21                                                          # 15 pairs and 6 on the crease
