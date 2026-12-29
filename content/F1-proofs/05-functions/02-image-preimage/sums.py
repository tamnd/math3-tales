"""The sums of F1 5.2: the Friends, the newspaper people, the hook D9, the letters, the puzzles and the play."""
from itertools import combinations, product

# 312 coats on 61 hooks, as Monday left them: 40 Friends on 23 hooks, 9 newspaper people on 6 hooks, and D9 is the only hook on both lists
f, S, N, k = {}, set(), set(), 0


def hang(hook, friends, news, others):
    global k
    for group, n in ((S, friends), (N, news), (None, others)):
        for _ in range(n):
            f[k] = hook
            if group is not None: group.add(k)
            k += 1


hang('D9', 1, 1, 0)
for i in range(22): hang(f'friends{i}', 2 if i < 17 else 1, 0, 4 if i < 11 else 3)
for i in range(5): hang(f'news{i}', 0, 2 if i < 3 else 1, 1)
hang('black horn', 0, 0, 14)
rest = [f'other{i}' for i in range(61-29)]
for i in range(312-k): f[len(f)] = rest[i % len(rest)]


def im(X): return {f[a] for a in X}
def pre(T): return {a for a in f if f[a] in T}


assert len(f) == 312 and len(im(f)) == 61
assert (len(S), len(im(S)), len(N), len(im(N))) == (40, 23, 9, 6) and not S & N
assert im(S) & im(N) == {'D9'} and len(pre({'D9'})) == 2
assert len(pre(im(S))) == 118 and S < pre(im(S)) and 118-40 == 78
assert im(S & N) == set() < im(S) & im(N)

# the laws, on all functions from 3 things to 3 places
A, B = range(3), range(3)
subs = [set(c) for r in range(4) for c in combinations(range(3), r)]
for v in product(B, repeat=3):
    F = lambda X: {v[a] for a in X}
    P = lambda T: {a for a in A if v[a] in T}
    for X, Y in product(subs, repeat=2):
        assert P(X | Y) == P(X) | P(Y) and P(X & Y) == P(X) & P(Y) and P(set(B)-X) == set(A)-P(X)
        assert F(X | Y) == F(X) | F(Y) and F(X & Y) <= F(X) & F(Y) and X <= P(F(X)) and F(P(X)) <= X
    # the trick of the director is right for all sets exactly if no two things share a place
    assert all(F(X & Y) == F(X) & F(Y) for X, Y in product(subs, repeat=2)) == (len(set(v)) == 3)

# puzzles
g = {1: 'a', 2: 'b', 3: 'a', 4: 'c'}
assert {g[x] for x in (1, 2)} == {'a', 'b'} and {x for x in g if g[x] == 'a'} == {1, 3} and {x for x in g if g[x] == 'd'} == set()
Z = range(-50, 51)
assert {x*x for x in (-2, -1, 0, 1, 2)} == {0, 1, 4} and {x for x in Z if x*x == 4} == {2, -2} and {x for x in Z if x*x == 3} == set()

# the play: six hooks, ten coats, 1 is a Friend
H = [[1, 1], [1, 0], [0, 0], [1, 0, 0], [], [0]]
coats = [(h, w) for h, L in enumerate(H) for w in L]
friends = {i for i, (_, w) in enumerate(coats) if w}


def wrong(place):
    """The smallest number of other people who get a letter, if each Friend gets one."""
    T = {place[i] for i in friends}
    return sum(1 for i, h in enumerate(place) if h in T and i not in friends)


start = [h for h, _ in coats]
assert (len(coats), len(friends), wrong(start)) == (10, 4, 3)
one = [start[:i]+[h]+start[i+1:] for i in range(10) for h in range(6)]
assert min(map(wrong, one)) > 0
assert min(wrong(p[:i]+[h]+p[i+1:]) for p in one for i in range(10) for h in range(6)) == 0
print('F1 5.2: all sums are right')
