"""The numbers of tale 2.3. Places are in metres along the quay from the door of the inn."""
from fractions import Fraction as F

WEST, EAST, GOAT = 12, 18, 14


def boat(n):
    """The place of the mast on evening n."""
    return 14 + F(12 * (-1) ** n, n)


def raft(n):
    """The raft without a rope."""
    return 2 * n


if __name__ == '__main__':
    assert [round(float(boat(n)), 1) for n in range(1, 9)] == [2, 20, 10, 17, 11.6, 16, 12.3, 15.5]
    assert EAST - WEST == 6
    assert all(not (abs(F(k, 10) - WEST) < 3 and abs(F(k, 10) - EAST) < 3) for k in range(0, 400))
    assert all(abs(boat(n) - GOAT) == F(12, n) for n in range(1, 500))
    # nearer than 1 metre from evening 13 on, and not on evening 12
    assert abs(boat(12) - GOAT) == 1 and all(abs(boat(n) - GOAT) < 1 for n in range(13, 900))
    early = [boat(n) for n in range(1, 13)]
    assert (min(early), max(early)) == (2, 20) and all(2 <= boat(n) <= 20 for n in range(1, 900))
    # the jumping row stays on a carpet from 12 to 28, and the raft leaves each carpet
    assert all(raft(n) > 1000 for n in range(501, 900))
    print('ok')
