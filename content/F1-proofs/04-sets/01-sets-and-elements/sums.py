"""Every number and every claim of F1 4.1 that a reader can check."""
LINES = ['kettle', 'silver spoon', 'ball of string', 'wooden duck', 'silver spoon', 'candlestick']
BOX = ['kettle', 'silver spoon', 'ball of string', 'wooden duck', 'candlestick']

# The list has six lines, the box has five things, and nothing is missing on either side.
assert len(LINES) == 6 and len(BOX) == 5 == len(set(BOX))
assert all(x in BOX for x in LINES) and all(x in LINES for x in BOX)

# Alice packs by the list. The fifth line changes nothing, however often she does it.
box = set()
for i, x in enumerate(LINES):
    before = set(box); box.add(x)
    assert (box == before) == (i == 4)
for _ in range(10): box.add('silver spoon')
assert box == set(BOX)

# The mathematical secret.
assert {'spoon', 'kettle', 'duck'} == set(['duck', 'spoon', 'kettle', 'spoon'])
assert len({1, 2, 2, 3}) == 3  # noqa: B033
Z = range(-1000, 1001)
assert {x for x in Z if x*x == 4} == {2, -2} and {x for x in Z if x*x == 3} == set() == {x for x in Z if x % 2 == 0 and x % 2 == 1}

# Puzzles 1 and 2.
assert set([7, 3, 7, 7, 1, 3]) == {1, 3, 7} and set('balloon') == set('balon') and len(set('balloon')) == 5
assert {0, 1} == set([1, 0, 1]) == {x for x in Z if x*x == x} != {1}
# Puzzle 3: both sentences are true for the empty box, and only the first one for the box with 3 and 8.
quonna, oliver = lambda b: not any(x % 2 == 0 and x > 10 for x in b), lambda b: not b
assert quonna(set()) and oliver(set()) and quonna({3, 8}) and not oliver({3, 8})

# The picture with the three lists, and the packing list of the play (seven lines, three things).
assert set('duck key duck'.split()) == set('key duck'.split()) == set('key key key duck'.split())
