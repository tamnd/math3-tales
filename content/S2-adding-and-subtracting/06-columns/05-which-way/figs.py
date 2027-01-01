"""The pictures of S2 6.5: three cards, a race, and a pencil that gets shorter.

RACE has the three cards. SORT has three new cards, one for each way, and HOME the six cards for the table at home.
"""
from math import cos, radians, sin
from random import Random

import kit
from lane import CREAM, DARK, INK, RED, RUST, band, bundle, columns, guest, hand_of, rod, room, squares, wall
from sheet import Sheet, both

BIG = (578, 346)
assert (300 - 298, 46 + 99, 45 + 100, sum(BIG)) == (2, 145, 145, 924)
assert (500 + 300, 70 + 40, 8 + 6) == (800, 110, 14) and 800 + 110 + 14 == 924 and (8 + 6, 7 + 4 + 1, 5 + 3 + 1) == (14, 12, 9)
SORT = ('467 + 258', '801 − 799', '199 + 35')
assert (467 + 258, 801 - 799, 199 + 35, 200 + 34) == (725, 2, 234, 234)
HOME = ('65 + 98', '500 − 497', '473 + 289', '83 − 79', '642 − 278', '250 + 250')
assert (65 + 98, 500 - 497, 473 + 289, 83 - 79, 642 - 278, 250 + 250) == (163, 3, 762, 4, 364, 500) and 63 + 100 == 163


def card(s, x, y, words, w=190, h=76, turn=0, size=38):
    """A card with a sum, its middle at (x, y)."""
    s.add(f'<g transform="rotate({turn} {x} {y})">')
    s.rect(x - w / 2 + 3, y - h / 2 + 4, w, h, '#a87f54', r=9, opacity=.5)
    s.rect(x - w / 2, y - h / 2, w, h, '#fffdf7', DARK, 2.4, r=9)
    s.text(x, y + size * .35, words, size=size, bold=True)
    s.add('</g>')


def pencil(x, y, k=1.0, turn=0, wood=60):
    """A yellow pencil with its point at (x, y). wood: how long the yellow part is."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 0 L-7 -18 H7 Z" fill="{CREAM}"/><path d="M0 0 L-2.6 -7 H2.6 Z" fill="{INK}"/>'
            f'<rect x="-7" y="{-18 - wood}" width="14" height="{wood}" fill="#e9b93a"/><rect x="-7" y="{-30 - wood}" width="14" height="12" fill="{RED}"/></g>')


def sharpener(x, y, k=1.0, turn=0):
    """A small wooden pencil sharpener, with its hole on the upper side at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2"><path d="M-14 0 H14 L10 30 H-10 Z" fill="#9a5f38"/><path d="M-8 7 L8 20" stroke="#d9dde0" stroke-width="5"/></g>'


def shaving(x, y, k=1.0, turn=0):
    """One curl of a pencil: a fan of thin wood with a yellow edge."""
    inner, outer = [], []
    for i in range(13):
        a, r = radians(18 * i), 21 + (2.6 if i % 2 else 0)
        outer.append((r * cos(a), r * sin(a)))
        inner.append((7 * cos(a) + 3, 7 * sin(a)))
    line = lambda row: ' L'.join(f'{a:.1f} {b:.1f}' for a, b in row)            # noqa: E731
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke-linejoin="round"><path d="M{line(outer)} L{line(inner[::-1])} Z" fill="#ecd0a0" stroke="#a87f54" stroke-width="1.6"/>'
            f'<path d="M{line(outer)}" fill="none" stroke="#e0a81f" stroke-width="3.4"/></g>')


TEXT = {
    'en': dict(first='Luka holds his pencil over a sharpener, and Oliver looks at a card with 300 minus 298', hop='The white line from 295 to 305 with the numbers 298 and 300 marked', move='Above four bundles and six rods, below nine bundles and nine rods; one rod moves down',
               lost='Oliver with the numbers 800, 110 and 14 round his head, and a card with 578 + 346', page='Luka holds a short pencil beside his page with 578 + 346 = 924 and the small digits', ways='Three ways in pictures: two hops on a line, one rod that moves to nine others, an empty squared page. Below them three cards',
               heap='A great heap of pencil shavings, and a tiny pencil among them', home='Six cards with sums: 65 + 98, 500 − 497, 473 + 289, 83 − 79, 642 − 278, 250 + 250'),
    'vi': dict(first='Chú Luka cầm bút chì trên cái gọt, Oliver nhìn tấm thẻ ghi 300 trừ 298', hop='Vạch trắng từ 295 đến 305, có ghi hai số 298 và 300', move='Phía trên là bốn bó và sáu que, phía dưới là chín bó và chín que; một que đi xuống dưới',
               lost='Oliver với ba số 800, 110 và 14 quanh đầu, bên cạnh là thẻ 578 + 346', page='Chú Luka cầm một mẩu bút chì ngắn bên trang giấy 578 + 346 = 924, có đủ các số nhớ', ways='Ba cách vẽ bằng hình: hai bước nhảy trên tia số, một que sang chỗ chín que, một trang giấy kẻ ô trống. Bên dưới là ba tấm thẻ',
               heap='Một đống vỏ bút chì, có cây bút chì bé tí nằm lẫn bên trong', home='Sáu tấm thẻ: 65 + 98, 500 − 497, 473 + 289, 83 − 79, 642 − 278, 250 + 250'),
}


def hop(s, x1, x2, y, height):
    s.path(f'M{x1} {y} Q{(x1 + x2) / 2} {y - 2 * height} {x2} {y}', stroke=RUST, width=4, opacity=0)
    s.path(f'M{x2 - 11} {y - 9} L{x2} {y} L{x2 + 2} {y - 14}', stroke=RUST, width=4, opacity=0)


def draw(lang, t, num):
    # 1: the first card
    s = Sheet(700, 350)
    room(s, 220)
    s.add(guest('luka', 120, 336, 1.65, 1, 14))
    s.add(sharpener(206, 204, 1.15), pencil(206, 210, 1.05, 8))
    card(s, 390, 150, '300 − 298', 230, 100, -3, 46)
    s.add(kit.person('oliver', 600, 336, 1.8, -1, 24))
    s.save('01', lang, t['first'])

    # 2: two neighbours, nearly
    s = Sheet(700, 200)
    s.rect(0, 0, 700, 200, '#cfe3b4')
    wall(s, 50, 96, 600, 295, 305, numbers=[298, 300], size=26)
    s.save('02', lang, t['hop'])

    # 3: one rod moves over
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#ecd2a8')
    k = .9
    for y, red, loose in ((134, 4, 6), (304, 9, 9)):
        for i in range(red):
            s.add(bundle(44 + 47 * i, y, k))
        for i in range(loose - (red == 4)):
            s.add(rod(488 + 18 * i, y, k))
    s.add(rod(640, 184, k, 10))
    s.arrow(680, 110, 672, 190, RUST, 5, head=15)
    s.save('03', lang, t['move'])

    # 4: too many numbers for one head
    s = Sheet(700, 330)
    room(s, 220)
    s.add(kit.person('oliver', 170, 316, 1.95, 1, 74))
    for x, y, n, r in ((62, 92, '800', 42), (150, 42, '110', 38), (262, 74, '14', 32)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .68:.0f}" fill="#fffdf7" stroke="{DARK}" stroke-width="2.4"/>')
        s.text(x, y + 10, n, size=28, bold=True)
    card(s, 500, 130, f'{BIG[0]} + {BIG[1]}', 240, 100, 3, 46)
    s.save('04', lang, t['lost'])

    # 5: the page holds them
    s = Sheet(700, 350)
    room(s, 215)
    columns(s, 246, 42, *BIG, '+', lang, size=60)
    hx, hy = hand_of('luka', 112, 336, 1.6, 1, 12)
    s.add(guest('luka', 112, 336, 1.6, 1, 12), pencil(round(hx + 24), round(hy + 14), .95, -60, 22), f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="7" fill="{kit.SKIN}"/>', kit.person('alice', 604, 336, 1.8, -1, 24))
    s.save('05', lang, t['page'])

    # 6: three ways and three cards
    s = Sheet(700, 372)
    s.rect(0, 0, 700, 372, '#ecd2a8')
    for i in range(2):
        s.rect(18 + 226 * i, 18, 212, 216, '#fffdf7', DARK, 2.4, r=10)
    s.line(34, 150, 214, 150, DARK, 5)
    for i in range(7):
        s.line(49 + 25 * i, 140, 49 + 25 * i, 160, DARK, 4)
    hop(s, 99, 124, 136, 24)
    hop(s, 124, 149, 136, 24)
    for i in range(9):
        s.add(rod(262 + 15 * i, 196, .92))
    s.add(rod(432, 156, .92, 8))
    s.arrow(430, 176, 396, 176, RUST, 5, head=14)
    s.add(band(330, 60, .9, 'red', 'open'))
    squares(s, 505, 30, 4, 3, 40)
    for x, words, turn in zip((124, 350, 576), SORT, (-2, 2, -1), strict=True):
        card(s, x, 306, words, 200, 78, turn, 34)
    s.save('06', lang, t['ways'])

    # 7: where is the pencil
    s = Sheet(700, 320)
    room(s, 130)
    dice = Random(8)
    places = [(350 + dice.uniform(-1, 1) * (40 + .95 * (y - 90)), y) for y in range(104, 292, 4) for _ in range(2)]
    for x, y in places:
        if not (388 < x < 500 and 196 < y < 268):
            s.add(shaving(round(x), y, round(dice.uniform(.95, 1.35), 2), dice.randrange(360)))
    s.add(shaving(412, 212, 1.1, 20), shaving(488, 262, 1.1, 200), pencil(430, 250, 1.2, -66, 9), shaving(404, 268, 1.1, 250))
    s.save('07', lang, t['heap'])

    # 8: now you
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#ecd2a8')
    for i, (words, turn) in enumerate(zip(HOME, (-2, 1, 2, 2, -1, -2), strict=True)):
        card(s, 122 + 228 * (i % 3), 70 + 108 * (i // 3), words, 204, 82, turn, 34)
    s.save('08', lang, t['home'])


both(draw, TEXT)
