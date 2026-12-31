"""Two rules one after the other (F1 5.3): the hooks of the long rail, the wrong order, the brackets and the way back."""
from itertools import product

TICKETS = range(1, 121)      # 120 tickets, 240 hooks on the long rail
HOOKS = range(1, 241)
OWNER = dict(doctor='black', baker='green', painter='striped')   # guest -> coat
PLACE = dict(black=5, green=2, striped=4)                        # coat -> hook on the short rail


def double(n):
    return 2 * n


def less(n):
    return n - 1


def after(g, f):
    """g after f: first f, then g."""
    return lambda x: g(f(x))


coat_hook, wrong_hook, umbrella_hook = after(less, double), after(double, less), double

if __name__ == '__main__':
    both = after(PLACE.get, OWNER.get)
    assert [both(p) for p in ('doctor', 'baker', 'painter')] == [5, 2, 4]
    # the right order and the wrong order
    assert [coat_hook(n) for n in range(1, 5)] == [1, 3, 5, 7] and [umbrella_hook(n) for n in range(1, 5)] == [2, 4, 6, 8]
    assert [wrong_hook(n) for n in range(1, 5)] == [0, 2, 4, 6]
    assert sorted([coat_hook(n) for n in TICKETS] + [umbrella_hook(n) for n in TICKETS]) == list(HOOKS)
    assert all(coat_hook(n) == 2 * n - 1 and wrong_hook(n) == 2 * n - 2 for n in TICKETS)
    assert all(wrong_hook(n) == umbrella_hook(n - 1) for n in TICKETS if n > 1) and wrong_hook(1) not in HOOKS
    # some rules can change places
    assert all(after(lambda x: x + 3, lambda x: x + 2)(n) == after(lambda x: x + 2, lambda x: x + 3)(n) == n + 5 for n in range(100))
    # the brackets: all triples of functions on a set with two elements
    rules = [dict(zip((0, 1), v, strict=True)).get for v in product((0, 1), repeat=2)]
    for f, g, h in product(rules, repeat=3):
        assert all(after(h, after(g, f))(x) == after(after(h, g), f)(x) for x in (0, 1))
    ticket = dict(doctor=1, baker=3, painter=4).get
    assert after(coat_hook, ticket)('baker') == after(less, after(double, ticket))('baker') == 5
    # the way back for the hooks 5, 6, 7
    before = {m for m in range(1, 300) if less(m) in {5, 6, 7}}
    assert before == {6, 7, 8} and {n for n in TICKETS if double(n) in before} == {3, 4} == {n for n in TICKETS if coat_hook(n) in {5, 6, 7}}
    # prices, x squared plus one, and think about it
    off, voucher = (lambda p: p * 80 / 100), (lambda p: p - 10)
    assert after(voucher, off)(100) == 70 and after(off, voucher)(100) == 72
    assert (3 * 1 + 2, 3 * (1 + 2)) == (5, 9) and (3 * 4 + 2, 3 * (4 + 2)) == (14, 18)
    assert all((3 * (x + 2)) - (3 * x + 2) == 4 for x in range(100))
    print('F1 5.3: the sums are right')
