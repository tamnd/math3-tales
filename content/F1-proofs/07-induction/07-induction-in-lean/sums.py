"""Every number and every claim of F1 7.7 that a reader can check."""

# the roll: lamps 0 to 299 are three hundred lines, a minute for each line, from nine o'clock
assert len(range(300)) == 300 and 9*60+300 == 14*60


def lit(first, rules, top=400):
    """The least set of burning lamps that keeps all the slips, up to lamp top."""
    on, new = set(first), list(first)
    while new:
        k = new.pop()
        for r in rules:
            for m in r(k):
                if 0 <= m <= top and m not in on:
                    on.add(m)
                    new.append(m)
    return on


def every(on): return set(range(200)) <= on


def one(k): return [k+1]


def two(k): return [k+2]


def down(k): return [k-1]


def twice(k): return [2*k]


def both(k): return [2*k, 2*k+1]


seen = list(range(10))
# the tale: many seen lamps are not enough, the next alone is not enough, the first alone is not enough
assert 300 not in lit(range(300), [])
assert lit([], [one]) == set() and lit([0], []) == {0} and every(lit([0], [one]))

# the play: four piles of slips, and the smallest choices for which the clerk says yes
SLIPS = {'0': ('f', [0]), '1': ('f', [1]), '5': ('f', [5]), 'S': ('f', seen), 'n': ('r', one), 't': ('r', two), 'd': ('r', down)}
SLIPS |= {'w': ('r', twice), 'b': ('r', both)}


def burning(ch):
    f = [x for c in ch if SLIPS[c][0] == 'f' for x in SLIPS[c][1]]
    return lit(f, [SLIPS[c][1] for c in ch if SLIPS[c][0] == 'r'], 800)


def says_yes(ch): return every(burning(ch))


def choices(pool): return [''.join(c for i, c in enumerate(pool) if m >> i & 1) for m in range(2**len(pool))]


def best(pool):
    yes = [s for s in choices(pool) if says_yes(s)]
    small = min(map(len, yes))
    return small, sorted(s for s in yes if len(s) == small)


assert best('S0n') == (2, ['0n', 'Sn']) and best('5nd') == (3, ['5nd'])
assert best('S0wb') == (2, ['0b', 'Sb']) and best('01tw') == (3, ['01t'])
# whenever the clerk says no, a dark lamp can be seen among the first twelve
for pool in ('S0n', '01tw', '5nd', 'S0wb'):
    for ch in choices(pool):
        assert says_yes(ch) or not set(range(12)) <= burning(ch)


# the letters
def sum_to(n): return 0 if n == 0 else sum_to(n-1)+n


assert sum_to(100) == 5050 == 100*101//2
for n in range(300):
    assert 2*sum_to(n) == n*(n+1) and n*(n+1)+2*(n+1) == (n+1)*(n+2)

# puzzle 1: lamp 90 has no oil
burns = [n < 90 for n in range(400)]
assert [k for k in range(399) if burns[k] and not burns[k+1]] == [89]
# puzzle 2
assert lit([0], [two], 20) == set(range(0, 21, 2)) and every(lit([0, 1], [two]))
# puzzle 3
assert all(sum(2*i+1 for i in range(n)) == n*n and n*n+2*n+1 == (n+1)**2 for n in range(200))
# the card
assert 2*123 == 246
print('sums of 7.7 ok')
