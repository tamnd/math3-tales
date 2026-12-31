"""The numbers of D1 16.2: the race for two equal numbers, the account of the machine, and the lids."""
from fractions import Fraction as F

PILOT, MACHINE = 4, 12  # looks in one second
BOARD = 20              # steps of Oliver for one tag, one step in a second
RACE = [40, 121, 161, 481, 1000]


def pairs(n):
    return n * (n - 1) // 2


def pilot(n):
    return F(pairs(n), PILOT)


def machine(n):
    return F(pairs(n), MACHINE)


def oliver(n):
    return BOARD * n


def account(n):
    """The steps in the book of instructions of the machine."""
    return 3 * n * n + 5 * n + 7


if __name__ == '__main__':
    assert pairs(6) == 15 and 6 * 6 - 6 == 30
    assert pairs(40) == 780 == (40 * 40 - 40) // 2 == sum(range(1, 40)) and 40 * 40 == 1600
    for n in range(1, 60):
        assert pairs(n) == sum(1 for i in range(n) for j in range(i + 1, n))
    assert [pilot(n) for n in RACE] == [195, 1815, 3220, 28860, 124875]
    assert [round(machine(n)) for n in RACE] == [65, 605, 1073, 9620, 41625] and machine(161) == F(3220, 3)
    assert [oliver(n) for n in RACE] == [800, 2420, 3220, 9620, 20000]
    assert all((pilot(n) > oliver(n)) == (n > 161) and (machine(n) > oliver(n)) == (n > 481) for n in range(1, 3000))
    assert 41625 == 11 * 3600 + 33 * 60 + 45 and 20000 == 5 * 3600 + 33 * 60 + 20 and 124875 == 34 * 3600 + 41 * 60 + 15
    assert machine(100000) > 1000 * oliver(10000) / 10  # far away the gap grows
    assert F(pairs(1000), 1) == 499500
    # the account
    assert account(40) == 5007 and 3 * 1600 == 4800 and 5 * 1000 + 7 == 5007 and account(1000) == 3005007
    assert all(account(n) <= 15 * n * n for n in range(1, 2000)) and account(0) == 7
    assert [(n * n, 5 * n + 7) for n in (6, 7)] == [(36, 37), (49, 42)]
    assert all((account(n) <= 4 * n * n) == (n >= 7) for n in range(0, 2000))
    assert all(3 * n * n <= account(n) for n in range(2000))
    assert [(account(n), 4 * n * n) for n in (1, 2, 6, 7, 10)] == [(15, 4), (29, 16), (145, 144), (189, 196), (357, 400)]
    assert account(1) == 15 and account(2) / 4 == 7.25 and account(100) == 30507
    # no lid C * n holds n * n
    for lid in (10, 20, 30, 1000):
        assert min(n for n in range(1, 2000) if n * n > lid * n) == lid + 1
    # floor and lid for the pairs
    assert all(F(n * n, 4) <= pairs(n) <= F(n * n, 2) for n in range(2, 2000))
    # the upper half of a sum
    assert sum(range(1, 11)) == 55 and len(range(5, 11)) == 6 and 5 * 5 == 25 and 10 * 10 == 100
    for d in range(4):
        for n in range(1, 60):
            whole = sum(k**d for k in range(1, n + 1))
            assert F(n, 2)**(d + 1) <= whole <= n**(d + 1)
    assert sum(k * k for k in range(1, 11)) == 385 and 5**3 == 125
    assert F(10**3, 8) == 125 <= 385 <= 1000
    assert all(F(n**3, 8) <= sum(k * k for k in range(1, n + 1)) <= n**3 for n in range(1, 200))
    print('16.2: all sums agree')
