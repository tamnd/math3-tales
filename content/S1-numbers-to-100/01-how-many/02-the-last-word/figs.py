"""The pictures of S1 1.2: six boats, three counts that end on three different boats, and one rope round all of them.

The boats are data: BOATS has each boat once, and each count is a list of their names. The asserts compare them with the words of the tale.
"""
import kit
from landing import BOATS, CREAM, DARK, INK, MAST, WOOD, boat, crown, foam, harbour
from sheet import Sheet, both

NUMBER_WORDS = 'one two three four five six'.split()

ROW = {name: (100 + 100 * i, 322) for i, name in enumerate(BOATS)}                 # at the landing, from the lighthouse to the oak
MIXED = dict(yellow=(172, 312), pink=(345, 308), blue=(520, 312), white=(78, 448), purple=(350, 452), red=(620, 448))      # after the cat: three behind and three in front
OLIVER = ['red', 'blue', 'yellow', 'white', 'purple', 'pink']
ALICE = OLIVER[::-1]
MIDDLE = ['pink', 'blue', 'red', 'purple', 'white', 'yellow']                      # from the middle to the right, along the front, and up on the left

assert len(BOATS) == len(NUMBER_WORDS) == 6
for count in (OLIVER, ALICE, MIDDLE):
    assert sorted(count) == sorted(BOATS)                                          # one word for each boat, no boat left out
assert (OLIVER[-1], ALICE[-1], MIDDLE[-1]) == ('pink', 'red', 'yellow')            # the last word lands on three different boats
assert all(abs(ROW[n][0] - MIXED[n][0]) > 50 for n in BOATS)                        # not one boat is where it was
assert set(ROW) == set(MIXED) == set(BOATS) and not set(ROW.values()) & set(MIXED.values())

def top(place):
    return place[0], place[1] - MAST


def hops(s, hand, places, count, bend, swing=()):
    """The words as jumps: from the hand to the first mast, from mast to mast, and an arrow where the last word lands.
    bend: how far the first jump swings out to the side. swing: for the jump with this number, the point that it swings out to."""
    stops = [hand] + [top(places[name]) for name in count]
    assert len(stops) - 1 == len(NUMBER_WORDS)                                     # one jump for each word
    for i, ((x1, y1), (x2, y2)) in enumerate(zip(stops, stops[1:], strict=False), 1):
        last = i == len(stops) - 1
        y1, y2 = (y1 if i == 1 else y1 - 8), y2 - 8
        cx, cy = (x1 + bend, y1 + 14) if i == 1 else ((x1 + x2) / 2, min(y1, y2) - 34)
        cx, cy = dict(swing).get(i, (cx, cy))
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
    'vi': dict(row='Sáu chiếc thuyền xếp hàng dọc bến, giữa ngọn hải đăng và cây sồi', first='Sáu bước nhảy đi từ chỗ Oliver bên hải đăng, qua cả sáu thuyền, tới thuyền hồng đang đội vương miện giấy',
               second='Sáu bước nhảy đi từ chỗ Alice dưới cây sồi, qua cả sáu thuyền, tới thuyền đỏ', cat='Thuyền nào cũng đổi chỗ, và chú mèo đen đội vương miện giấy ngồi trong thuyền đỏ',
               third='Sáu bước nhảy bắt đầu từ giữa, qua cả sáu thuyền, tới thuyền vàng', rope='Một sợi dây dài vòng quanh cả sáu chiếc thuyền', bucket='Giáo sư câu cá, Alice nhìn vào chiếc xô rỗng, bên cạnh là chú mèo đội vương miện',
               table='Cốc, thìa, quả chanh, củ khoai tây, miếng rửa bát, vung nồi và chiếc tất nằm trên bàn, một vòng giấy vàng đặt trên chiếc tất'),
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
    hops(s, (584, 122), ROW | {'pink': (600, 322 - 28)}, ALICE, -44)
    x, y = top(ROW['pink'])
    s.add(crown(x, y + 7, .95))                                 # the pink boat wears it until the last word has landed
    s.save('03', lang, t['second'])

    # 4: the cat
    s = Sheet(700, 480)
    harbour(s)
    s.add(kit.person('oliver', 76, 172, .82, 1, 60), kit.person('alice', 612, 172, .82, -1, 50))
    fleet(s, MIXED, dict(yellow=-7, pink=6, blue=-8, white=8, purple=-7, red=5), cat=True)
    for x, y in ((258, 300), (434, 300), (590, 346), (488, 442), (216, 442)):
        for dx, dy in ((-12, -14), (0, -20), (12, -14)):
            s.line(x + dx * .5, y + dy * .4, x + dx, y + dy, '#fff', 3.4)
    s.save('04', lang, t['cat'])

    # 5: the third count starts in the middle
    s = Sheet(700, 480)
    harbour(s)
    s.add(kit.person('alice', 252, 172, .82, 1), kit.person('oliver', 294, 172, .82, 1, -30))
    fleet(s, MIXED, cat=True)
    hops(s, (330, 130), MIXED, MIDDLE, 30, {3: (668, 214), 6: (34, 206)})
    s.save('05', lang, t['third'])

    # 6: one rope round all of them
    s = Sheet(700, 510)
    harbour(s)
    rope = dict(width=8, opacity=0)
    knot = (432, 213)
    back, front = 'M16 400 C16 216 60 213 200 213 H520 C650 213 686 230 686 400', 'M16 400 C16 484 40 490 200 490 H520 C660 490 686 484 686 400'
    strands = (('#7a5a2c', 9, ''), ('#e9cf97', 5.5, 'stroke-dasharray="9 4"'))
    for colour, width, dash in strands:
        s.path(back, stroke=colour, **(rope | dict(width=width)), extra=dash)
    s.add(kit.person('oliver', 380, 172, .82, 1, -60), kit.person('alice', 484, 172, .82, -1, -60), kit.cat(566, 172, .9, '#26241f'), crown(568, 126, .6, 6))
    for colour, width, dash in strands:
        s.path(f'M406 146 Q420 190 {knot[0]} {knot[1]} Q444 190 458 148', stroke=colour, **(rope | dict(width=width)), extra=dash)
    fleet(s, MIXED)
    for colour, width, dash in strands:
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
    s.add(f'<ellipse cx="244" cy="214" rx="30" ry="12" fill="#4a565d" stroke="{INK}" stroke-width="2.5"/><path d="M218 217 Q244 234 270 217 Q244 224 218 217 Z" fill="#75868f"/><path d="M214 212 C216 160 272 160 274 212" fill="none" stroke="{INK}" stroke-width="2.5"/>')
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
