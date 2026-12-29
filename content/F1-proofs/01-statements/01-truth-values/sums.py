"""The numbers of F1 1.1: the box, the liar, Goldbach's sums and the sentences that count their own letters."""
WHITE, BLACK = True, False


def settle(sentence, start=BLACK, most=20):
    """Drop a paper into a drawer. sentence(drawer) says where it belongs when it lies in that drawer. Returns the way it goes."""
    way = [start]
    while len(way) < most:
        there = sentence(way[-1])
        if there == way[-1]: return way
        way.append(there)
    return way


assert settle(lambda d: 2+2 == 5) == [BLACK]
assert settle(lambda d: len('This sentence has five words'.split()) == 5, WHITE) == [WHITE]
assert len('Câu này có năm tiếng'.split()) == 5

# "This sentence is false": in the white drawer it belongs into the black one, and the other way round
liar = settle(lambda d: not d)
assert len(liar) == 20 and all(a != b for a, b in zip(liar, liar[1:], strict=False))
assert not any(d == (not d) for d in (WHITE, BLACK))

# "This sentence is true": it can stay in each of the two drawers
assert [d for d in (WHITE, BLACK) if settle(lambda x: x, d) == [d]] == [WHITE, BLACK]

# the paper with two sides, front: "the back is true", back: "the front is false"
assert [(f, b) for f in (WHITE, BLACK) for b in (WHITE, BLACK) if f == b and b == (not f)] == []
# both sides: "the other side is false"
assert [(f, b) for f in (WHITE, BLACK) for b in (WHITE, BLACK) if f == (not b) and b == (not f)] == [(WHITE, BLACK), (BLACK, WHITE)]

# each even number from 4 on: two primes added together
primes = [n for n in range(2, 5000) if all(n % k for k in range(2, int(n**.5)+1))]
known = set(primes)
assert all(any(n-p in known for p in primes if p <= n/2) for n in range(4, 5000, 2))
for n, p, q in ((4, 2, 2), (6, 3, 3), (8, 3, 5), (10, 5, 5), (100, 3, 97)): assert p in known and q in known and p+q == n

# the sentence that counts its own letters
ones = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
tens = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
chu = 'không một hai ba bốn năm sáu bảy tám chín'.split()


def english(n): return ones[n] if n < 20 else tens[n//10]+('' if n % 10 == 0 else '-'+ones[n % 10])


def viet(n):
    if n < 10: return chu[n]
    last = {0: '', 1: ' mốt' if n > 20 else ' một', 5: ' lăm'}.get(n % 10, ' '+chu[n % 10])
    return ('mười' if n < 20 else chu[n//10]+' mươi')+last


def letters(s): return sum(c.isalpha() for c in s)


assert [n for n in range(1, 100) if letters(f'This sentence has {english(n)} letters') == n] == [31, 33]
assert [n for n in range(1, 100) if letters(f'This sentence has exactly {english(n)} letters') == n] == [39]
assert [n for n in range(1, 100) if letters(f'Câu này có {viet(n)} chữ cái') == n] == [23, 24]
assert [n for n in range(1, 100) if letters(f'Câu này có đúng {viet(n)} chữ cái') == n] == [28, 29]

# the books of Chrysippus on the Liar in the list of Diogenes Laertius, VII.196 to 197
assert sum((1, 1, 6, 2, 3, 1)) == 14
