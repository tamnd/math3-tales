"""The numbers of F1 8.3. A test of many cases is not a proof. The proof stands in the tale."""
from math import fmod

STONES, CART = 47, 6
SLIPS = [(7, 5), (6, 11), (8, -1)]
RESTS = [STONES - q * CART for q in range(9)]  # what is left after 0, 1, ..., 8 carts


def pairs(a, b, reach=60):
    """All q and r with a = q * b + r and 0 <= r < |b|, for q from -reach to reach."""
    return [(q, a - q * b) for q in range(-reach, reach + 1) if 0 <= a - q * b < abs(b)]


if __name__ == '__main__':
    assert all(q * CART + r == STONES for q, r in SLIPS)
    assert RESTS == [47, 41, 35, 29, 23, 17, 11, 5, -1]
    assert min(r for r in RESTS if r >= 0) == 5
    assert pairs(47, 6) == [(7, 5)] and pairs(-47, 6) == [(-8, 1)] and pairs(6, 47) == [(0, 6)] and pairs(0, 6) == [(0, 0)]
    assert pairs(48, 6) == [(8, 0)] and pairs(-48, 6) == [(-8, 0)] and pairs(100, 6) == [(16, 4)] and pairs(-100, 6) == [(-17, 2)]
    assert pairs(-7, 5) == [(-2, 3)]
    for a in range(-50, 51):
        for b in range(1, 13):
            assert len(pairs(a, b)) == 1 and pairs(a, b)[0] == divmod(a, b)
            assert (a % b == 0) == any(a == b * k for k in range(-50, 51))
            assert (-a) % b == (0 if a % b == 0 else b - a % b)
        assert pairs(a, 0) == [] and len(pairs(a, -6)) == 1
        assert a * a % 3 in (0, 1)
        assert [a % 2 == 0, a % 2 == 1].count(True) == 1
    for k in range(-20, 21):
        assert (3 * k + 1) ** 2 == 3 * (3 * k * k + 2 * k) + 1 and (3 * k + 2) ** 2 == 3 * (3 * k * k + 4 * k + 1) + 1
    assert 47 == 3 * 15 + 2 and 25 == 3 * 8 + 1
    # a debt: pay in full loads until the number is no longer below 0
    paid = [-STONES + q * CART for q in range(9)]
    assert paid[:3] == [-47, -41, -35] and paid[-3:] == [-11, -5, 1] and -8 * CART + 1 == -STONES
    assert 16 == 3 * 5 + 1 and 25 % 2 == 47 % 2 == 1 and -7 * -6 + 5 == STONES
    # C, Java and Go round the quotient toward 0, as fmod does. Python rounds it down.
    assert fmod(-47, 6) == -5 and -47 % 6 == 1 and fmod(-3, 2) == -1 and fmod(-7, 5) == -2
    assert -100 // 7 == -15 and -100 % 7 == 5 and 5 == 0 * 8 + 5
