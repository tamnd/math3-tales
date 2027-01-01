"""The pictures of the workshop of S1 chapter 6: the line of nine flags, and five puzzles.

The line, the flags and the two teams look as in the tales 6.2 and 6.3. Each puzzle is data, and the asserts compare it with its answer.
"""
import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, cloud, ferry, guest, lighthouse, meadow, oak, rope, rope_ring, waves
from sheet import Sheet, both

FLAGS = list(range(1, 10))
X0, STEP = 92, 64.5
TINT = ('#f0b3a8', '#f7dd86', '#b9d3ea')
BLUE = '#1f5fa8'

# the play: how many words each way takes, as in the table of the answers
CASES = {gone: (gone, len(FLAGS) - gone) for gone in range(2, 7)}
assert CASES == {2: (2, 7), 3: (3, 6), 4: (4, 5), 5: (5, 4), 6: (6, 3)} and all(a != b for a, b in CASES.values())

# the puzzles
BEFORE, STILL = 9, (1, 2, 4, 6, 7, 10)                                            # 1: the ferry
assert BEFORE - len(STILL) == 3 and 10 - len(STILL) == 4                          # three went; four free seats would be the wrong answer
BEHIND = (4, 5, 6, 7)                                                             # 2: the basket
assert len(FLAGS) - len(BEHIND) == 5
RED_TEAM, BLUE_TEAM = 7, 5                                                        # 3: one changes sides
assert RED_TEAM - 1 == BLUE_TEAM + 1 == 6
CARDS = (6, 2, 8)                                                                 # 4
assert CARDS[0] + CARDS[1] == CARDS[2]
NOON, STAYED = 6, (1, 3, 4, 7, 8, 10)                                             # 6: from one ferry nobody goes, from the other one all go
assert len(STAYED) == NOON

TEXT = {
    'en': dict(left='The landing after the feast: nine flags on a line, a plank, a long rope, and a cat in a yellow hat. Farlo brings a basket', make='A string between two chairs. The flags 1 to 4 hang on it with pegs, and the other flags lie on the floor',
               ways='Two lines with nine places. On the upper one the flags 8 and 9 are gone, and on the lower one the flags 1 and 2. Dots below count the words', game='Three flags still hang on the line, and Oliver and Alice stand on both sides of it',
               ferry='The ferry from above, with hats on some of its seats', basket='A line of flags with a big basket in front of its middle, and a cat looks out of the basket', teams='Two teams pull on a rope: red hats on the left and blue hats on the right',
               cards='Cards with the numbers 6, 2 and 8, and cards with the signs plus, minus and equals', two='Two ferries from above. One has hats on its seats, and the other one is empty'),
    'vi': dict(left='Cầu tàu sau ngày hội: chín lá cờ trên dây, một tấm ván, một sợi dây thừng dài và con mèo ngồi trong chiếc mũ vàng. Chú Farlo xách giỏ tới', make='Một sợi dây căng giữa hai chiếc ghế. Cờ từ 1 đến 4 đã kẹp trên dây, những lá cờ kia còn nằm trên sàn',
               ways='Hai sợi dây, mỗi dây có chín chỗ. Dây trên mất cờ số 8 và số 9, dây dưới mất cờ số 1 và số 2. Những dấu chấm bên dưới đếm số tiếng phải nói', game='Trên dây còn ba lá cờ, Oliver và Alice đứng hai bên',
               ferry='Con đò nhìn từ trên xuống, vài chỗ có mũ', basket='Một dây cờ, chiếc giỏ to đứng chắn ở giữa, con mèo thò đầu ra khỏi giỏ', teams='Hai đội kéo co: đội mũ đỏ bên trái, đội mũ xanh bên phải',
               cards='Các tấm thẻ ghi số 6, số 2, số 8 và các tấm thẻ ghi dấu cộng, dấu trừ, dấu bằng', two='Hai con đò nhìn từ trên xuống. Một đò có những chiếc mũ trên ghế, đò kia trống'),
}


def at(n):
    return X0 + STEP * (n - 1)


def flag(n, x, y, turn=0, k=1.0, peg=True):
    """Flag n hangs from (x, y)."""
    g = (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-23 0 H23 V66 L0 54 L-23 66 Z" fill="{TINT[n % 3]}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
         f'<text x="0" y="42" font-size="34" font-weight="700" text-anchor="middle" fill="{INK}" font-family="Helvetica, Arial, Liberation Sans, sans-serif">{n}</text>')
    return g + (f'<rect x="-4" y="-9" width="8" height="18" rx="2" fill="{GOLD}" stroke="{DARK}" stroke-width="1.5"/>' if peg else '') + '</g>'


def line_of_flags(s, y, hang, gone=(), left=40, right=660):
    assert not set(hang) & set(gone)
    s.line(left, y, right, y, '#7a5a2c', 4)
    for n in gone:
        s.path(f'M{at(n) - 23} {y} V{y + 66} L{at(n)} {y + 54} L{at(n) + 23} {y + 66} V{y}', stroke='#8a8a8a', width=2, opacity=0, extra='stroke-dasharray="5 5"')
    for n in hang:
        s.add(flag(n, at(n), y))


def basket(x, y, kx=1.0, ky=None):
    """(x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({kx} {ky or kx})" stroke="{DARK}" stroke-width="{2.2 / max(1, kx ** .5):.2f}" stroke-linejoin="round"><path d="M-36 -46 L-27 0 H27 L36 -46 Q0 -32 -36 -46 Z" fill="#dcc177"/>'
            '<path d="M-33 -28 Q0 -18 33 -28 M-30 -14 Q0 -5 30 -14 M-18 -39 L-14 0 M0 -37 V0 M18 -39 L14 0" fill="none" stroke-width="1"/></g>')


def rim(x, y, kx, ky):
    """The far edge of the basket, behind what sits in it."""
    return f'<ellipse cx="{x}" cy="{y - 46 * ky}" rx="{36 * kx}" ry="{9 * ky:.1f}" fill="#8d7434" stroke="{DARK}" stroke-width="2"/>'


def cat_in_hat(x, y, k):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-140 0 Q0 -36 140 0 Q0 42 -140 0 Z" fill="#edc03e" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><ellipse cy="-8" rx="78" ry="18" fill="#a9802a" stroke="{INK}" stroke-width="2.4"/>'
            + kit.cat(0, 0, 2.3, '#26241f', -1) + f'<path d="M-78 -6 Q-74 14 0 15 Q74 14 78 -6 L76 6 Q50 24 0 25 Q-50 24 -76 6 Z" fill="#cf4a3c" stroke="{INK}" stroke-width="2"/></g>')


def player(side, i, x, y, k, lean):
    """One of a team, as in tale 6.3: a pointed red hat on the left, a flat blue hat on the right."""
    coats = ('#7a8f5a', '#c98f4e', '#8a7a9c', '#5b8f8a', '#b0785a', '#6f7f8f', '#8d7434')
    hairs = ('#4a3326', '#2f2320', '#8a5a2b', '#c9742e', '#2b2622', '#a8492e', '#4a3326')
    hat = (f'<path d="M-17 -5 L1 -40 L17 -5 Z" fill="#cf4a3c" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M-12 -14 H12" stroke="#fff" stroke-width="3.5"/><circle cx="1" cy="-41" r="4.5" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' if side > 0 else
           f'<path d="M-15 -6 V-19 Q0 -25 15 -19 V-6 Z" fill="#3f78b5" stroke="{INK}" stroke-width="1.8"/><path d="M-25 -6 H25" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M-25 -6 H25" stroke="#3f78b5" stroke-width="4" stroke-linecap="round"/>')
    body = kit.person(('clara', dict(h=124, coat=coats[i], hair=hairs[i])), 0, 0, 1, 1, 0)
    return f'<g transform="translate({x} {y}) rotate({lean}) scale({k * side} {k})">{body}<g transform="translate(0 -107)">{hat}</g></g>'


def chair(s, x, side):
    """A chair from the side. side: 1 if its back is at the left."""
    for d in (f'M{x} 70 V292', f'M{x} 200 H{x + side * 62}', f'M{x + side * 62} 200 V292', f'M{x} 246 H{x + side * 62}'):
        s.path(d, stroke=DARK, width=13, opacity=0, extra='stroke-linecap="round"')
        s.path(d, stroke=WOOD, width=9, opacity=0, extra='stroke-linecap="round"')


def draw(lang, t, num):
    # 1: what the feast has left behind
    ground = 372
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#dff0f4')
    s.add(cloud(210, 38, .8), cloud(470, 50, .7))
    s.rect(0, ground - 74, 700, 430, '#9dcbd8')
    waves(s, [(150, ground - 40), (250, ground - 54), (560, ground - 52)])
    s.add(lighthouse(30, ground, 2.25), oak(668, ground, 2.25))
    s.rect(0, ground, 700, 430 - ground, WOOD)
    s.line(0, ground, 700, ground, DARK, 2)
    line_of_flags(s, 104, FLAGS)
    s.add(guest('farlo', 552, ground, 1.15, -1, -4), rim(508, ground - 62, 1, 1), basket(508, ground - 62, 1))
    s.add(kit.person('oliver', 104, ground, 1.15, 1), kit.person('alice', 176, ground, 1.15, 1, 50), cat_in_hat(294, ground + 4, .62))
    for k in range(3):
        rope_ring(s, 438, ground + 8 - 11 * k, 44 - 3 * k, 13, .8)
    s.poly([(200, 404), (410, 404), (418, 418), (192, 418)], fill='#e3bf8a', stroke=DARK, width=2)
    s.line(214, 411, 396, 411, DARK, 1)
    s.save('01', lang, t['left'])

    # 2: the line at home
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#fbf3e2')
    s.rect(0, 262, 700, 98, '#ecd2a8')
    chair(s, 36, 1)
    chair(s, 664, -1)
    line_of_flags(s, 82, (1, 2, 3, 4), left=36, right=664)
    floor = {8: (164, 268, 14), 5: (262, 276, -16), 9: (358, 266, 8), 6: (452, 276, -12), 7: (546, 266, 16)}
    assert sorted([1, 2, 3, 4, *floor]) == FLAGS
    for n, (x, y, turn) in floor.items():
        s.add(flag(n, x, y, turn, peg=False))
    s.save('02', lang, t['make'])

    # 3: the play, two flags gone
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, CREAM)
    for y, gone, dots, colour in ((36, (8, 9), (8, 7), RUST), (206, (1, 2), (3, 4, 5, 6, 7, 8, 9), BLUE)):
        line_of_flags(s, y, [n for n in FLAGS if n not in gone], gone, 24, 676)
        assert len(dots) == (len(gone) if colour == RUST else len(FLAGS) - len(gone))
        for n in dots:
            s.dot(at(n), y + 92, colour, 9)
    s.line(40, 166, 660, 166, '#d8cfb8', 2)
    s.save('03', lang, t['ways'])

    # 4: the game, three flags left
    s = Sheet(700, 330)
    meadow(s, 120)
    line_of_flags(s, 70, (4, 5, 6))
    s.add(kit.person('oliver', 196, 300, 1.35, 1, 40), kit.person('alice', 500, 300, 1.35, -1, 20), rim(350, 300, 1.5, 1.5), basket(350, 300, 1.5), kit.cat(610, 300, 1.2, '#26241f', -1))
    s.save('04', lang, t['game'])

    # 5: puzzle 1
    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, '#9dcbd8')
    waves(s, [(50, 60), (640, 50), (48, 250), (650, 264)])
    ferry(s, 86, 20, 1.6, STILL)
    s.save('05', lang, t['ferry'])

    # 6: puzzle 2
    s = Sheet(700, 350)
    meadow(s, 200)
    s.line(30, 128, 670, 128, '#7a5a2c', 4)
    near = lambda n: 350 + 56 * (n - 5)                                          # noqa: E731
    for n in FLAGS:
        s.add(flag(n, near(n), 128, k=.8))
    middle, kx, ky = near(5.5), 3.25, 4.6
    low = 36 - 9 * (128 + 66 * .8 - (320 - 46 * ky)) / (46 * ky)                  # half the width of the basket where the flags end
    assert near(BEHIND[0]) - 20 > middle - low * kx and near(BEHIND[-1]) + 20 < middle + low * kx
    assert near(BEHIND[0] - 1) + 20 < middle - 36 * kx and near(BEHIND[-1] + 1) - 20 > middle + 36 * kx
    s.add(rim(middle, 320, kx, 4.6), kit.cat(middle, 168, 2.3, '#26241f'), basket(middle, 320, kx, ky))
    s.save('06', lang, t['basket'])

    # 7: puzzle 3
    s, k, ground = Sheet(700, 330), .8, 290
    meadow(s, 110)
    hands = ground - 82 * k
    for i in range(RED_TEAM):
        s.add(player(1, i, 34 + 46 * i, ground, k, -7))
    for i in range(BLUE_TEAM):
        s.add(player(-1, i, 420 + 58 * i, ground, k, 7))
    rope(s, f'M6 {hands + 5} L364 {hands} L694 {hands + 5}', .8)
    s.add(f'<path d="M357 {hands - 9} h14 v18 h-14 Z" fill="#edc03e" stroke="{INK}" stroke-width="1.8"/><path d="M359 {hands + 9} l-5 24 l10 -7 l8 8 l-4 -25 Z" fill="#edc03e" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>')
    s.save('07', lang, t['teams'])

    # 8: puzzle 4
    s = Sheet(700, 180)
    s.rect(0, 0, 700, 180, '#dcb98a')
    for i, (word, turn) in enumerate(zip([*CARDS, '+', '−', '='], (-5, 3, -2, 4, -3, 2), strict=True)):
        x = 74 + 110 * i + (16 if i > 2 else -12)
        s.add(f'<g transform="translate({x} 90) rotate({turn})"><rect x="-43" y="-60" width="86" height="120" rx="10" fill="{"#fffdf7" if i < 3 else "#f7dd86"}" stroke="{INK}" stroke-width="2.2"/>'
              f'<text y="24" font-size="68" font-weight="700" text-anchor="middle" fill="{INK}" font-family="Helvetica, Arial, Liberation Sans, sans-serif">{word}</text></g>')
    s.save('08', lang, t['cards'])

    # 9: puzzle 6
    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, '#9dcbd8')
    waves(s, [(60, 206), (352, 14), (620, 208)])
    ferry(s, 12, 28, .98, STAYED)
    ferry(s, 362, 28, .98, ())
    s.save('09', lang, t['two'])


both(draw, TEXT)
