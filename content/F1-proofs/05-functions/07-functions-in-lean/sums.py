"""Every number of F1 5.7, checked."""
from datetime import datetime, timedelta

N = range(1, 313)


def coat(n): return 2*n
def umbrella(n): return 2*n-1


# the first idea: coat n, umbrella n + 312, and the way between the two hooks is 312 hooks for each guest
assert sorted([n for n in N]+[n+312 for n in N]) == list(range(1, 625)) and 40+312 == 352
# neighbours: every hook from 1 to 624 exactly once
assert sorted([coat(n) for n in N]+[umbrella(n) for n in N]) == list(range(1, 625))
assert (coat(312), umbrella(312), coat(1), umbrella(1)) == (624, 623, 2, 1)
# from the front the first coat already finds hook 2 taken; from the end there is always a free hook
hooks = {h: h for h in N}
assert coat(1) in hooks
for n in reversed(N):
    assert coat(n) not in hooks
    hooks[coat(n)] = hooks.pop(n)
assert hooks == {coat(n): n for n in N}
# it is Fovenna's rule: right 2k, left 2k - 1
assert all((coat(k), umbrella(k)) == (2*k, 2*k-1) for k in N)
# hook 88: guest 44, and on the old rails that was B20, seat B right 10
assert coat(44) == 88 and umbrella(44) == 87 and divmod(44-1, 24) == (1, 19) and 20//2 == 10
# all pairs of tickets, one every second from ten past six
pairs = 312*311//2
assert pairs == 48516
end = datetime(2026, 1, 3, 18, 10)+timedelta(seconds=pairs)
assert (end.day, end.hour, end.minute) == (4, 7, 38)
# the eighth ticket and the ninetieth: a quarter to seven or so
assert datetime(2026, 1, 3, 18, 10)+timedelta(seconds=sum(312-i for i in range(1, 8))+90-8) == datetime(2026, 1, 3, 18, 47, 18)
# natural subtraction: guest 0 would get one hook for both
sub = lambda a, b: max(a-b, 0)  # noqa: E731
assert sub(2*0, 1) == 0 == 2*0 and all(2*a != sub(2*b, 1) for a in range(200) for b in range(1, 200))
assert any(2*a == sub(2*b, 1) for a in range(5) for b in range(5))

# puzzles
p1 = [7*n for n in N]
assert len(set(p1)) == 312
f2 = {n: (n-4)**2 for n in range(1, 13)}
assert f2[3] == f2[5] == 1 and f2[1] == f2[7] == 9
# puzzle 3: 13 - n is its own way back; two rules one after the other stay injective
f3 = {n: 13-n for n in range(1, 13)}
assert all(f3[f3[n]] == n for n in f3)
assert len({coat(f3[n]) for n in f3}) == 12

# the play: 12 guests, four rules
G = range(1, 13)
RULES = [lambda n: 2*n, lambda n: abs(n-5)+1, lambda n: n+1 if n % 2 else n-1, lambda n: n*n % 13]
assert [RULES[0](n) for n in G] == [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
assert [RULES[1](n) for n in G] == [5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8]
assert [RULES[2](n) for n in G] == [2, 1, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11]
assert [RULES[3](n) for n in G] == [1, 4, 9, 3, 12, 10, 10, 12, 3, 9, 4, 1]
assert [len({r(n) for n in G}) == 12 for r in RULES] == [True, False, True, False]
assert all(RULES[2](RULES[2](n)) == n for n in G) and all(RULES[3](n) == RULES[3](13-n) for n in G)
assert 12*11//2 == 66
print('F1 5.7: all sums are right')
