"""The pictures of S1 1.2: six boats, three counts that end on three different boats, and one rope round all of them.

The boats are data: BOATS has each boat once, and each count is a list of their names. The asserts compare them with the words of the tale.
"""
from math import cos, pi, sin

import kit
from sheet import Sheet, both

INK, CREAM, GOLD, WOOD, DARK = '#3b3a36', '#fffaf0', '#f2c230', '#b98f5e', '#8a6238'
BOATS = dict(red='#cf4a3c', blue='#3f78b5', yellow='#edc03e', white='#ffffff', purple='#8161ab', pink='#ee9dba')
NUMBER_WORDS = 'one two three four five six'.split()

ROW = {name: (100 + 100 * i, 322) for i, name in enumerate(BOATS)}                 # at the landing, from the lighthouse to the oak
MIXED = dict(yellow=(108, 296), blue=(318, 292), pink=(534, 296), purple=(212, 364), white=(426, 366), red=(630, 370))  # after the cat
OLIVER = ['red', 'blue', 'yellow', 'white', 'purple', 'pink']
ALICE = OLIVER[::-1]
MIDDLE = ['white', 'red', 'pink', 'blue', 'purple', 'yellow']

assert len(BOATS) == len(NUMBER_WORDS) == 6
for count in (OLIVER, ALICE, MIDDLE):
    assert sorted(count) == sorted(BOATS)                                          # one word for each boat, no boat left out
assert (OLIVER[-1], ALICE[-1], MIDDLE[-1]) == ('pink', 'red', 'yellow')            # the last word lands on three different boats
assert set(ROW) == set(MIXED) == set(BOATS) and not set(ROW.values()) & set(MIXED.values())

MAST = 84


def emblem(name):
    """Each sail has a sign, so that a child who mixes up two colours can still tell the boats apart."""
    c = '#7d8790' if name == 'white' else BOATS[name]
    return {
        'red': f'<path d="M0 8 C-16 -4 -8 -14 0 -6 C8 -14 16 -4 0 8 Z" fill="{c}"/>',
        'blue': f'<path d="M-11 0 C-5 -8 5 -8 9 0 C5 8 -5 8 -11 0 Z M7 0 L15 -6 V6 Z" fill="{c}"/><circle cx="-5" cy="-1.5" r="1.5" fill="#fff"/>',
        'yellow': f'<circle r="6" fill="{c}"/>' + ''.join(f'<line x1="{8.5 * cos(k * pi / 4):.1f}" y1="{8.5 * sin(k * pi / 4):.1f}" x2="{12 * cos(k * pi / 4):.1f}" y2="{12 * sin(k * pi / 4):.1f}" '
                                                          f'stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>' for k in range(8)),
        'white': f'<path d="M-11 -4 Q-5 -11 0 -2 Q5 -11 11 -4 Q5 -6 0 4 Q-5 -6 -11 -4 Z" fill="{c}"/>',
        'purple': f'<path d="M3 -11 A11 11 0 1 0 9 7 A9 9 0 0 1 3 -11 Z" fill="{c}"/>',
        'pink': ''.join(f'<circle cx="{6.5 * cos(k * 2 * pi / 5 - pi / 2):.1f}" cy="{6.5 * sin(k * 2 * pi / 5 - pi / 2):.1f}" r="4.6" fill="{c}"/>' for k in range(5)) + f'<circle r="3.4" fill="{GOLD}"/>',
    }[name]


def boat(name, x, y, turn=0):
    """A boat with its water line at y. The top of the mast is at (x, y - MAST)."""
    c, edge = BOATS[name], DARK if name != 'white' else '#7d8790'
    return (f'<g transform="translate({x} {y}) rotate({turn})"><path d="M0 4 V{-MAST}" stroke="{DARK}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M4 -76 Q46 -46 36 -12 H4 Z" fill="{CREAM}" stroke="{edge}" stroke-width="1.5" stroke-linejoin="round"/>'
            f'<path d="M-4 -66 Q-24 -36 -26 -12 H-4 Z" fill="{c}" stroke="{edge}" stroke-width="1.5" stroke-linejoin="round" opacity=".85"/>'
            f'<g transform="translate(20 -33)">{emblem(name)}</g>'
            f'<path d="M-42 -4 H42 Q36 22 22 22 H-22 Q-36 22 -42 -4 Z" fill="{c}" stroke="{edge}" stroke-width="2" stroke-linejoin="round"/>'
            f'<path d="M-40 3 H40" stroke="#fff" stroke-width="2.5" opacity=".65"/></g>')


def foam(x, y, w=52):
    """A little water in front of a hull."""
    return f'<path d="M{x - w} {y + 20} q{w / 4} -7 {w / 2} 0 t{w / 2} 0 t{w / 2} 0 t{w / 2} 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".9"/>'


def crown(x, y, s=1.0, turn=0):
    """The paper crown; (x, y) is the middle of its lower edge."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({s})"><path d="M-19 0 L-23 -24 L-11 -12 L0 -30 L11 -12 L23 -24 L19 0 Z" fill="{GOLD}" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<path d="M-17 -5 H17" stroke="{DARK}" stroke-width="1.6" stroke-dasharray="4 3"/></g>')


def harbour(s, sun=(590, 60), ends=True):
    """Sky, hills, water and the landing. ends: the lighthouse at the left end and the oak at the right end."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(f'<circle cx="{sun[0]}" cy="{sun[1]}" r="26" fill="#fbdc86"/>')
    for x, y, k in ((250, 48, 1), (430, 76, .7)):
        s.add(f'<g transform="translate({x} {y}) scale({k})" fill="#fff"><ellipse rx="44" ry="13"/><ellipse cx="-12" cy="-11" rx="20" ry="14"/><ellipse cx="14" cy="-9" rx="17" ry="11"/></g>')
    s.path('M150 150 Q230 104 310 138 T470 132 T620 150 V160 H150 Z', fill='#c6d9c0')
    s.rect(0, 148, s.w, s.h - 148, '#9dcbd8')
    s.rect(0, 250, s.w, s.h - 250, '#8cc0d0')
    for x, y in ((180, 208), (300, 222), (420, 206), (530, 224), (40, 236), (640, 232), (20, 380), (330, 404), (560, 410), (150, 408)):
        if y < s.h - 6:
            s.path(f'M{x} {y} q8 -6 16 0 t16 0', stroke='#fff', width=2.2, opacity=0, extra='stroke-linecap="round" stroke-opacity=".7"')
    if ends:
        s.path('M0 180 V122 Q60 104 118 160 L124 180 Z', fill='#a9c58f')
        s.path('M700 180 V116 Q630 104 580 160 L574 180 Z', fill='#a9c58f')
        s.path('M14 134 L20 44 H44 L50 134 Z', fill='#fff', stroke=INK, width=2)
        s.path('M17.5 82 H46.5 L48 104 H16 Z', fill='#cf4a3c')
        s.rect(20, 24, 24, 20, '#fbdc86', INK, 2)
        s.path('M14 24 L32 6 L50 24 Z', fill='#cf4a3c', stroke=INK, width=2)
        s.path('M652 138 Q658 100 650 78 H668 Q662 100 672 138 Z', fill=DARK)
        for x, y, r in ((632, 62, 22), (684, 62, 24), (658, 38, 28), (658, 66, 22)):
            s.dot(x, y, '#5f8f5b', r)
        for x, y in ((640, 50), (672, 42), (660, 64), (684, 66)):
            s.dot(x, y, '#7aa86f', 6)
    s.rect(0, 172, s.w, 14, WOOD)
    s.line(0, 172, s.w, 172, DARK, 2)
    for x in range(20, s.w, 60):
        s.line(x, 173, x, 186, DARK, 1.2)
    for x in range(50, s.w, 150):
        s.rect(x - 5, 186, 10, 20, DARK)


def top(place):
    return place[0], place[1] - MAST


def hops(s, hand, places, count, bend):
    """The words as jumps: from the hand to the first mast, from mast to mast, and an arrow where the last word lands.
    bend: how far the first jump swings out to the side."""
    stops = [hand] + [top(places[name]) for name in count]
    assert len(stops) - 1 == len(NUMBER_WORDS)                                     # one jump for each word
    for i, ((x1, y1), (x2, y2)) in enumerate(zip(stops, stops[1:], strict=False), 1):
        last = i == len(stops) - 1
        y1, y2 = (y1 if i == 1 else y1 - 8), y2 - 8
        cx, cy = (x1 + bend, y1 + 14) if i == 1 else ((x1 + x2) / 2, min(y1, y2) - 34)
        s.path(f'M{x1} {y1} Q{cx} {cy} {x2} {y2}', stroke=CREAM, width=8, opacity=0, extra='stroke-linecap="round" stroke-opacity=".85"')
        s.path(f'M{x1} {y1} Q{cx} {cy} {x2} {y2}', stroke='#c2410c', width=3.6, opacity=0, extra='stroke-linecap="round" stroke-dasharray="1 7.5"')
        if last:
            length = ((x2 - cx) ** 2 + (y2 - cy) ** 2) ** .5
            c, d = (x2 - cx) / length, (y2 - cy) / length
            s.poly([(x2 + 5 * c, y2 + 5 * d), (x2 - 20 * c - 9 * d, y2 - 20 * d + 9 * c), (x2 - 20 * c + 9 * d, y2 - 20 * d - 9 * c)], fill='#c2410c', stroke=CREAM, width=2)
        else:
            s.dot(x2, y2, CREAM, 6.5)
            s.dot(x2, y2, '#c2410c', 4.6)


def fleet(s, places, turns=None, cat=False, before=()):
    """All boats, the ones at the back first. cat: Euclid sits in the red boat and has the crown."""
    assert len(places) == 6
    for name, (x, y) in sorted(places.items(), key=lambda item: item[1][1]):
        turn = (turns or {}).get(name, 0)
        s.add(boat(name, x, y, turn), foam(x, y))
        if cat and name == 'red':
            s.add(kit.cat(x - 14, y + 1, .95, '#26241f', -1), crown(x - 17, y - 51, .62, -6))


TEXT = {
    'en': dict(row='Six boats lie in a row along the landing between the lighthouse and the oak tree', first='Six jumps lead from Oliver at the lighthouse over all six boats to the pink one, which wears the paper crown',
               second='Six jumps lead from Alice at the oak tree over all six boats to the red one', cat='The boats have all changed places, and a black cat with the paper crown sits in the red one',
               third='Six jumps start in the middle and lead over all six boats to the yellow one', rope='One long rope goes round all six boats', bucket='The professor fishes, and Alice looks into an empty bucket beside the cat with the crown',
               table='A cup, a spoon, a lemon, a potato, a sponge, a pot lid and a sock lie on a table, and a ring of yellow paper lies on the sock'),
    'vi': dict(row='Sáu chiếc thuyền xếp hàng dọc cầu tàu, giữa ngọn hải đăng và cây sồi', first='Sáu bước nhảy đi từ chỗ Oliver bên hải đăng, qua cả sáu thuyền, tới thuyền hồng đang đội vương miện giấy',
               second='Sáu bước nhảy đi từ chỗ Alice dưới cây sồi, qua cả sáu thuyền, tới thuyền đỏ', cat='Thuyền nào cũng đổi chỗ, và chú mèo đen đội vương miện giấy ngồi trong thuyền đỏ',
               third='Sáu bước nhảy bắt đầu từ giữa, qua cả sáu thuyền, tới thuyền vàng', rope='Một sợi dây dài vòng quanh cả sáu chiếc thuyền', bucket='Giáo sư câu cá, Alice nhìn vào chiếc xô rỗng, bên cạnh là chú mèo đội vương miện',
               table='Cốc, thìa, quả chanh, củ khoai tây, miếng bọt biển, vung nồi và chiếc tất nằm trên bàn, một vòng giấy vàng đặt trên chiếc tất'),
}


def draw(lang, t, num):
    # 1: the boats are home
    s = Sheet(700, 380)
    harbour(s)
    s.add(kit.person('oliver', 84, 172, .82, 1, 15), crown(110, 126, .55), kit.person('alice', 612, 172, .82, -1), kit.cat(350, 172, .8, '#26241f'))
    fleet(s, ROW)
    s.save('01', lang, t['row'])

    # 2: Oliver counts from the lighthouse
    s = Sheet(700, 380)
    harbour(s)
    s.add(kit.person('oliver', 76, 172, .82, 1, -5), kit.person('alice', 612, 172, .82, -1), kit.cat(350, 172, .8, '#26241f'))
    fleet(s, ROW)
    x, y = top(ROW[OLIVER[-1]])
    hops(s, (116, 112), ROW | {'pink': (600, 322 - 28)}, OLIVER, 44)
    s.add(crown(x, y + 7, .95))
    s.save('02', lang, t['first'])

    # 3: Alice counts from the oak
    s = Sheet(700, 380)
    harbour(s)
    s.add(kit.person('oliver', 76, 172, .82, 1), kit.person('alice', 624, 172, .82, -1, -5), kit.cat(350, 172, .8, '#26241f'))
    fleet(s, ROW)
    hops(s, (584, 122), ROW, ALICE, -44)
    s.save('03', lang, t['second'])

    # 4: the cat
    s = Sheet(700, 420)
    harbour(s)
    s.add(kit.person('oliver', 76, 172, .82, 1, 60), kit.person('alice', 612, 172, .82, -1, 50))
    fleet(s, MIXED, dict(yellow=-7, blue=8, pink=-6, purple=7, white=-9, red=5), cat=True)
    for x, y in ((566, 330), (384, 340), (276, 326), (160, 330)):
        for k, (dx, dy) in enumerate(((-12, -14), (0, -20), (12, -14))):
            s.line(x + dx * .5, y + dy * .4, x + dx, y + dy, '#fff', 3.4)
    s.save('04', lang, t['cat'])

    # 5: the third count starts in the middle
    s = Sheet(700, 420)
    harbour(s)
    s.add(kit.person('alice', 352, 172, .82, 1), kit.person('oliver', 392, 172, .82, 1, -30))
    fleet(s, MIXED, cat=True)
    hops(s, (428, 130), MIXED, MIDDLE, 30)
    s.save('05', lang, t['third'])

    # 6: one rope round all of them
    s = Sheet(700, 450)
    harbour(s)
    rope = dict(width=8, opacity=0)
    back, front = 'M20 322 C20 236 130 232 350 232 S690 236 690 322', 'M20 322 C20 412 60 430 200 430 H500 C650 430 690 424 690 322'
    for colour, width, dash in (('#7a5a2c', 9, ''), ('#e9cf97', 5.5, 'stroke-dasharray="9 4"')):
        s.path(back, stroke=colour, **(rope | dict(width=width)), extra=dash)
    s.add(kit.person('oliver', 300, 172, .82, 1, -60), kit.person('alice', 404, 172, .82, -1, -60), kit.cat(520, 172, .9, '#26241f'), crown(522, 126, .6, 6))
    for colour, width, dash in (('#7a5a2c', 9, ''), ('#e9cf97', 5.5, 'stroke-dasharray="9 4"')):
        s.path('M326 146 Q340 200 352 232 Q362 200 378 148', stroke=colour, **(rope | dict(width=width)), extra=dash)
    fleet(s, MIXED)
    for colour, width, dash in (('#7a5a2c', 9, ''), ('#e9cf97', 5.5, 'stroke-dasharray="9 4"')):
        s.path(front, stroke=colour, **(rope | dict(width=width)), extra=dash)
    s.save('06', lang, t['rope'])

    # 7: the professor and his bucket
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#fdeccb')
    s.dot(560, 120, '#f6b65c', 44)
    s.rect(0, 170, 700, 190, '#9dcbd8')
    for x, y in ((470, 210), (590, 236), (520, 290), (630, 320), (440, 336)):
        s.path(f'M{x} {y} q10 -7 20 0 t20 0', stroke='#fff', width=2.6, opacity=0)
    s.rect(0, 272, 400, 20, WOOD)
    s.line(0, 272, 400, 272, DARK, 2.5)
    for x in (40, 160, 280, 384):
        s.rect(x - 8, 292, 16, 68, DARK)
    s.add(kit.person('abel', 330, 272, 1.35, 1, 12))
    s.line(394, 128, 520, 50, DARK, 5)
    s.line(520, 50, 520, 246, INK, 1.4)
    s.dot(520, 250, '#cf4a3c', 8)
    s.add(kit.person('alice', 150, 272, 1.35, 1, -50))
    s.path('M214 214 L222 272 H266 L274 214 Z', fill='#8fa3ad', stroke=INK, width=2.5)
    s.add(f'<ellipse cx="244" cy="214" rx="30" ry="10" fill="#dfe7ea" stroke="{INK}" stroke-width="2.5"/><path d="M214 212 C216 160 272 160 274 212" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    s.add(kit.cat(62, 272, 1.35, '#26241f'), crown(65, 203, .9, 6))
    s.save('07', lang, t['bucket'])

    # 8: now you
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.add('<ellipse cx="350" cy="190" rx="335" ry="130" fill="#dcb98a"/><ellipse cx="350" cy="182" rx="335" ry="130" fill="#ecd2a8"/>')
    things = kitchen()
    assert len(things) == 7 and things[-1][0] == 'sock'
    for _, x, y, svg in things:
        s.add(f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">{svg}</g>')
    s.save('08', lang, t['table'])


def kitchen():
    """Seven things that nobody can mix up. The ring of paper lies on the last one."""
    lid = '<ellipse cx="0" cy="8" rx="52" ry="17" fill="#8fa3ad"/><path d="M-50 4 C-44 -30 44 -30 50 4 C40 16 -40 16 -50 4 Z" fill="#c3d0d6"/><circle cx="0" cy="-27" r="8" fill="#3b3a36"/>'
    return [
        ('cup', 120, 150, '<path d="M28 -14 C56 -18 54 18 24 14" fill="none" stroke-width="7"/><path d="M-30 -28 L-24 28 Q0 36 24 28 L30 -28 Z" fill="#3f78b5"/><ellipse cx="0" cy="-28" rx="30" ry="8" fill="#dbe8f2"/>'),
        ('spoon', 228, 232, '<path d="M-8 2 L66 -18" fill="none" stroke="#3b3a36" stroke-width="10"/><path d="M-8 2 L66 -18" fill="none" stroke="#c98f4e" stroke-width="6"/><ellipse cx="-28" cy="8" rx="25" ry="15" transform="rotate(-15 -28 8)" fill="#c98f4e"/>'),
        ('lemon', 282, 122, '<path d="M-36 0 C-28 -4 -24 -24 0 -24 S28 -4 36 0 C28 4 24 24 0 24 S-28 4 -36 0 Z" fill="#edc03e"/>'),
        ('potato', 392, 180, '<path d="M-36 4 C-40 -22 -8 -30 10 -24 S44 -12 38 8 S4 28 -12 24 S-34 22 -36 4 Z" fill="#b98f5e"/><path d="M-14 -6 h5 M10 -10 h5 M4 8 h5 M22 2 h4" stroke-width="2.6"/>'),
        ('sponge', 424, 274, '<path d="M-40 -10 L34 -18 L42 12 L-34 20 Z" fill="#8fbf7f"/><path d="M-22 -2 h1 M-4 2 h1 M14 -6 h1 M24 4 h1 M-16 10 h1 M6 10 h1" stroke-width="6" stroke="#5f8f5b"/>'),
        ('lid', 470, 106, lid),
        ('sock', 584, 190, '<path d="M-22 -50 H12 V0 C12 10 44 16 42 34 C40 46 4 44 -12 38 C-26 32 -22 10 -22 0 Z" fill="#cf4a3c"/><path d="M-22 -40 H12 M-22 -26 H12" stroke="#fff" stroke-width="5"/>' + f'<g stroke-width="0">{crown(-5, -52, 1.1)}</g>'),
    ]


both(draw, TEXT)
