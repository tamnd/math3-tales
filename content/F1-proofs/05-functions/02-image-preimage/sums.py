"""The hooks of the orchestra and of the chorus (F1 5.2): images, preimages and the way there and back."""
from itertools import chain, combinations, product

HOOK = dict(drum=1, harp=3, trumpet=4, tenor=4, soprano=5, alto=5)
COATS, HOOKS = list(HOOK), [1, 2, 3, 4, 5, 6]
ORCHESTRA, CHORUS = {'drum', 'harp', 'trumpet'}, {'tenor', 'soprano', 'alto'}
WARM, WET = {3, 4}, {4, 5}   # the hooks beside the stove, and the hooks under the pipe


def image(f, s):
    return {f[a] for a in s}


def preimage(f, t):
    return {a for a in f if f[a] in t}


def subsets(things):
    things = list(things)
    return [set(c) for c in chain.from_iterable(combinations(things, r) for r in range(len(things) + 1))]


if __name__ == '__main__':
    assert image(HOOK, ORCHESTRA) == {1, 3, 4} and image(HOOK, CHORUS) == {4, 5}
    assert ORCHESTRA & CHORUS == set() and image(HOOK, ORCHESTRA) & image(HOOK, CHORUS) == {4}
    assert preimage(HOOK, {4}) == {'trumpet', 'tenor'}
    assert preimage(HOOK, WARM) == {'harp', 'trumpet', 'tenor'} and preimage(HOOK, WET) == {'trumpet', 'tenor', 'soprano', 'alto'}
    assert preimage(HOOK, WARM & WET) == preimage(HOOK, WARM) & preimage(HOOK, WET) == {'trumpet', 'tenor'}
    assert preimage(HOOK, WARM | WET) == set(COATS) - {'drum'}
    assert preimage(HOOK, set(HOOKS) - WARM) == {'drum', 'soprano', 'alto'} == set(COATS) - preimage(HOOK, WARM)
    # there and back
    assert preimage(HOOK, image(HOOK, {'trumpet'})) == {'trumpet', 'tenor'} and image(HOOK, preimage(HOOK, {5, 6})) == {5}
    assert preimage(HOOK, image(HOOK, ORCHESTRA)) == ORCHESTRA | {'tenor'}
    assert preimage(HOOK, {2}) == set() == preimage(HOOK, {6})
    # all functions from a set with 3 elements to a set with 3 elements, and all pairs of subsets
    a, b = range(3), range(3)
    for values in product(b, repeat=3):
        f = dict(zip(a, values, strict=True))
        one_to_one = len(set(values)) == 3
        always = True
        for s, u in product(subsets(a), repeat=2):
            assert image(f, s | u) == image(f, s) | image(f, u) and image(f, s & u) <= image(f, s) & image(f, u)
            always &= image(f, s & u) == image(f, s) & image(f, u)
            assert s <= preimage(f, image(f, s))
        assert always == one_to_one
        for t, v in product(subsets(b), repeat=2):
            assert preimage(f, t | v) == preimage(f, t) | preimage(f, v) and preimage(f, t & v) == preimage(f, t) & preimage(f, v)
            assert preimage(f, set(b) - t) == set(a) - preimage(f, t) and image(f, preimage(f, t)) <= t
    # squares
    square = {x: x * x for x in range(-3, 4)}
    assert image(square, {-1}) & image(square, {1}) == {1} and preimage(square, {4}) == {-2, 2} and preimage(square, {-1}) == set()
    heights = [(x / 1000) ** 2 for x in range(-1000, 2001)]
    assert min(heights) == 0 and max(heights) == 4
    # think about it
    word = {w: len(w) for w in ['cat', 'coat', 'hat', 'hook', 'umbrella']}
    assert image(word, {'cat', 'hat', 'coat'}) == {3, 4} and preimage(word, {4}) == {'coat', 'hook'} and preimage(word, {5}) == set()
    print('F1 5.2: the sums are right')
