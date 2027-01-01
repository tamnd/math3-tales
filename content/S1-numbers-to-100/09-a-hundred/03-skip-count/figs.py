"""The pictures of S1 9.3: six gloves on a line, a peg for each finger, and the counts in fives, tens and twos.

Each glove is drawn from its five fingers, and each finger has one peg. The asserts compare the sums with the words of the tale.
"""
import kit
from landing import CREAM, DARK, INK, RUST, WOOD, guest, meadow
from sheet import Sheet, both

GLOVES = ['#cf4a3c', '#3f78b5', '#5f8f5b', '#edc03e', '#8161ab', '#ee9dba']
FINGERS = [(-36, 15), (-17, 17), (1, 17), (19, 16), (37, 13)]                      # place and width; the first one is the thumb
SHOES = ['#cf4a3c', '#3b3a36', '#3f78b5', '#c98f4e']
FIVES = [5 * (i + 1) for i in range(len(GLOVES))]
TENS = [10 * (i + 1) for i in range(len(GLOVES) // 2)]

assert len(GLOVES) == 6 and len(FINGERS) == 5
assert FIVES == [5, 10, 15, 20, 25, 30] and TENS == [10, 20, 30] and FIVES[-1] == TENS[-1] == len(GLOVES) * len(FINGERS)
assert [2 * (i + 1) for i in range(len(SHOES))] == [2, 4, 6, 8]


def peg(x, y, k=1.0):
    """A wooden clothes peg; (x, y) is the place where the line goes through."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{DARK}" stroke-width="1.5" stroke-linejoin="round"><path d="M-5 -13 Q0 -18 5 -13 L4.5 15 H1 V-2 H-1 V15 H-4.5 Z" fill="#f0d39a"/><path d="M-5 -4 H5" stroke="{INK}" stroke-width="2"/></g>')


def glove(x, y, k, colour, pegs=True, flip=1, cuff='#fffaf0', turn=0, spread=False):
    """A glove with its finger tips on the line at y; it is 92 k wide and 128 k long. With pegs each finger has its own. With spread the fingers stand apart, for a hand on a table."""
    g = f'<g transform="translate({x} {y}) rotate({turn}) scale({k * flip} {k})"><g fill="none" stroke-linecap="round">'
    paths = [('M-36 4 L-35 34 Q-32 62 -12 78', 15), *((f'M{a} 4 L{.8 * a + 4:.1f} 60', w) for a, w in FINGERS[1:])]
    if spread:
        paths = [('M-58 34 Q-46 60 -12 82', 15), *((f'M{tip} {low} L{.8 * a + 4:.1f} 60', w) for (a, w), (tip, low) in zip(FINGERS[1:], [(-30, 6), (3, -2), (34, 4), (62, 20)], strict=True))]
    assert len(paths) == len(FINGERS)
    for d, w in paths:
        g += f'<path d="{d}" stroke="{INK}" stroke-width="{w + 3}"/>'
    g += f'</g><path d="M-14 52 H36 V112 H-14 Z" fill="{colour}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><g fill="none" stroke="{colour}" stroke-linecap="round">'
    for d, w in paths:
        g += f'<path d="{d}" stroke-width="{w}"/>'
    g += f'</g><path d="M-9 54 H31 V108 H-9 Z" fill="{colour}"/>'
    if cuff:
        g += f'<rect x="-17" y="106" width="56" height="18" rx="5" fill="{cuff}" stroke="{INK}" stroke-width="2.2"/>'
    g += '</g>'
    if pegs:
        g += ''.join(peg(x + k * flip * a, y + 2 * k, k * 1.05) for a, _ in FINGERS)
    return g


def clothes_line(s, y):
    for x in (10, s.w - 10):
        s.rect(x - 6, y - 30, 12, 250, WOOD, DARK, 2)
    s.line(10, y, s.w - 10, y, INK, 2.6)


def tag(s, x, y, words='', w=62):
    """A little sign for a number; empty while the child thinks."""
    s.rect(x - w / 2, y - 24, w, 42, CREAM, DARK, 2, r=6)
    if words:
        s.text(x, y + 8, words, size=30, bold=True)


def shoe(x, y, k, colour, look=1):
    return (f'<g transform="translate({x} {y}) scale({k * look} {k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-32 -42 Q-22 -36 -10 -44 Q4 -24 26 -20 Q36 -16 34 -6 H-34 Q-36 -22 -32 -42 Z" fill="{colour}"/>'
            '<path d="M-35 -6 H35 V0 H-35 Z" fill="#fffaf0"/><path d="M-6 -34 l7 -5 M1 -28 l7 -6 M9 -23 l5 -6" stroke="#fff" stroke-width="2.6"/></g>')


AT = [71 + 112 * i for i in range(6)]
PAIRS = [(64, 168), (298, 402), (532, 636)]
assert all(b - a > 92 for a, b in zip(AT, AT[1:], strict=False)) and all(b - a > 92 for a, b in PAIRS)

TEXT = {
    'en': dict(line='Six gloves in six colours hang on a line, and each finger has its own peg', gloves='Oliver points at the gloves, and a number stands under each one, from 1 to 6', one='One large red glove hangs on the line with a peg on each finger, and Alice reaches for it',
               fives='Six gloves on the line with a sign under each. The first three signs say 5, 10 and 15, and the others are empty', pairs='The six gloves hang in three pairs, thumb beside thumb, and each finger still has its peg', shoes='Four pairs of shoes stand side by side, red, black, blue and brown',
               scarf='It is evening, and the line is empty. Flora has a scarf over her arm and holds a peg in her hand', hands='Four hands of four people lie flat on a table with their fingers apart'),
    'vi': dict(line='Sáu chiếc găng sáu màu phơi trên dây, mỗi ngón có một cái kẹp riêng', gloves='Oliver chỉ vào từng chiếc găng, dưới mỗi chiếc có một số, từ 1 đến 6', one='Một chiếc găng đỏ thật to phơi trên dây, mỗi ngón một cái kẹp, Alice với tay lên',
               fives='Sáu chiếc găng trên dây, dưới mỗi chiếc có một tấm biển. Ba biển đầu ghi 5, 10 và 15, các biển sau còn trống', pairs='Sáu chiếc găng treo thành ba đôi, hai ngón cái quay vào nhau, ngón nào cũng vẫn có kẹp', shoes='Bốn đôi giày xếp cạnh nhau, màu đỏ, đen, xanh và nâu',
               scarf='Trời sắp tối, dây phơi đã trống. Cô Flora vắt chiếc khăn quàng trên cánh tay, tay cầm một cái kẹp', hands='Bốn bàn tay của bốn người đặt trên bàn, các ngón xòe ra'),
}


def draw(lang, t, num):
    # 1: the line
    s = Sheet(700, 330)
    meadow(s, 130)
    clothes_line(s, 70)
    for x, colour in zip(AT, GLOVES, strict=True):
        s.add(glove(x, 70, 1.06, colour))
    s.save('01', lang, t['line'])

    # 2: Oliver counts the gloves
    s = Sheet(700, 430)
    meadow(s, 130)
    clothes_line(s, 70)
    for i, (x, colour) in enumerate(zip(AT, GLOVES, strict=True), 1):
        s.add(glove(x, 70, 1.06, colour))
        s.text(x + 11, 246, str(i), RUST, size=40, bold=True)
    s.add(kit.person('oliver', 560, 420, 1.3, 1, 62))
    s.save('02', lang, t['gloves'])

    # 3: one glove, large
    s = Sheet(700, 400)
    meadow(s, 130)
    s.line(0, 62, 700, 62, INK, 4)
    s.add(glove(250, 62, 2.3, GLOVES[0]), kit.person('alice', 540, 388, 2.3, -1, 42))
    s.save('03', lang, t['one'])

    # 4: five, ten, fifteen
    s = Sheet(700, 330)
    meadow(s, 130)
    clothes_line(s, 70)
    for i, (x, colour) in enumerate(zip(AT, GLOVES, strict=True)):
        s.add(glove(x, 70, 1.06, colour))
        tag(s, x + 11, 258, str(FIVES[i]) if i < 3 else '')
    s.save('04', lang, t['fives'])

    # 5: in pairs
    s = Sheet(700, 330)
    meadow(s, 130)
    clothes_line(s, 70)
    for i, (a, b) in enumerate(PAIRS):
        s.add(glove(a, 70, 1.06, GLOVES[2 * i], flip=-1), glove(b, 70, 1.06, GLOVES[2 * i + 1]))
        tag(s, (a + b) / 2, 258, w=84)
    s.save('05', lang, t['pairs'])

    # 6: the shoes
    s = Sheet(700, 190)
    s.rect(0, 0, 700, 190, '#abc98d')
    for i, colour in enumerate(SHOES):
        x = 62 + 170 * i
        s.add(shoe(x, 104, 1, colour), shoe(x + 52, 150, 1, colour))
    s.save('06', lang, t['shoes'])

    # 7: a scarf has no fingers
    s = Sheet(700, 400)
    meadow(s, 130)
    s.path('M70 116 A44 44 0 0 1 158 116 Z', fill='#f0913a')
    s.rect(0, 0, 700, 400, '#5a3f78', opacity=.3)                                  # the light of the evening
    clothes_line(s, 70)
    s.add(guest('flora', 560, 388, 2, -1, 0))
    for x, long in ((450, 138), (486, 104)):                                       # the scarf lies over the arm, and its two ends hang down
        s.path(f'M{x} 174 Q{x + 17} 164 {x + 34} 174 V{174 + long} H{x} Z', fill='#cf4a3c', stroke=INK, width=2.6)
        for d in (24, 44):
            s.rect(x + 1.5, 174 + long - d, 31, 9, CREAM)
        for i in range(5):
            s.line(x + 3 + 7 * i, 176 + long, x + 3 + 7 * i, 190 + long, '#cf4a3c', 3)
    s.add(peg(432, 176, 1.7))
    s.save('07', lang, t['scarf'])

    # 8: hands on the table
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.rect(14, 14, 672, 302, '#ecd2a8', DARK, 3, r=26)
    hands = [('#f0cba8', '#3f78b5', 1.3, 1), ('#d9a273', '#cf4a3c', 1.1, -1), ('#8d5a3b', '#edc03e', 1.3, -1), ('#f0cba8', '#5f8f5b', .9, 1)]
    assert len(hands) * len(FINGERS) == 20
    for i, (skin, sleeve, k, flip) in enumerate(hands):
        s.add(glove(104 + 166 * i, 276 - 124 * k, k, skin, pegs=False, flip=flip, cuff=sleeve, spread=True))
    s.save('08', lang, t['hands'])


both(draw, TEXT)
