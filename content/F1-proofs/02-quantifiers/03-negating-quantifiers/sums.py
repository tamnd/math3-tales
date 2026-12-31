"""The bag of keys, the hooks with three keys, the Mondays and the primes of F1 tale 2.3."""
from itertools import product

BAG = 23                                                   # keys that do not turn in the lock for which they were cut
FOUND = 15                                                 # keys found in the street, tried at door 5
MONDAY = [4, 9, 17, 20]                                    # the keys of the bag that were cut on a Monday
HOOKS = [3, 2, 1, 0]                                       # how many of the three keys on the hook turn


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def judge(hook):
    """hook: one truth value for each key. All turn, none turns, at least one does not turn."""
    return all(hook), not any(hook), any(not k for k in hook)


if __name__ == '__main__':
    for hook in product((True, False), repeat=3):
        every, none, one_bad = judge(hook)
        assert one_bad is (not every)                      # the opposite has the other truth value each time
        assert (not (hook[0] and hook[1] and hook[2])) == (not hook[0] or not hook[1] or not hook[2])
        assert (not (hook[0] or hook[1] or hook[2])) == (not hook[0] and not hook[1] and not hook[2])
    rows = [judge((True,) * k + (False,) * (3 - k)) for k in HOOKS]
    assert rows == [(True, False, False), (False, False, True), (False, False, True), (False, True, True)]
    # the bag: one bad key is enough against the sign, and all 15 found keys are needed against "one of them opens door 5"
    assert len(MONDAY) == 4 and max(MONDAY) <= BAG and BAG - 1 == 22 and FOUND - 1 == 14
    # the primes: 2 is the only witness against "each prime is odd", and 9 and 4 are none
    assert [n for n in range(5000) if prime(n) and n % 2 == 0] == [2] and not prime(9) and not prime(4)
    # no largest natural number
    assert all(m + 1 > m for m in range(1000))
    # the questions
    assert [n for n in range(100) if n * n == 2 * n] == [0, 2] and not 0 * 0 > 0
    print('ok')
