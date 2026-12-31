"""The numbers of tale 1.1. The pictures import them. Run: uv run tools/tales.py figs F1/01-01"""


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


def split(n):
    """The first way to write n as a sum of two primes, or None."""
    return next(((p, n - p) for p in range(2, n // 2 + 1) if prime(p) and prime(n - p)), None)


EVENS = {n: split(n) for n in range(4, 27, 2)}
BETWEEN = {90: (2, 45), 91: (7, 13), 92: (2, 46), 93: (3, 31), 94: (2, 47), 95: (5, 19), 96: (2, 48)}
HOLE = {x: x + 1 == 3 for x in (0, 2, 5)}
FIVE = {"en": "This sentence has five words", "vi": "Câu này có năm tiếng"}


def liar():
    """The truth values v that the sentence "this sentence is false" can have: v must be equal to "v is false"."""
    return [v for v in (True, False) if v == (not v)]


if __name__ == "__main__":
    assert prime(7) and not prime(1) and 2 + 2 != 5
    assert [split(n) for n in (4, 6, 8, 10)] == [(2, 2), (3, 3), (3, 5), (3, 7)]
    assert all(EVENS.values()) and len(EVENS) == 12
    assert all(split(n) for n in range(4, 20001, 2))  # a test, and no proof
    assert all(a * b == n and a > 1 and b > 1 for n, (a, b) in BETWEEN.items()) and list(BETWEEN) == list(range(90, 97))
    assert HOLE == {0: False, 2: True, 5: False}
    assert liar() == []
    assert all(len(s.split()) == 5 for s in FIVE.values())
    assert len(str(4 * 10**18)) == 19
    # the question 3 of the tale: both sentences of the pair speak about each other
    assert [(a, b) for a in (True, False) for b in (True, False) if a == b and b == (not a)] == []
