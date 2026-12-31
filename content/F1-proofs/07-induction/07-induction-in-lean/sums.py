"""The numbers of tale 7.7. The names are for figs.py; run this file to test all of them. No line of Lean is checked here."""


def sum_to(n):
    """The rule of the clerk: 0 at 0, and at n + 1 the old sum plus n + 1."""
    return 0 if n == 0 else sum_to(n - 1) + n


def slip(n):
    """Oliver's rule: at n + 1 the old sum plus n."""
    return 0 if n == 0 else slip(n - 1) + (n - 1)


GOOD, BAD = [sum_to(n) for n in range(5)], [slip(n) for n in range(5)]

if __name__ == '__main__':
    assert GOOD == [0, 1, 3, 6, 10] and BAD == [0, 0, 1, 3, 6]
    assert sum_to(100) == 5050 and slip(100) == 4950 and 5050 - 4950 == 100
    assert 300 == 5 * 60 and 16 * 60 < 1000 < 17 * 60
    for n in range(200):
        assert 2 * sum_to(n) == n * (n + 1) and 2 * slip(n + 1) == n * (n + 1)
        # the goal of the step, line by line, all of them equal to the right side
        right = (n + 1) * (n + 1 + 1)
        assert right == 2 * sum_to(n + 1) == 2 * (sum_to(n) + (n + 1)) == 2 * sum_to(n) + 2 * (n + 1) == n * (n + 1) + 2 * (n + 1)
    assert 2 * 6 + 2 * 4 == 3 * 4 + 2 * 4 == 20 == 4 * 5
    assert 5 // 2 == 2
    assert [sum(range(1, 2 * n, 2)) for n in range(5)] == [0, 1, 4, 9, 16]
    print('ok')
