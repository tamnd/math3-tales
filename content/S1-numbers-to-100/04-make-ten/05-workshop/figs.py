"""Pictures of the workshop of "Some Here, Some There": the play, the game, the rings of string, eight puzzles and the pairs of ten."""
import kit
from landing import DARK, INK, duck, ferry, goose, head, meadow, whole_and_parts
from sheet import Sheet, both

TEN = 10
PAIRS = [(10, 0), (9, 1), (8, 2), (7, 3), (6, 4), (5, 5)]
assert all(a + b == TEN for a, b in PAIRS)
PLAY = (4, 2)                                        # sun and shade in the still picture, as the play begins
GAME = dict(out=6, hidden=4, ticks=[(9, 1), (7, 3)])
assert sum(PLAY) == 6 and TEN == GAME['out'] + GAME['hidden']
GEESE = dict(left=[(60, 226, .6, 1), (178, 258, .64, -1), (62, 346, .74, 1), (196, 380, .76, 1)],
             right=[(492, 226, .6, -1), (618, 232, .6, 1), (560, 306, .68, -1), (486, 392, .76, 1), (640, 384, .76, -1)])
assert len(GEESE['left']) == 4 and len(GEESE['right']) == 5
RINGS = dict(whole=8, left=6)                        # the right one is the question: 2
PEARS = [(5, 0), (4, 1), (2, 3), (1, 4), (0, 5)]     # sun and shade; (3, 2) has blown away
assert all(a + b == 5 for a, b in PEARS) and (3, 2) not in PEARS and len(PEARS) == 5
PEOPLE, FREE = (7, 9, 5), (1, 5, 3)                  # the ferries from left to right, and the boards below them
assert sorted(TEN - n for n in PEOPLE) == sorted(FREE) and all(TEN - a != b for a, b in zip(PEOPLE, FREE, strict=True))
CARDS = (7, 2, 9, 5, 4, 1, 8, 3, 6)
assert sorted(CARDS) == list(range(1, 10)) and [n for n in CARDS if TEN - n not in CARDS or 2 * n == TEN] == [5]
DUCKS, IN_GRASS = 9, [(70, 262, .8, 1), (186, 214, .74, -1), (292, 276, .8, 1), (120, 352, .86, -1), (246, 372, .86, 1), (392, 352, .86, 1)]
assert DUCKS - len(IN_GRASS) == 3
WRONG = dict(whole=4, left=6, right=10)              # Oliver's rings: 10 belongs above
assert WRONG['left'] + WRONG['whole'] == WRONG['right']
BUNS = (5, 3)                                        # the third plate has the napkin over it: 2
assert TEN - sum(BUNS) == 2

SUNNY, SHADY = ('#f8cf78', '#bd7a22'), ('#a85a24', '#5c2f12')
COATS = ('#cf4a3c', '#3f78b5', '#5f8f5b', '#8161ab', '#edc03e', '#4a5560')   # hats and coats as in 4.3

TEXT = {
    'en': dict(
        t1='A row of pumpkins beside a wall. A dark shadow with a question mark covers the last ones, and the cat Euclid sits on the next one in the sun',
        t2='A table with potatoes, a crumpled cloth that covers some of them, and a list with six pairs of numbers',
        t3='Three rings of string with a knot on each. Potatoes lie in the large ring, and the two small rings are empty',
        t4='The wall from its end. Geese stand on the left and on the right of it',
        t5='Three rings of rope. In the large one stands 8, in the left one 6, in the right one a question mark',
        t6='Five strips of paper, one below the other, with light and dark pears',
        t7='Three ferries from above with passengers, and below them three boards',
        t8='Nine cards with the numbers 1 to 9, mixed up',
        t9='Ducklings in the grass in front of the duck house. The door is shut',
        t10='Three rings of rope. In the large one stands 4, and in the small ones stand 6 and 10',
        t11='Three plates. Buns lie on two of them, and a napkin covers the third one',
        t12='Two rows of numbers. Above: 10, 9, 8, 7, 6, 5. Below: 0, 1, 2, 3, 4, 5',
        free='free'),
    'vi': dict(
        t1='Một hàng bí cạnh bức tường. Bóng râm có dấu hỏi che mấy quả cuối hàng, mèo Euclid ngồi trên quả kế tiếp còn nắng',
        t2='Mặt bàn có khoai tây, chiếc khăn nhăn che mấy củ, và một danh sách sáu cặp số',
        t3='Ba vòng dây, mỗi vòng một nút thắt. Khoai tây nằm trong vòng lớn, hai vòng nhỏ còn trống',
        t4='Bức tường nhìn từ chỗ hết tường. Bên trái và bên phải đều có ngỗng',
        t5='Ba vòng dây thừng. Vòng lớn ghi 8, vòng trái ghi 6, vòng phải có dấu hỏi',
        t6='Năm băng giấy xếp từ trên xuống, trên đó vẽ những quả lê sáng và tối',
        t7='Ba con đò nhìn từ trên xuống, có khách ngồi, bên dưới là ba tấm bảng',
        t8='Chín tấm thẻ ghi các số từ 1 đến 9, xếp lộn xộn',
        t9='Vịt con trên cỏ trước chuồng vịt. Cửa đã đóng',
        t10='Ba vòng dây thừng. Vòng lớn ghi 4, hai vòng nhỏ ghi 6 và 10',
        t11='Ba cái đĩa. Hai đĩa có bánh, đĩa thứ ba có khăn che',
        t12='Hai dòng số. Dòng trên: 10, 9, 8, 7, 6, 5. Dòng dưới: 0, 1, 2, 3, 4, 5',
        free='chỗ trống'),
}


def pumpkin(x, y, k=1.0, shade=False):
    """The pumpkin of 4.2."""
    fill, edge = SHADY if shade else SUNNY
    g = (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{edge}" stroke-width="2.4" stroke-linejoin="round"><path d="M-3 -46 Q-4 -58 6 -60 L10 -54 Q4 -52 5 -45 Z" fill="#5f8f5b"/>'
         f'<ellipse cx="-20" cy="-24" rx="16" ry="21" fill="{fill}"/><ellipse cx="20" cy="-24" rx="16" ry="21" fill="{fill}"/><ellipse cx="0" cy="-24" rx="17" ry="24" fill="{fill}"/>')
    return g + ('' if shade else '<path d="M-24 -36 q3 -5 8 -5" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".85"/>') + '</g>'


def pear(x, y, shade=False):
    fill, edge = SHADY if shade else ('#d9e27a', '#7f8f2c')
    return (f'<g transform="translate({x} {y})" stroke="{edge}" stroke-width="2.2"><path d="M0 -44 Q2 -54 9 -57" fill="none" stroke="#7a5a2c" stroke-width="3.5" stroke-linecap="round"/>'
            f'<path d="M0 -46 Q10 -46 11 -32 Q13 -24 20 -18 Q26 0 0 2 Q-26 0 -20 -18 Q-13 -24 -11 -32 Q-10 -46 0 -46 Z" fill="{fill}"/></g>')


def potato(x, y, turn=0, k=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M-38 2 Q-36 -26 -6 -25 Q30 -30 38 -4 Q40 24 8 25 Q-34 30 -38 2 Z" fill="#c99a5b" stroke="#7a5a2c" stroke-width="2.5"/>'
            '<path d="M-18 -8 h5 M8 -12 h5 M16 8 h5 M-10 12 h5" stroke="#7a5a2c" stroke-width="3.5" stroke-linecap="round"/></g>')


def bun(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="#8f5a1f" stroke-width="2" stroke-linejoin="round"><path d="M-19 9 Q-23 -14 0 -16 Q23 -14 19 9 Q0 15 -19 9 Z" fill="#e0a04a"/>'
            '<path d="M-9 -9 L-5 1 M1 -11 L4 0 M10 -8 L13 1" fill="none" stroke="#fbe3b4" stroke-width="2.6" stroke-linecap="round"/></g>')


def string_ring(s, x, y, rx, ry, colour):
    """A ring of string with a knot at its top."""
    s.add(f'<g fill="none" stroke="{colour}" stroke-width="7" stroke-linecap="round"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/><path d="M{x} {y - ry} q-22 -4 -30 -24 M{x} {y - ry} q20 -2 32 -20" stroke-width="5"/></g>'
          f'<circle cx="{x}" cy="{y - ry}" r="9" fill="{colour}"/>')


def table(s):
    s.rect(0, 0, s.w, s.h, '#dcbb8c')
    for y in range(64, int(s.h), 76):
        s.line(0, y, s.w, y, '#c9a06c', 2)


def person(x, y, k, number, first=0):
    """Somebody from above, as in 4.3: two shoulders, a nose and a hat with a brim."""
    hat, coat = COATS[(number + first) % 6], COATS[(number + first + 2 + number % 2) % 6]
    return (f'<g transform="translate({x:.1f} {y - 3 * k:.1f}) scale({k})" stroke="{INK}" stroke-width="1.5"><path d="M-22 4 Q-22 -8 -10 -8 H10 Q22 -8 22 4 Q22 13 14 13 H-14 Q-22 13 -22 4 Z" fill="{coat}"/>'
            f'<path d="M-4 11 Q0 21 4 11 Z" fill="{kit.SKIN}"/></g>' + head(x, y - 4 * k, .8 * k, colour=hat))


def crumpled(s, x, y):
    """A cloth 250 x 140 that lies in folds, so that its bumps do not tell how many potatoes are below it."""
    s.add(f'<g transform="translate({x} {y})" stroke-linejoin="round" stroke-linecap="round"><path d="M6 22 Q34 -10 66 8 Q92 -14 124 4 Q158 -12 184 8 Q222 -8 246 22 Q262 52 244 76 Q262 112 232 130 Q204 148 176 132 Q146 152 114 134 Q84 150 54 132 Q14 140 4 108 Q-12 80 6 58 Q-6 40 6 22 Z" fill="#f4f1ea" stroke="{DARK}" stroke-width="2.5"/>'
          '<path d="M14 40 Q46 20 72 36 T128 26 T190 36 T240 34 M10 104 Q44 124 74 106 T134 114 T190 104 T242 108" fill="none" stroke="#cf4a3c" stroke-width="4.5"/>'
          '<path d="M66 8 Q58 44 88 62 Q62 82 54 130 M124 4 Q136 40 112 70 Q142 92 114 134 M184 8 Q166 48 196 72 Q168 96 176 132 M20 66 Q44 60 58 74 M212 56 Q226 72 218 92" fill="none" stroke="#a9a293" stroke-width="3"/></g>')


def rings_with(s, numbers):
    s.rect(0, 0, s.w, s.h, '#abc98d')
    at = whole_and_parts(s, 0, 8)
    for name, words in numbers.items():
        x, y = at[name]
        s.text(x, y + 32, words, INK, size=92, bold=True)


def draw(lang, t, num):
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#abc98d')
    sun, shade = PLAY
    at = [64 + 98 * i for i in range(sun + shade)]
    s.add(*(pumpkin(x, 206, 1.2) for x in at[:sun]))
    edge = at[sun] - 49
    s.rect(614, 92, 90, 124, '#cfc6b4', '#8b8271', 2.5)
    for i, y in enumerate((123, 154, 185)):
        s.line(614, y, 704, y, '#8b8271', 1.6)
        s.line(646 + 24 * (i % 2), y - 29, 646 + 24 * (i % 2), y - 2, '#8b8271', 1.6)
    s.path(f'M614 92 H{edge + 12} L{edge} 226 H614 Z', fill='#3d4f38')
    s.text((edge + 614) / 2, 190, '?', '#fffdf7', size=90, bold=True)
    s.add(kit.cat(at[sun - 1], 152, 1, '#26241f', -1))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 380)
    table(s)
    places = [(96, 70), (190, 54), (290, 78), (90, 158), (196, 140), (300, 166)]
    assert len(places) == GAME['out']
    for i, (x, y) in enumerate(places):
        s.add(potato(x, y, (-12, 20, 6, 14, -18, 8)[i], .95))
    crumpled(s, 70, 214)
    s.rect(420, 20, 250, 340, '#fffdf7', '#8a8a8a', 2, r=4)
    for i, (a, b) in enumerate(PAIRS):
        y = 66 + i * 54
        s.text(486, y, a, size=34, bold=True)
        s.text(560, y, b, size=34, bold=True)
        s.line(522, y - 26, 522, y + 4, '#8a8a8a', 2)
        if (a, b) in GAME['ticks']:
            s.path(f'M604 {y - 12} L614 {y} L636 {y - 28}', stroke='#c2410c', width=6, opacity=0, extra='stroke-linecap="round" stroke-linejoin="round"')
    s.save('02', lang, t['t2'])

    s = Sheet(700, 470)
    table(s)
    string_ring(s, 350, 148, 262, 112, '#cf4a3c')
    string_ring(s, 190, 372, 140, 74, '#3f78b5')
    string_ring(s, 510, 372, 140, 74, '#3f78b5')
    heap = [(198 + 76 * i, 112 + 6 * (i % 2)) for i in range(5)] + [(192 + 80 * i, 186 - 6 * (i % 2)) for i in range(5)]
    assert len(heap) == TEN
    for i, (x, y) in enumerate(heap):
        s.add(potato(x, y, (-10, 12, 4, -14, 8)[i % 5], .78))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 410)
    meadow(s, 100)
    s.poly([(296, 176), (404, 176), (368, 112), (332, 112)], '#ded6c6', '#8b8271', 2.5)
    s.rect(296, 176, 108, 214, '#cfc6b4', '#8b8271', 2.5)
    for i, y in enumerate((176, 219, 262, 305, 348)):
        if i:
            s.line(296, y, 404, y, '#8b8271', 1.6)
        for x in ((326, 376) if i % 2 == 0 else (350,)):
            s.line(x, y + 2, x, y + 40, '#8b8271', 1.6)
    for side in GEESE.values():
        s.add(*(goose(*g) for g in side))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 400)
    rings_with(s, {**RINGS, 'right': '?'})
    s.save('05', lang, t['t5'])

    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#abc98d')
    for i, (sun, shade) in enumerate(PEARS):
        y = 12 + 93 * i
        s.rect(110, y, 480, 82, '#fffdf7', '#8a8a8a', 1.5, r=4)
        s.add(*(pear(166 + 92 * j, y + 71, j >= sun) for j in range(sun + shade)))
    s.save('06', lang, t['t6'])

    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#9dcbd8')
    for i, (sit, free) in enumerate(zip(PEOPLE, FREE, strict=True)):
        x = 14 + 230 * i
        ferry(s, x, 20, .64, taken=range(1, sit + 1), passenger=lambda x, y, k, n, first=2 * i: person(x, y, k, n, first))
        s.dot(x + 104, 148, INK, 7)
        s.dot(x + 104, 208, INK, 7)
        s.rect(x + 20, 222, 168, 92, '#3f4a4d', DARK, 6, r=6)
        s.text(x + 104, 274, free, '#fffdf7', size=46, bold=True)
        s.text(x + 104, 302, t['free'], '#fffdf7', size=24, bold=True)
    s.save('07', lang, t['t7'])

    s = Sheet(700, 300)
    table(s)
    for i, n in enumerate(CARDS):
        x, y = (54 + 125 * i, 24) if i < 5 else (116 + 125 * (i - 5), 162)
        s.add(f'<g transform="rotate({(-4, 3, -2, 4, -3, 3, -4, 2, 4)[i]} {x + 46} {y + 56})"><rect x="{x}" y="{y}" width="92" height="114" rx="9" fill="#fffdf7" stroke="{INK}" stroke-width="2.5"/>'
              f'<text x="{x + 46}" y="{y + 80}" text-anchor="middle" font-size="68" font-weight="700" fill="{INK}">{n}</text><path d="M{x + 28} {y + 96} H{x + 64}" stroke="{INK}" stroke-width="4"/></g>')
    s.save('08', lang, t['t8'])

    s = Sheet(700, 400)
    meadow(s, 110)
    s.add(f'<g transform="translate(566 268) scale(1.35)" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"><rect x="-62" y="-80" width="124" height="80" fill="#b98f5e"/><path d="M-80 -76 L0 -138 L80 -76 Z" fill="#dcc177"/>'
          '<path d="M-26 0 V-34 Q-26 -60 0 -60 Q26 -60 26 -34 V0 Z" fill="#8a6238"/><path d="M-9 -56 V0 M9 -56 V0" stroke="#5b4327" stroke-width="2"/><circle cx="17" cy="-26" r="3" fill="#f2c230" stroke="none"/></g>')
    s.add(*(duck(x, y, k, look, '#f8d94a') for x, y, k, look in IN_GRASS))
    s.save('09', lang, t['t9'])

    s = Sheet(700, 400)
    rings_with(s, WRONG)
    s.save('10', lang, t['t10'])

    s = Sheet(700, 240)
    table(s)
    for i in range(3):
        x = 122 + 228 * i
        s.add(f'<ellipse cx="{x}" cy="124" rx="104" ry="84" fill="#fffdf7" stroke="{INK}" stroke-width="2.5"/><ellipse cx="{x}" cy="124" rx="80" ry="62" fill="none" stroke="#9dbcd0" stroke-width="3"/>')
    spots = {5: [(-44, -22), (4, -34), (48, -12), (-26, 24), (28, 28)], 3: [(-34, -18), (34, -20), (0, 28)]}
    for i, n in enumerate(BUNS):
        assert len(spots[n]) == n
        s.add(*(bun(122 + 228 * i + a, 124 + b, 1.05) for a, b in spots[n]))
    s.path('M486 74 Q578 40 668 76 Q680 126 664 176 Q576 206 490 176 Q476 126 486 74 Z', fill='#c9dbe6', stroke=INK, width=2.5)
    s.path('M506 92 Q578 62 648 92 M506 160 Q578 184 646 160', stroke='#fff', width=6, opacity=0)
    s.save('11', lang, t['t11'])

    s = Sheet(700, 250)
    for i, pair in enumerate(PAIRS):
        x = 14 + 113 * i
        for y, n, fill, colour in ((12, pair[0], '#fffdf7', INK), (128, pair[1], '#3f4a4d', '#fffdf7')):
            s.rect(x, y, 107, 110, fill, INK, 2.5, r=8)
            s.text(x + 53, y + 78, n, colour, size=64, bold=True)
    s.save('12', lang, t['t12'])


both(draw, TEXT)
