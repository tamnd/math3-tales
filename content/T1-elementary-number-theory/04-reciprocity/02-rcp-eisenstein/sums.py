"""T1 4.2: walks with equal steps on a round path in the fog, the strokes of the bell and the muddy shoes."""


def primes(bound):
    return [p for p in range(2, bound) if all(p % d for d in range(2, int(p ** .5) + 1))]


def sign(a, p):
    return 0 if a % p == 0 else 1 if a % p in {x * x % p for x in range(1, p)} else -1


def walks(a, p):
    """One line for each walk k: (k, a*k, strokes, place, distance to the gate, muddy)."""
    h = (p - 1) // 2
    return [(k, a * k, a * k // p, a * k % p, min(a * k % p, p - a * k % p), int(a * k % p > h)) for k in range(1, h + 1)]


def counts(a, p):
    w = walks(a, p)
    return sum(x[2] for x in w), sum(x[5] for x in w)


SEVEN = walks(7, 11)
STEPS = {a: counts(a, 11) for a in (3, 5, 7, 9)}
TWO = walks(2, 11)
SUMS = [(k, r, d, m, r + d + m) for k, _, r, _, d, m in SEVEN]

if __name__ == '__main__':
    assert SEVEN == [(1, 7, 0, 7, 4, 1), (2, 14, 1, 3, 3, 0), (3, 21, 1, 10, 1, 1), (4, 28, 2, 6, 5, 1), (5, 35, 3, 2, 2, 0)]
    assert counts(7, 11) == (7, 3) and STEPS == {3: (2, 2), 5: (4, 2), 7: (7, 3), 9: (10, 2)}
    assert [sign(a, 11) for a in STEPS] == [1, 1, -1, 1]
    assert SUMS == [(1, 0, 4, 1, 5), (2, 1, 3, 0, 4), (3, 1, 1, 1, 3), (4, 2, 5, 1, 8), (5, 3, 2, 0, 5)]
    assert pow(7, 5, 11) == 10 and 4 * 3 * 1 * 5 * 2 == 120
    assert counts(2, 11) == (0, 3) and sign(2, 11) == -1 and [x[3] for x in TWO] == [2, 4, 6, 8, 10]
    assert counts(5, 13) == (5, 3) and [x[2] for x in walks(5, 13)] == [0, 0, 1, 1, 1, 2] and sign(5, 13) == -1
    long = walks(3, 101)
    assert [x[0] for x in long if x[2]] == list(range(34, 51)) and {x[2] for x in long} == {0, 1} and counts(3, 101)[0] == 17 and sign(3, 101) == -1
    assert 3 * 33 == 99 and 3 * 34 == 102 and 3 * 50 == 150
    for p in primes(110)[1:]:
        for a in range(1, 2 * p):
            if a % p:
                t, mud = counts(a, p)
                w = walks(a, p)
                assert sorted(x[4] for x in w) == list(range(1, (p - 1) // 2 + 1)) and sign(a, p) == (-1) ** mud
                if a % 2:
                    assert (t + mud) % 2 == 0 and sign(a, p) == (-1) ** t and all((r + d + m - k) % 2 == 0 for k, _, r, _, d, m in w)
    # the questions at the end: step 9 on 13, step 18 = 7 + 11 on 11, step 3 on 9
    assert counts(9, 13) == (12, 2) and [x[2] for x in walks(9, 13)] == [0, 1, 2, 2, 3, 4] and [x[3] for x in walks(9, 13)] == [9, 5, 1, 10, 6, 2]
    assert counts(18, 11) == (22, 3) and [x[3] for x in walks(18, 11)] == [7, 3, 10, 6, 2] and 22 == 7 + 15
    assert [3 * k % 9 for k in range(1, 5)] == [3, 6, 0, 3]
    print('ok')
