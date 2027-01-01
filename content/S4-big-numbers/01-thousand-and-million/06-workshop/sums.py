"""The numbers of the workshop: the rope, the game with cups, the paper counter and the seven puzzles."""

from datetime import datetime, timedelta
from itertools import combinations_with_replacement, product

# the rope: a card at the top, ten spaces, the peg in half spaces
CARDS = (100, 1000, 10_000, 100_000, 1_000_000)
assert [card * 7 // 20 for card in CARDS] == [35, 350, 3500, 35_000, 350_000]
table = [card * half // 20 for card, half in zip(CARDS, (7, 7, 14, 3, 4), strict=True)]
assert table == [35, 350, 7000, 15_000, 200_000]
assert max(table) == table[4] != table[2]                       # the farthest arrow is not the largest number

# the game: three throws, one for each of the cups 1, 10 and 100
turns = [100 * a + 10 * b + c for a, b, c in product(range(1, 7), repeat=3)]
assert max(turns) == 666 < 1000 and min(turns) == 111
assert 9 * 111 == 999 < 1000 <= 10 * 111                        # over after the tenth turn at the latest
assert [193 + 5 * place for place in (100, 1, 10)] == [693, 198, 243]
assert 9 + 5 == 14

# buttons: two players, in each of the cups 1, 10 and 100 at most 9 stay, and 6 more come in
assert 2 * (3 * 9) + 15 <= 70

# the paper counter: ten digits of 2 cm and 5 cm free at both ends, six windows
assert 5 + 10 * 2 + 5 == 30
assert 6 * 2 + 5 * 1 <= 21

# 2: one visitor more, and how many wheels turn
for before, after, wheels in ((2399, 2400, 3), (9899, 9900, 3), (99_999, 100_000, 6)):
    assert before + 1 == after
    assert sum(a != b for a, b in zip(f'{before:06}', f'{after:06}', strict=True)) == wheels

# 3: boxes in the corner
boxes = 2 * 100 + 3 * 10 + 4
assert boxes == 234 and boxes * 1000 == 234_000 and 1_000_000 - 234_000 == 766_000

# 4: three ropes, (card, spaces, place of the peg in half spaces)
assert [card // spaces * half // 2 for card, spaces, half in ((1000, 10, 12), (100_000, 10, 9), (10_000, 5, 6))] == [600, 45_000, 6000]

# 5: three buttons in four glasses
made = sorted(sum(c) for c in combinations_with_replacement((1, 10, 100, 1000), 3))
assert made[0] == 3 and made[-1] == 3000
assert min(made, key=lambda n: abs(n - 1000)) == 1002 and 1000 not in made

# 6: three spaces are 30 000
assert 30_000 // 3 * 10 == 100_000

# 7: who is back for tea
one = datetime(2027, 1, 1, 13)
back = [one + timedelta(seconds=n) for n in (1000, 10_000, 100_000, 1_000_000)]
assert [str(b)[8:] for b in back] == ['01 13:16:40', '01 15:46:40', '02 16:46:40', '13 02:46:40']
assert sum(one + timedelta(days=d, hours=3) < back[3] for d in range(30)) == 12
