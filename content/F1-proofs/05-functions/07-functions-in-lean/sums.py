"""The sums of F1 5.7: the umbrella rule, a hundred tickets, two names for one ticket, and a sentence with two words in the wrong places."""
from itertools import product

TICKETS, TRIED, SHARED = 120, 100, 12


def double(n):
    return 2 * n


def injective(f, domain):
    """No hook is shared: two names with one value are one element."""
    return all(a == b for a, b in product(domain, repeat=2) if f(a) == f(b))


def surjective(f, domain, codomain):
    return all(any(f(a) == b for a in domain) for b in codomain)


def swapped(f, domain, codomain):
    """For each a there is a b with f(a) = b. This holds for each function."""
    return all(any(f(a) == b for b in codomain) for a in domain)


def cut(a, b):
    """The subtraction of Lean on the natural numbers."""
    return max(a - b, 0)


if __name__ == '__main__':
    assert double(7) == 14 and 7 ** 2 == 49 and double(100) == 200 and double(TICKETS) == 240 and cut(2, 5) == 0
    assert len({double(n) for n in range(1, TRIED + 1)}) == TRIED
    assert injective(double, range(300)) and injective(lambda n: 2 * n - 1, range(1, 300))
    assert not any(double(n) == 7 for n in range(300)) and 2 * 4 - 1 == 7
    hooks = range(7)
    assert swapped(double, range(4), hooks) and not surjective(double, range(4), hooks)
    # each pair of functions between small sets: the composite of two injective functions is injective
    for f in product(range(3), repeat=2):
        for g in product(range(4), repeat=3):
            if injective(f.__getitem__, range(2)) and injective(g.__getitem__, range(3)):
                assert injective(lambda a, f=f, g=g: g[f[a]], range(2))
    assert (-3) ** 2 == 3 ** 2 and -3 != 3 and 4 + 1 == 5
    print('F1 5.7: the sums are right')
