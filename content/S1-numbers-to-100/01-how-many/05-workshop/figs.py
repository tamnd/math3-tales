"""Pictures of the workshop of S1 Chapter 1: the ring of boats, the game with the gate, the crown and five puzzles.

RING has the boats in the order of the play. TABLE has the last boat for each first boat and each direction, as the text prints it.
"""
from math import cos, pi, sin

import kit
from landing import BOATS, CREAM, DARK, GOLD, INK, RUST, boat, crate, crown, duck, emblem, foam, tally, waves
from sheet import Sheet, both

RING = list(BOATS)                                                                 # the way of the arrow
SPOTS = [(320, 130), (535, 205), (535, 345), (320, 410), (105, 345), (105, 205)]
TABLE = dict(red=('pink', 'blue'), blue=('red', 'yellow'), yellow=('blue', 'white'), white=('yellow', 'purple'), purple=('white', 'pink'), pink=('purple', 'red'))
assert len(RING) == len(SPOTS) == 6
for i, first in enumerate(RING):
    for way, last in zip((1, -1), TABLE[first], strict=True):
        walk = [RING[(i + way * j) % 6] for j in range(6)]
        assert sorted(walk) == sorted(RING) and walk[-1] == last                   # all six have a word, and the last one is beside the first one

GAME = dict(there=3, hand=2, here=4)                                               # two things in the hand, but only one word
CRATES, CRATE_WORDS = 7, 5
TALLIES = [('sun', 9), ('moon', 10), ('star', 6)]
SKIPPED = 'white'
ROW = [name for name in BOATS if name != SKIPPED]
HEADS, TAILS = 3, 5
CUSHIONS = ['red', 'blue', 'yellow', 'pink', 'purple', 'ball', 'leaf', 'star', 'drop']
assert CRATES - CRATE_WORDS == 2 and [k for k, n in TALLIES if n == 10] == ['moon'] and len(ROW) == 5
assert HEADS + TAILS == 8 and len(set(CUSHIONS)) == 9 and sum(GAME.values()) == 9


def mark(name):
    """The sign on a cushion."""
    line = f'stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"'
    extra = {
        'ball': f'<circle r="12" fill="#5f9e78" {line}/><path d="M-11 -4 Q0 3 11 -4" fill="none" stroke="#fff" stroke-width="4"/>',
        'leaf': f'<path d="M-12 10 C-14 -8 2 -14 13 -11 C14 2 6 14 -12 10 Z M-12 10 L6 -5" fill="#6fa564" {line}/>',
        'star': f'<path d="M0 -14 L4 -4.500 L14 -4 L6 3 L9 13 L0 7 L-9 13 L-6 3 L-14 -4 L-4 -4.500 Z" fill="{GOLD}" {line}/>',
        'drop': f'<path d="M0 -14 C4 -5 10 0 10 6 A10 9 0 0 1 -10 6 C-10 0 -4 -5 0 -14 Z" fill="#7fb7d6" {line}/>',
    }
    return extra[name] if name in extra else emblem(name)


def dotted(s, d, colour=RUST, width=4):
    s.path(d, stroke=colour, width=width, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 9"')


def bubble(s, x, y, word, size=22):
    w = 28 + 14 * len(word)
    s.rect(x - w / 2, y - 20, w, 36, '#fff', INK, 2, r=18)
    s.text(x, y + 6, word, size=size, bold=True)


def tail(x, y, k=1.0):
    """A duck that dives: only its tail and its feet stand out of the water."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M9 -30 L13 -46 M-5 -34 L-6 -50" stroke="#e58a2e" stroke-width="4"/>'
            '<path d="M13 -46 l11 -3 l-5 -7 l-9 4 Z M-6 -50 l10 -5 l-7 -6 l-8 5 Z" fill="#e58a2e"/><path d="M-26 0 C-26 -22 -14 -38 -2 -58 C4 -40 24 -24 24 0 Z" fill="#f6e7b0"/><path d="M-6 -44 L-2 -58 L3 -44" fill="none"/></g>'
            f'<path d="M{x - 38} {y} q10 -7 19 0 t19 0 t19 0 t19 0" fill="none" stroke="#fff" stroke-width="3.400" stroke-linecap="round"/>')


def things(kind, x, y):
    """Large things from a room, each about 50 wide, with the middle at (x, y)."""
    g = {
        'ball': '<circle r="24" fill="#cf4a3c"/><path d="M-22 -8 Q0 6 22 -8" fill="none" stroke="#fff" stroke-width="6"/>',
        'block': '<rect x="-22" y="-22" width="44" height="44" rx="4" fill="#edc03e"/><path d="M-10 10 V-8 L0 -14 L10 -8 V10 Z" fill="#fffaf0"/>',
        'sock': '<path d="M-16 -28 H8 V2 C8 8 28 12 27 22 C26 30 2 29 -8 25 C-18 21 -16 8 -16 2 Z" fill="#3f78b5"/><path d="M-16 -19 H8" stroke="#fff" stroke-width="5"/>',
        'cup': '<path d="M18 -8 C38 -10 36 14 16 10" fill="none" stroke-width="6"/><path d="M-22 -20 L-17 20 Q0 26 17 20 L22 -20 Z" fill="#5f9e78"/><ellipse cy="-20" rx="22" ry="6" fill="#dfeee4"/>',
        'potato': '<path d="M-28 4 C-30 -18 -6 -24 8 -20 S34 -10 30 7 S4 23 -10 20 S-27 17 -28 4 Z" fill="#b98f5e"/><path d="M-12 -6 h4 M8 -9 h4 M2 8 h4" stroke-width="2.6"/>',
        'lemon': '<path d="M-30 0 C-24 -4 -20 -20 0 -20 S24 -4 30 0 C24 4 20 20 0 20 S-24 4 -30 0 Z" fill="#f3d45b"/>',
        'shoe': '<path d="M-28 18 V-16 H-8 C-4 0 26 -4 28 12 V18 Z" fill="#8161ab"/><path d="M-28 18 H28" stroke-width="6"/><path d="M-6 -6 l8 -5 M0 0 l8 -5" stroke="#fff"/>',
        'book': '<path d="M-26 -18 L22 -22 L26 16 L-22 20 Z" fill="#c9774a"/><path d="M-12 -8 L10 -10" stroke="#fff" stroke-width="5"/>',
        'sponge': '<path d="M-27 -11 L24 -16 L28 11 L-23 16 Z" fill="#ee9dba"/><path d="M-14 -3 h.1 M0 2 h.1 M12 -6 h.1 M16 4 h.1 M-8 8 h.1" stroke="#c46f8f" stroke-width="5"/>',
    }[kind]
    return f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{g}</g>'


TEXT = {
    'en': dict(words='one two three four five six seven'.split(), here='here', there='there', ring='Six boats lie in a ring round a red buoy, and an arrow shows one way round', game='Two towels with things on them. Two things are on the way from one towel to the other, and there is one word over them',
               crown='A strip of yellow paper with points and a name, and beside it the cat, who wears it as a crown', crates='A row of crates and some words. Dotted lines lead from the words to crates',
               tallies='Three boards with chalk strokes: one has a sun, one a moon and one a star', skip='Six boats in a row. The dotted jumps go over the white one', ducks='Ducks on the water. Of some one sees the head, and of some only the tail', cushions='Cushions in a ring, each with a sign, and an arrow that begins at the heart'),
    'vi': dict(words='một hai ba bốn năm sáu bảy'.split(), here='bên này', there='bên kia', ring='Sáu chiếc thuyền xếp vòng tròn quanh một chiếc phao đỏ, mũi tên chỉ một chiều đi', game='Hai chiếc khăn có đồ vật ở trên. Hai món đang trên đường sang khăn bên kia, phía trên chỉ có một số',
               crown='Một dải giấy vàng cắt nhọn có ghi tên, bên cạnh là chú mèo đội dải giấy ấy làm vương miện', crates='Một dãy thùng gỗ và mấy số đếm. Đường chấm nối từ số đến thùng',
               tallies='Ba tấm bảng có vạch phấn: bảng mặt trời, bảng mặt trăng và bảng ngôi sao', skip='Sáu chiếc thuyền xếp hàng. Các bước nhảy vượt qua thuyền trắng', ducks='Đàn vịt trên mặt nước. Có con thấy đầu, có con chỉ thấy đuôi', cushions='Những chiếc đệm xếp vòng tròn, mỗi chiếc có một hình, mũi tên bắt đầu từ hình trái tim'),
}


def draw(lang, t, num):
    s = Sheet(640, 470)
    s.rect(0, 0, 640, 470, '#9dcbd8')
    waves(s, ((60, 60), (470, 70), (210, 250), (400, 300), (30, 440), (560, 440), (210, 60)))
    for (x, y), name in sorted(zip(SPOTS, RING, strict=True)):
        s.add(boat(name, x, y, k=.85), foam(x, y, 44))
    s.add(f'<path d="M293 290 Q320 300 347 290 L338 262 H302 Z" fill="#cf4a3c" stroke="{INK}" stroke-width="2"/><path d="M320 262 V238" stroke="{INK}" stroke-width="4"/><circle cx="320" cy="234" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>')
    s.path('M265 218 Q320 176 378 214', stroke=RUST, width=6, opacity=0, extra='stroke-linecap="round"')
    s.poly([(394, 228), (367, 222), (383, 203)], fill=RUST, stroke=RUST, width=1)
    s.save('01', lang, t['ring'])

    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f3e6cf')
    for x, colour, word in ((30, '#bcd9ea', 'here'), (430, '#cfe3c0', 'there')):
        s.rect(x, 90, 240, 240, colour, DARK, 2.5, r=10)
        s.line(x + 12, 102, x + 228, 102, '#fff', 4)
        s.line(x + 12, 318, x + 228, 318, '#fff', 4)
        s.text(x + 120, 72, t[word], size=28, bold=True)
    kinds = ['potato', 'book', 'cup', 'shoe', 'ball', 'sock', 'block', 'lemon', 'sponge']
    places = [(95, 155), (205, 175), (100, 265), (210, 272), (325, 190), (385, 215), (495, 160), (600, 195), (530, 272)]
    assert len(kinds) == len(places) == sum(GAME.values()) and sum(x < 270 for x, _ in places) == GAME['here'] and sum(x > 430 for x, _ in places) == GAME['there']
    for kind, (x, y) in zip(kinds, places, strict=True):
        s.add(things(kind, x, y))
    bubble(s, 352, 118, t['words'][GAME['there']], 26)
    dotted(s, 'M285 268 Q352 298 408 272')
    s.poly([(424, 262), (400, 262), (408, 280)], fill=RUST, stroke=RUST, width=1)
    s.save('02', lang, t['game'])

    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#faf3e3')
    zig = [(40, 220)] + [(40 + 30 * i, 130 if i % 2 else 168) for i in range(13)] + [(400, 220)]
    s.poly(zig, fill=GOLD, stroke=DARK, width=3)
    s.add(f'<path d="M376 158 V220" stroke="{DARK}" stroke-width="2.400" stroke-dasharray="7 6"/>')
    s.text(205, 209, 'Euclid', size=38, bold=True)
    s.add(kit.cat(560, 276, 2.5, '#26241f', -1), crown(551, 151, 2.1))
    s.save('03', lang, t['crown'])

    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#f6efe0')
    s.rect(0, 210, 700, 40, '#b98f5e')
    hit = [0, 1, 3, 4, 6]
    assert len(hit) == CRATE_WORDS and max(hit) < CRATES
    for i in range(CRATES):
        s.add(crate(40 + 92 * i, 210, 1.35))
    for i, c in enumerate(hit):
        x, x2 = 120 + 115 * i, 71 + 92 * c
        dotted(s, f'M{x} 66 L{x2} 138')
        bubble(s, x, 46, t['words'][i], 24)
    s.save('04', lang, t['crates'])

    s = Sheet(700, 240)
    s.rect(0, 0, 700, 240, '#f6efe0')
    for i, (sign, n) in enumerate(TALLIES):
        x = 20 + 226 * i
        s.rect(x, 24, 208, 190, '#5a5148', DARK, 5, r=6)
        k = 1.15
        wide = (82 + (62 if n == 10 else 14 * (n - 5) - 6)) * k
        s.add(tally(x + 104 - wide / 2, 42, n, k))
        face = {'sun': f'<g transform="scale(1.700)">{emblem("yellow")}</g>', 'moon': '<path d="M5 -20 A20 20 0 1 0 16 13 A16 16 0 0 1 5 -20 Z" fill="#dfe7ea"/>', 'star': f'<g transform="scale(1.500)">{mark("star")}</g>'}[sign]
        s.add(f'<g transform="translate({x + 104} 164)">{face}</g>')
    s.save('05', lang, t['tallies'])

    s = Sheet(700, 240)
    s.rect(0, 0, 700, 240, '#9dcbd8')
    waves(s, ((30, 50), (590, 40), (180, 24)))
    at = {name: (75 + 110 * i, 190) for i, name in enumerate(BOATS)}
    for name, (x, y) in at.items():
        s.add(boat(name, x, y), foam(x, y, 48))
    for a, b in zip(ROW, ROW[1:], strict=False):
        x1, x2 = at[a][0], at[b][0]
        dotted(s, f'M{x1} 96 Q{(x1 + x2) / 2} {60 if x2 - x1 < 150 else 10} {x2} 96', width=4.6)
    for name in ROW:
        s.dot(at[name][0], 97, CREAM, 8)
        s.dot(at[name][0], 97, RUST, 5.5)
    s.save('06', lang, t['skip'])

    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#9dcbd8')
    spots = [('head', 90, 110), ('tail', 240, 100), ('tail', 400, 120), ('head', 560, 104), ('tail', 150, 236), ('tail', 320, 244), ('head', 470, 246), ('tail', 620, 236)]
    assert sum(k == 'head' for k, *_ in spots) == HEADS and sum(k == 'tail' for k, *_ in spots) == TAILS
    waves(s, ((20, 40), (300, 36), (640, 50), (30, 180), (500, 170), (240, 180)))
    for kind, x, y in spots:
        s.add(tail(x, y, 1.15) if kind == 'tail' else duck(x, y, 1.15, 1 if x < 300 else -1) + f'<path d="M{x - 42} {y} q10 -7 21 0 t21 0 t21 0 t21 0" fill="none" stroke="#fff" stroke-width="3.400" stroke-linecap="round"/>')
    s.save('07', lang, t['ducks'])

    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#e9dcc3')
    for i, name in enumerate(CUSHIONS):
        a = -pi / 2 + 2 * pi * i / len(CUSHIONS)
        x, y = 350 + 255 * cos(a), 206 + 146 * sin(a)
        s.add(f'<g transform="translate({x:.1f} {y:.1f})"><path d="M-36 -30 Q0 -24 36 -30 Q30 0 36 30 Q0 24 -36 30 Q-30 0 -36 -30 Z" fill="#fffaf0" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"/><g transform="scale(1.500)">{mark(name)}</g></g>')
    s.path('M350 122 Q440 124 488 170', stroke=RUST, width=6, opacity=0, extra='stroke-linecap="round"')
    s.poly([(502, 188), (476, 176), (495, 160)], fill=RUST, stroke=RUST, width=1)
    s.add(kit.person('alice', 350, 268, 1.05, 1, 20))
    s.save('08', lang, t['cushions'])


both(draw, TEXT)
