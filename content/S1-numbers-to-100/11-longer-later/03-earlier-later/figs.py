"""The pictures of S1 11.3: five pictures of Carla's day on a line, blown about, hung up in an odd order, and put right.

The day is data: BEFORE has each pair in which one picture must come first. The asserts count what is wrong in Oliver's order and what is free.
"""
from itertools import permutations

import kit
from landing import CREAM, DARK, GOLD, INK, WOOD, cloud, guest, waves
from sheet import Sheet, both

CARDS = ['wake', 'eat', 'boots', 'home', 'sleep']
BEFORE = [('wake', 'eat'), ('wake', 'boots'), ('boots', 'home'), ('eat', 'home'), ('home', 'sleep')]  # she eats the roll in the morning, and the wet boots stand by the bed at night
MIXED = ['sleep', 'home', 'boots', 'wake', 'eat']


def wrong(order):
    return [pair for pair in BEFORE if order.index(pair[0]) > order.index(pair[1])]


RIGHT = [list(order) for order in permutations(CARDS) if not wrong(order)]
assert sorted(MIXED) == sorted(CARDS) and ('boots', 'home') in wrong(MIXED) and ('wake', 'boots') in wrong(MIXED)
assert RIGHT == [['wake', 'eat', 'boots', 'home', 'sleep'], ['wake', 'boots', 'eat', 'home', 'sleep']]  # only the roll and the boots may change places

W, H = 120, 146                                                                    # one picture, with its upper left corner at (0, 0)
SKIN, HAIR, BOOT = '#b98058', '#26211f', '#edc03e'


def boot(x, y, k=1.0, look=1):
    """A rubber boot; the back of its heel stands at (x, y)."""
    return f'<path transform="translate({x} {y}) scale({k * look} {k})" d="M0 0 V-34 H16 V-14 Q30 -13 30 0 Z" fill="{BOOT}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'


def puddle(x, y, w):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{w * .2:.1f}" fill="#6fb3cc"/>' + ''.join(f'<path d="M{x + d} {y - h} q-4 7 0 9 q4 -2 0 -9" fill="#4d9dbb"/>' for d, h in ((-w * .8, 16), (w * .75, 20), (w * .2, 13)))


def bed(asleep):
    """The bed of Carla: she sits up in it or she sleeps."""
    g = f'<g stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><path d="M10 58 V122 M112 86 V122" stroke-width="6" stroke-linecap="round"/><rect x="10" y="94" width="102" height="16" fill="{WOOD}"/><rect x="14" y="80" width="30" height="15" rx="6" fill="#fff"/></g>'
    if asleep:
        g += f'<circle cx="32" cy="74" r="11.5" fill="{SKIN}"/><path d="M20 77 Q16 60 33 61 Q43 62 43 70 Q30 66 20 77 Z" fill="{HAIR}"/><path d="M29 77 q3 2.5 6 0 M38 76 q2 2 4 0" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
        return g + f'<path d="M40 95 Q42 78 62 79 Q100 78 110 88 V104 H40 Z" fill="#cf6a54" stroke="{DARK}" stroke-width="2"/>'
    g += (f'<path d="M32 96 V66 Q32 58 41 58 Q50 58 50 66 V96 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/><path d="M36 66 L20 44 M47 66 L62 44" stroke="{SKIN}" stroke-width="7" stroke-linecap="round"/><circle cx="41" cy="44" r="12" fill="{SKIN}"/>'
          f'<path d="M28 48 Q24 28 42 30 Q55 31 53 42 Q42 37 28 48 Z" fill="{HAIR}"/><circle cx="43" cy="44" r="1.5" fill="{INK}"/><circle cx="49" cy="44" r="1.5" fill="{INK}"/><path d="M43 50 q3 3 6 0" fill="none" stroke="{INK}" stroke-width="1.4"/>')
    return g + f'<path d="M30 95 Q50 82 70 84 Q100 80 110 88 V104 H30 Z" fill="#cf6a54" stroke="{DARK}" stroke-width="2"/>'


def window(night):
    if night:
        return f'<rect x="70" y="14" width="38" height="44" fill="#26365e" stroke="{DARK}" stroke-width="3"/><path d="M94 22 A11 11 0 1 0 100 40 A9 9 0 0 1 94 22 Z" fill="#fbdc86"/><circle cx="79" cy="24" r="1.8" fill="#fff"/><circle cx="80" cy="50" r="1.8" fill="#fff"/>'
    return f'<rect x="70" y="14" width="38" height="44" fill="#dff0f4" stroke="{DARK}" stroke-width="3"/><circle cx="89" cy="40" r="10" fill="{GOLD}"/>' + ''.join(f'<path d="M{89 + 14 * a} {40 + 14 * b} L{89 + 18 * a:.1f} {40 + 18 * b:.1f}" stroke="{GOLD}" stroke-width="2.6" stroke-linecap="round"/>' for a, b in ((-1, 0), (-.7, -.7), (0, -1), (.7, -.7), (1, 0)))


def inside(name):
    """What one sees in the picture with this name."""
    wall, floor = {'sleep': ('#8c9bbd', '#6f6a78')}.get(name, ('#f6e6c8', '#d3ae7c'))
    g = f'<rect x="5" y="5" width="{W - 10}" height="{H - 10}" fill="{wall}"/><path d="M5 116 H{W - 5} V{H - 5} H5 Z" fill="{floor}"/>'
    if name == 'wake':
        return g + window(False) + bed(False) + boot(74, 134, .55) + boot(90, 134, .55)
    if name == 'sleep':
        return g + window(True) + bed(True) + puddle(82, 134, 24) + boot(66, 134, .55) + boot(84, 134, .55)
    if name == 'eat':
        return g + window(False) + guest('carla', 40, 136, .82, 1, -12) + f'<path d="M4.5 96 H115.5 V141 H4.5 Z" fill="#7fa08a"/><path d="M4.5 96 H115.5" stroke="{DARK}" stroke-width="3"/><ellipse cx="74" cy="93" rx="22" ry="4" fill="#fff" stroke="{INK}" stroke-width="1.2"/>' \
            f'<path d="M70 73 Q70 58 84 58 Q98 58 98 73 Q84 79 70 73 Z" fill="#d99a4a" stroke="{DARK}" stroke-width="2"/><path d="M78 64 l5 5 M86 63 l4 6" stroke="{DARK}" stroke-width="1.4"/>'
    if name == 'boots':
        return g + window(False) + guest('carla', 42, 132, .82, 1, -50) + boot(33, 134, .72) + boot(72, 134, .72)
    assert name == 'home'
    g += f'<rect x="62" y="24" width="46" height="94" fill="#e9a66b" stroke="{DARK}" stroke-width="3"/><path d="M63.5 92 H106.5 V117 H63.5 Z" fill="#6f9fb5"/><path d="M72 92 a13 13 0 0 1 26 0 Z" fill="#e0703a"/>'
    return g + puddle(44, 135, 32) + guest('carla', 46, 132, .82, -1, -70) + boot(53, 134, .72, -1) + boot(38, 134, .72, -1)


def card(name, x, y, k=1.0, turn=0, peg=False):
    """One picture of the day, its upper left corner at (x, y), turned about its middle. peg: it hangs on the line."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k}) rotate({turn} {W / 2} {H / 2})"><rect width="{W}" height="{H}" rx="4" fill="{CREAM}" stroke="{DARK}" stroke-width="2"/>{inside(name)}'
    if peg:
        g += f'<rect x="{W / 2 - 5}" y="-14" width="10" height="28" rx="3" fill="{GOLD}" stroke="{DARK}" stroke-width="2"/>'
    return g + '</g>'


def hang(s, order, y, k, gap, sag=6):
    """The line between two nails and the pictures on it, in this order from the left."""
    wide = len(order) * W * k + (len(order) - 1) * gap
    x = (s.w - wide) / 2
    s.path(f'M14 {y - sag} Q{s.w / 2} {y + sag} {s.w - 14} {y - sag}', stroke='#7a5a2c', width=4, opacity=0)
    for name in order:
        s.add(card(name, x, y + 4, k, peg=True))
        x += W * k + gap


def planks(s):
    """The blue wall of the ticket hut from near."""
    s.rect(0, 0, s.w, s.h, '#5b8dc0')
    for x in range(0, s.w, 50):
        s.line(x, 0, x, s.h, '#3f78b5', 2)


def curled(x, y, k=1.0):
    """Euclid asleep."""
    return (f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="-15" rx="34" ry="17" fill="#26241f"/><circle cx="-22" cy="-16" r="12" fill="#26241f"/><path d="M-32 -22 L-32 -36 L-22 -27 Z M-20 -27 L-12 -36 L-11 -22 Z" fill="#26241f"/>'
            '<path d="M32 -10 Q20 6 -14 -1" fill="none" stroke="#26241f" stroke-width="7" stroke-linecap="round"/><path d="M-29 -14 q3 3 6 0 M-20 -14 q3 3 6 0" fill="none" stroke="#fffdf7" stroke-width="1.6" stroke-linecap="round"/></g>')


DAYS = dict(en='Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(), vi=['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy', 'Chủ nhật'])
TODAY = 2                                                                          # Wednesday
SIGNS = [                                                                          # a small drawing for each day, for a child who cannot read yet
    ('boot', f'<path d="M-14 20 V-20 H6 V4 Q24 5 24 20 Z" fill="{BOOT}"/>'),
    ('fish', f'<path d="M-30 0 Q-8 -20 14 0 L30 -14 V14 L14 0 Q-8 20 -30 0 Z" fill="#9cc3d8"/><circle cx="-16" cy="-3" r="2" fill="{INK}"/>'),
    ('roll', '<path d="M-28 12 Q-30 -16 0 -16 Q30 -16 28 12 Q0 20 -28 12 Z" fill="#d99a4a"/><path d="M-12 -8 l7 9 M4 -10 l7 9" fill="none"/>'),
    ('apple', '<path d="M0 -9 Q-22 -18 -20 4 Q-16 24 0 18 Q16 24 20 4 Q22 -18 0 -9 Z" fill="#cf4a3c"/><path d="M0 -9 Q0 -18 6 -22" fill="none"/>'),
    ('boat', f'<path d="M-28 8 H28 L18 22 H-18 Z" fill="{WOOD}"/><path d="M-2 4 V-26 L20 4 Z" fill="#fff"/>'),
    ('flower', '<path d="M0 0 V24" fill="none" stroke="#5f8f5b" stroke-width="4"/><circle cx="0" cy="-18" r="8" fill="#fff"/><circle cx="-10" cy="-8" r="8" fill="#fff"/><circle cx="10" cy="-8" r="8" fill="#fff"/><circle cx="-6" cy="3" r="8" fill="#fff"/><circle cx="6" cy="3" r="8" fill="#fff"/>'
     f'<circle cx="0" cy="-7" r="6" fill="{GOLD}"/>'),
    ('sun', f'<path d="M0 -17 V-25 M0 17 V25 M17 0 H25 M-17 0 H-25 M12 -12 L18 -18 M-12 12 L-18 18 M12 12 L18 18 M-12 -12 L-18 -18" fill="none"/><circle r="13" fill="{GOLD}"/>'),
]
assert SIGNS[TODAY - 1][0] == 'fish' and len(SIGNS) == 7                           # yesterday was the day of the fish
assert all(len(days) == 7 for days in DAYS.values()) and DAYS['en'][TODAY] == 'Wednesday' and DAYS['vi'][TODAY] == 'Thứ Tư'

TEXT = {
    'en': dict(wind='In front of the ticket hut five pictures fly through the air, and five yellow pegs stay on the line. Oliver, Alice and Carla reach for the pictures', mixed='Five pictures on a line: Carla sleeps, comes home in wet boots, puts her boots on, wakes up, eats a roll',
               boots='Two pictures: Carla comes home in wet boots, and Carla puts her dry boots on', beds='Two pictures: Carla sits up in bed while the sun shines, and Carla sleeps under the moon beside two wet boots',
               two='Two lines with five pictures each. In the upper line the roll comes before the boots, in the lower line after them', week='Seven signs with the days of the week and a small drawing on each one: a boot, a fish, a roll, an apple, a boat, a flower, a sun. A red peg lies on the floor beside the cat',
               cat='Two pictures of a sleeping cat that look alike', home='Three drawings on a table: a bowl with a spoon, a bed with the sun, a pair of shoes at a door'),
    'vi': dict(wind='Trước nhà bán vé, năm bức tranh bay tung, năm chiếc kẹp vàng còn nằm trên dây. Oliver, Alice và bác Carla với tay bắt tranh', mixed='Năm bức tranh trên dây: bác Carla ngủ, về nhà với đôi ủng ướt, xỏ ủng, thức dậy, ăn bánh mì',
               boots='Hai bức tranh: bác Carla về nhà với đôi ủng ướt, và bác Carla xỏ đôi ủng khô', beds='Hai bức tranh: bác Carla ngồi dậy trên giường lúc mặt trời lên, và bác Carla ngủ dưới ánh trăng, cạnh giường có đôi ủng ướt',
               two='Hai sợi dây, mỗi dây năm bức tranh. Dây trên bánh mì đứng trước đôi ủng, dây dưới bánh mì đứng sau', week='Bảy tấm biển ghi các ngày trong tuần, mỗi tấm một hình nhỏ: chiếc ủng, con cá, bánh mì, quả táo, con thuyền, bông hoa, mặt trời. Một chiếc kẹp đỏ rơi dưới sàn, cạnh chú mèo',
               cat='Hai bức tranh giống hệt nhau vẽ chú mèo đang ngủ', home='Ba bức vẽ trên bàn: cái bát với chiếc thìa, cái giường với mặt trời, đôi giày cạnh cửa'),
}


def draw(lang, t, num):
    # 1: the wind in front of the ticket hut
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#dff0f4')
    s.add(cloud(470, 190, .8))
    s.path('M150 262 Q260 214 380 246 T600 238 T700 252 V270 H150 Z', fill='#c6d9c0')
    s.rect(0, 260, 700, 72, '#9dcbd8')
    waves(s, [(330, 292), (470, 280), (620, 300)])
    s.rect(0, 330, 700, 100, WOOD)
    for y in (330, 362, 396):
        s.line(0, y, 700, y, DARK, 2.5 if y == 330 else 1)
    s.rect(-4, 50, 176, 290, '#3f78b5', DARK, 2.5)
    for x in (44, 88, 132):
        s.line(x, 50, x, 340, '#2f6497', 1.5)
    s.path('M-4 54 H196 L164 4 H-4 Z', fill='#cf4a3c', stroke=DARK, width=2.5)
    s.rect(18, 160, 72, 180, '#8a5a32', DARK, 2.5)
    s.dot(78, 254, GOLD, 5)
    s.path('M172 146 Q420 168 664 146', stroke='#7a5a2c', width=4, opacity=0)
    s.rect(658, 120, 12, 222, DARK)
    for i in range(len(CARDS)):                                                    # one peg for each picture, and the wind leaves them on the line
        x = 236 + 92 * i
        s.rect(x - 5, 142 + 14 * (1 - ((x - 418) / 246) ** 2), 10, 26, GOLD, DARK, 2, r=3)
    s.rect(104, 306, 104, 10, '#b98f5e', DARK, 2, r=3)
    for x in (116, 196):
        s.line(x, 316, x, 348, DARK, 5)
    s.add(kit.person('alice', 250, 366, 1.05, 1, 62), kit.cat(330, 372, 1.0, '#26241f'), kit.person('oliver', 440, 372, 1.05, 1, 66), guest('carla', 540, 366, 1.05, -1, 40))
    for name, x, y, turn in (('boots', 220, 20, -14), ('sleep', 346, 24, 12), ('home', 486, 20, -18), ('wake', 332, 186, 20), ('eat', 576, 176, -14)):
        s.add(card(name, x, y, .72, turn))
    for x, y in ((296, 34), (446, 196), (590, 74)):
        s.path(f'M{x} {y} q24 -12 44 0 q13 9 4 15 q-9 3 -9 -6', stroke='#fff', width=4, opacity=0, extra='stroke-linecap="round"')
    s.save('01', lang, t['wind'])

    # 2: how Oliver hangs them up
    s = Sheet(700, 230)
    planks(s)
    hang(s, MIXED, 34, 1.06, 9)
    s.save('02', lang, t['mixed'])

    # 3 and 4: two pictures from near
    for file, pair, title in (('03', ['home', 'boots'], 'boots'), ('04', ['wake', 'sleep'], 'beds')):
        s = Sheet(700, 330)
        planks(s)
        hang(s, pair, 40, 1.82, 60)
        s.save(file, lang, t[title])

    # 5: both orders are right
    s = Sheet(700, 410)
    planks(s)
    for order, y in zip(RIGHT, (32, 230), strict=True):
        hang(s, order, y, 1.06, 9)
    s.save('05', lang, t['two'])

    # 6: the days of the week, and the red peg on the floor
    s = Sheet(700, 290)
    planks(s)
    s.rect(0, 232, 700, 58, WOOD)
    s.line(0, 232, 700, 232, DARK, 2.5)
    x = 5
    for i, day in enumerate(DAYS[lang]):
        wide = 108 if i == TODAY else 94                                           # Wednesday is the longest word
        s.rect(x, 44, wide, 130, CREAM, DARK, 2.5, r=6)
        s.text(x + wide / 2, 82, day, size=18)
        s.add(f'<g transform="translate({x + wide / 2} 130)" stroke="{DARK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">{SIGNS[i][1]}</g>')
        for nail in (x + 9, x + wide - 9):
            s.dot(nail, 53, INK, 2.6)
        x += wide + 3
    s.add(kit.cat(600, 268, 1.05, '#26241f', -1))
    s.add(f'<rect x="-8" y="-19" width="16" height="38" rx="3" fill="#c2410c" stroke="{DARK}" stroke-width="2" transform="translate(530 262) rotate(70)"/>')
    s.save('06', lang, t['week'])

    # 7: two pictures of Euclid
    s = Sheet(700, 240)
    planks(s)
    s.path('M14 34 Q350 46 686 34', stroke='#7a5a2c', width=4, opacity=0)
    for x in (150, 400):
        s.rect(x, 44, 160, 150, CREAM, DARK, 2.5, r=5)
        s.rect(x + 7, 51, 146, 136, '#f6e6c8')
        s.add(f'<ellipse cx="{x + 80}" cy="160" rx="62" ry="15" fill="#cf6a54" stroke="{DARK}" stroke-width="2"/>', curled(x + 82, 160, 1.35))
        s.rect(x + 74, 26, 12, 34, GOLD, DARK, 2, r=3)
    s.save('07', lang, t['cat'])

    # 8: three drawings on the kitchen table
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#cba06b')
    for y in (62, 126, 190):
        s.line(0, y, 700, y, '#b98f5e', 2)
    for x, y, turn in ((60, 42, -5), (270, 34, 3), (482, 46, -3)):
        s.add(f'<rect x="{x}" y="{y}" width="160" height="160" fill="#fff" stroke="{INK}" stroke-width="1.6" transform="rotate({turn} {x + 80} {y + 80})"/>')
    pen = f'fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
    s.add(f'<g transform="translate(140 126) rotate(-5)" {pen}><path d="M-46 0 H46 Q40 44 14 44 H-14 Q-40 44 -46 0 Z" fill="#9cc3d8"/><path d="M14 -4 L48 -46"/><path d="M-22 -16 q-8 -10 0 -20 M-2 -16 q-8 -10 0 -20"/></g>',
          f'<g transform="translate(350 114) rotate(3)" {pen}><path d="M-60 -2 V50 M60 20 V50 M-60 34 H60"/><path d="M-26 34 V18 Q20 4 60 20 V34 Z" fill="#cf6a54"/><circle cx="-40" cy="14" r="12" fill="{kit.SKIN}"/><circle cx="30" cy="-42" r="13" fill="{GOLD}"/><path d="M30 -64 v-4 M52 -42 h5 M8 -42 h-5 M46 -58 l4 -4 M14 -58 l-4 -4"/></g>',
          f'<g transform="translate(562 126) rotate(-3)" {pen}><path d="M-52 52 V-52 H0 V52 Z" fill="#a9c58f"/><circle cx="-12" cy="4" r="3"/><path d="M8 52 V28 H24 V38 Q40 40 40 52 Z" fill="#cf4a3c"/><path d="M34 52 V28 H48 V38 Q62 40 62 52 Z" fill="#cf4a3c"/></g>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
