"""The pictures of S1 2.2: an evening board with one empty line, an empty bucket, and the sign 0.

SEEN is what Carla writes on the board. None is an empty line, and that is not the same as 0.
The line of the fish is the line of the bucket: it asks how many fish are in there, and not how many are in the sea.
"""
from math import cos, radians, sin

import kit
from landing import CREAM, DARK, INK, RUST, WOOD, bucket, cloud, crate, ferry_side, guest, jetty, oak, waves
from sheet import Sheet, both

SEEN = dict(gull=4, seal=2, fish=None)                                             # the board in the evening
GULLS = [(44, 118), (120, 118), (196, 118), (272, 118)]                            # they sit on the rope of the landing
SEALS = [(96, 262), (214, 268)]                                                    # they lie on the rock
SPOONS = [3, 1, 0, None]                                                           # the four bowls: under the last one nobody has looked
HIDDEN = 0                                                                         # two bowls are empty, and this is the second one

assert (len(GULLS), len(SEALS)) == (SEEN['gull'], SEEN['seal']) == (4, 2)
assert SEEN['fish'] is None and SEEN | dict(fish=0) != SEEN
assert [*SPOONS[:3], HIDDEN].count(0) == 2 and len(SPOONS) == 4
CHALK, SLATE, SHIRT, HAIR = '#fffdf7', '#35504b', '#2f6f8f', '#8a5a2b'


def gull(x, y, k=1.0, fill='#ffffff', line=INK, wing='#aebac0'):
    """A gull that stands at (x, y) and looks to the right, 44 k high."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{line}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M-3 -10 V0 h5 M5 -10 V0 h5" fill="none" stroke="#e58a2e" stroke-width="2.4"/>'
            f'<path d="M-30 -18 Q-14 -26 0 -30 Q2 -44 12 -44 Q24 -42 20 -28 Q18 -10 2 -9 Q-14 -8 -30 -18 Z" fill="{fill}"/><path d="M-34 -20 Q-12 -32 6 -24 Q-4 -12 -34 -20 Z" fill="{wing}"/>'
            f'<path d="M20 -38 L32 -34 L20 -32 Z" fill="#edc03e"/><circle cx="14" cy="-37" r="1.8" fill="{line}" stroke="none"/></g>')


def seal(x, y, k=1.0, fill='#7f8f99', line=INK):
    """A seal that lies at (x, y) and looks to the right, 90 k long."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{line}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M-44 -6 L-58 -18 L-54 -4 L-60 4 L-44 0 Z" fill="{fill}"/>'
            f'<path d="M-46 -4 Q-20 -26 10 -28 Q16 -50 32 -48 Q48 -44 44 -30 Q38 -22 36 -12 Q34 2 14 2 H-34 Q-44 2 -46 -4 Z" fill="{fill}"/><path d="M8 -2 Q12 10 26 8 Q24 -2 18 -8 Z" fill="{fill}"/>'
            f'<circle cx="36" cy="-38" r="2" fill="{line}" stroke="none"/><path d="M45 -35 l9 -3 M45 -32 l9 2" stroke-width="1.3"/></g>')


def fish(x, y, k=1.0, line=CHALK):
    return f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{line}" stroke-width="2.4" stroke-linejoin="round"><path d="M-26 0 C-12 -20 14 -20 24 0 C14 20 -12 20 -26 0 Z M24 0 L40 -13 V13 Z"/><circle cx="-13" cy="-4" r="2" fill="{line}"/></g>'


def pail(x, y, k=1.0, line=CHALK):
    """The bucket of the professor in chalk, with a fish on it."""
    return (f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{line}" stroke-width="2.4" stroke-linejoin="round"><path d="M-42 -20 L-32 32 H32 L42 -20 Z"/><path d="M-42 -20 C-36 -44 36 -44 42 -20"/></g>' + fish(x - 2 * k, y + 5 * k, .72 * k, line))


def elephant(x, y, k=1.0, line=CHALK):
    """An elephant as Oliver draws one: a large body, a trunk and four legs."""
    return (f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{line}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-20 18 V2 C-26 -20 18 -22 20 -4 V18 H10 V6 H-8 V18 Z"/>'
            f'<path d="M-20 -2 C-26 -20 -44 -18 -42 -2 C-42 8 -44 14 -50 14 M-34 -4 C-34 8 -32 14 -40 20"/><path d="M-22 -12 C-14 -12 -12 2 -20 6"/><circle cx="-34" cy="-8" r="1.6" fill="{line}"/><path d="M20 -4 L27 6"/></g>')


def board(s, x, y, w, row, fish_line=None, extra=()):
    """The evening board: a slate on a post, and on each row a drawing and a line for a number."""
    rows = [('gull', SEEN['gull']), ('seal', SEEN['seal']), ('fish', fish_line), *extra]
    h = row * len(rows) + 24
    s.rect(x + w / 2 - 9, y + h, 18, 420 - y - h if y + h < 400 else 10, DARK)
    s.rect(x, y, w, h, SLATE, DARK, 9, r=6)
    k = row / 76
    for i, (what, n) in enumerate(rows):
        cx, cy = x + w * .29, y + 14 + row * (i + .5)
        s.add(dict(gull=gull(cx, cy + 20 * k, 1.05 * k, 'none', CHALK, 'none'), seal=seal(cx, cy + 20 * k, .95 * k, 'none', CHALK), fish=pail(cx, cy, .98 * k), elephant=elephant(cx + 8, cy, 1.15 * k))[what])
        s.line(x + w * .6, cy + 27 * k, x + w * .88, cy + 27 * k, CHALK, 2.5)
        if n is not None:
            s.text(x + w * .74, cy + 20 * k, str(n), colour=CHALK, size=round(58 * k), bold=True)
    return y + h


def shore(s, y):
    """The evening: a warm sky, the sea, and the boards of the landing from y down."""
    s.rect(0, 0, s.w, s.h, '#fdeccb')
    s.add(cloud(330, 40, .8))
    s.rect(0, y - 130, s.w, 130, '#9dcbd8')
    waves(s, [(20, y - 96), (290, y - 104), (600, y - 90), (330, y - 40), (40, y - 20)])
    s.rect(0, y, s.w, s.h - y, WOOD)
    s.line(0, y, s.w, y, DARK, 2.5)
    for i, x in enumerate(range(-60, s.w + 60, 90)):
        s.line(x + 40 - i * 2, y, x, s.h, DARK, 1.3)


def drops(s, x, y):
    for a, b in ((0, 0), (-9, 14), (5, 24)):
        s.add(f'<path d="M{x + a} {y + b} q-5 9 0 11 q5 -2 0 -11 Z" fill="#3f93ad"/>')


TEXT = {
    'en': dict(board='Four gulls and two seals, and a board with a line for the gulls, a line for the seals and an empty line for the bucket with the fish', run='Oliver runs along the jetty to Professor Abel, who fishes at the end beside his bucket',
               look='A bucket from above: no fish, but the face of a child in the water', zero='Carla has written a round sign on the empty line, Oliver holds out a wet sleeve, and Alice points',
               where='Oliver looks behind the oak. On the board there is now an elephant with an empty line', all='The whole board: gulls, seals, the bucket and the elephant, and each of them has a number now',
               write='A large round sign in chalk, with a red point and an arrow where the chalk begins', bowls='Four bowls on a table, each with a slip of paper: three are lifted, one is still closed'),
    'vi': dict(board='Bốn con hải âu, hai con hải cẩu và một tấm bảng, chỗ của chiếc xô có cá còn trống', run='Oliver chạy dọc cầu tàu đến chỗ giáo sư Abel đang câu cá cạnh chiếc xô',
               look='Chiếc xô nhìn từ trên xuống: chẳng có cá, chỉ có khuôn mặt một bạn nhỏ soi dưới nước', zero='Bác Carla vừa viết một ký hiệu tròn vào chỗ trống, Oliver chìa tay áo ướt ra, Alice chỉ tay',
               where='Oliver nhìn sau gốc sồi. Trên bảng có thêm con voi, chỗ ghi số vẫn trống', all='Cả tấm bảng: hải âu, hải cẩu, chiếc xô và con voi, chỗ nào cũng đã có số',
               write='Một ký hiệu tròn thật to viết bằng phấn, có chấm đỏ và mũi tên ở chỗ bắt đầu', bowls='Bốn cái bát trên bàn, trước mỗi bát có một mẩu giấy: ba bát đã nhấc lên, một bát vẫn úp'),
}


def draw(lang, t, num):
    # 1: the board with an empty line
    s = Sheet(700, 420)
    shore(s, 300)
    s.path('M0 120 Q160 126 330 118', stroke='#7a5a2c', width=7, opacity=0)
    s.rect(322, 96, 14, 204, DARK)
    for x, y in GULLS:
        s.add(gull(x, y + 1, 1.0))
    s.path('M14 300 Q24 250 110 258 T260 262 Q300 270 306 300 Z', fill='#a9a39a', stroke=INK, width=1.5)
    for x, y in SEALS:
        s.add(seal(x, y, 1.0))
    board(s, 430, 48, 250, 84, SEEN['fish'])
    s.add(kit.person('oliver', 372, 398, 1.35, 1, 30))
    s.save('01', lang, t['board'])

    # 2: the long way to the bucket
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fdeccb')
    s.add(cloud(190, 60), cloud(470, 84, .7))
    s.dot(90, 92, '#f6b65c', 34)
    s.rect(0, 210, 700, 190, '#9dcbd8')
    waves(s, [(150, 238), (420, 232), (620, 250), (90, 370), (300, 378), (480, 366), (640, 352)])
    at = jetty(s, 50, 270, 55, 10, labels=False)
    s.add(kit.person('oliver', at(3) + 27, 270, 1.12, 1, 24), bucket(at(8) + 14, 270, .95), kit.person('abel', at(9) + 26, 270, 1.12, 1, 12))
    for i, y in enumerate((196, 216, 236)):
        s.line(at(2) + 22 - 5 * i, y, at(2) + 46 - 5 * i, y, '#fff', 3.5)
    s.line(at(9) + 76, 152, 684, 92, DARK, 4)
    s.line(684, 92, 684, 318, INK, 1.3)
    s.dot(684, 322, '#cf4a3c', 7)
    s.save('02', lang, t['run'])

    # 3: what looks back from the bucket
    s = Sheet(700, 440)
    s.rect(0, 0, 700, 440, WOOD)
    for y in range(44, 440, 88):
        s.line(0, y, 700, y, DARK, 2)
    for x in (292, 398):                                                           # the boots of the professor
        s.add(f'<path d="M{x - 32} -4 V34 Q{x - 32} 58 {x} 58 Q{x + 32} 58 {x + 32} 34 V-4 Z" fill="#3b3a36" stroke="{INK}" stroke-width="2"/>')
    s.dot(350, 252, '#6f808a', 172)
    s.dot(350, 252, '#9fb1ba', 160)
    s.dot(350, 256, '#bfe0e8', 146)
    s.add(f'<g opacity=".92"><path d="M276 400 Q286 334 350 334 Q414 334 424 400 Z" fill="{SHIRT}"/><path d="M284 368 Q350 350 416 368 M279 388 Q350 370 421 388" fill="none" stroke="#fff" stroke-width="7"/><circle cx="350" cy="262" r="72" fill="{kit.SKIN}"/><path d="M278 262 C268 176 432 176 422 262 C410 214 372 206 352 222 C326 206 290 218 278 262 Z" fill="{HAIR}"/>'
          f'<path d="M340 194 L352 160 L362 194 Z" fill="{HAIR}"/><circle cx="324" cy="262" r="7" fill="{INK}"/><circle cx="376" cy="262" r="7" fill="{INK}"/><path d="M350 268 q-7 14 3 15" fill="none" stroke="#b98058" stroke-width="3.5" stroke-linecap="round"/>'
          f'<circle cx="350" cy="306" r="12" fill="#9b4a3c" stroke="{INK}" stroke-width="2"/></g>')
    for r in (100, 126):
        s.ring(350, 256, r, colour='#fff', width=2.4, dash='46 30')
    s.save('03', lang, t['look'])

    # 4: something new on the board
    s = Sheet(700, 420)
    shore(s, 300)
    board(s, 290, 40, 264, 88, 0)
    s.add(guest('carla', 634, 398, 1.3, -1, 14), kit.person('oliver', 206, 400, 1.35, 1, 2), kit.person('alice', 66, 400, 1.35, 1, -20))
    s.line(234, 297, 256, 296, '#245870', 12)
    drops(s, 242, 314)
    drops(s, 258, 310)
    s.add(f'<rect x="570" y="242" width="19" height="8" rx="2" fill="#fff" stroke="{INK}" stroke-width="1.6" transform="rotate(12 580 246)"/>')
    s.save('04', lang, t['zero'])

    # 5: where could it be
    s = Sheet(700, 430)
    shore(s, 300)
    s.add(ferry_side(386, 254, .8), oak(104, 408, 2.2), kit.person('oliver', 252, 402, 1.3, -1, 48))
    for x, y in ((356, 400), (402.2, 400), (448.4, 400), (379, 354), (425.2, 354)):
        s.add(crate(x, y))
    s.add(kit.cat(425, 309, .9, '#26241f', -1))
    board(s, 510, 30, 176, 62, 0, [('elephant', None)])
    s.save('05', lang, t['where'])

    # 6: the whole board
    s = Sheet(700, 430)
    shore(s, 300)
    board(s, 226, 24, 250, 84, 0, [('elephant', 0)])
    s.add(kit.person('oliver', 560, 404, 1.45, -1, 30), kit.person('alice', 84, 404, 1.35, 1, 20), kit.cat(174, 408, .9, '#26241f', 1))
    s.save('06', lang, t['all'])

    # 7: the way of the chalk
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.rect(170, 16, 360, 298, SLATE, DARK, 9, r=8)
    s.add(f'<ellipse cx="350" cy="165" rx="70" ry="112" fill="none" stroke="{CHALK}" stroke-width="20"/>')
    px, py = 350 + 70 * cos(radians(-62)), 165 + 112 * sin(radians(-62))            # the chalk begins at the right near the top and goes up and to the left
    s.path(f'M{px:.1f} {py:.1f} A70 112 0 0 0 {350 + 70 * cos(radians(-142)):.1f} {165 + 112 * sin(radians(-142)):.1f}', stroke=RUST, width=6, opacity=0)
    (ax, ay), (bx, by) = [(350 + 70 * cos(radians(d)), 165 + 112 * sin(radians(d))) for d in (-142, -160)]
    s.arrow(ax, ay, bx, by, RUST, 6, head=22)
    s.dot(px, py, RUST, 14)
    s.save('07', lang, t['write'])

    # 8: now you
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#fbf3e2')
    s.add('<ellipse cx="350" cy="226" rx="342" ry="160" fill="#dcb98a"/><ellipse cx="350" cy="216" rx="342" ry="160" fill="#ecd2a8"/>')
    for i, n in enumerate(SPOONS):
        x = 104 + 164 * i
        up = n is not None
        for j in range(n or 0):
            y = 190 + 24 * j + (24 if n == 1 else 0)
            s.add(f'<g stroke="{INK}" stroke-width="1.8"><path d="M{x - 8} {y - 3} H{x + 42} V{y + 3} H{x - 8} Z" fill="#c3d0d6"/><ellipse cx="{x - 24}" cy="{y}" rx="18" ry="9.5" fill="#dfe7ea"/></g>')
        s.add(f'<g transform="translate({x} {134 if up else 232})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-64 0 C-60 -62 60 -62 64 0 Z" fill="{("#3f78b5", "#cf4a3c", "#5f8f5b", "#8161ab")[i]}"/><path d="M-22 -47 H22 V-56 H-22 Z" fill="{("#3f78b5", "#cf4a3c", "#5f8f5b", "#8161ab")[i]}"/>'
              f'<path d="M-48 -14 C-42 -34 -30 -40 -20 -42" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".6"/></g>')
        s.rect(x - 34, 272, 68, 62, CREAM, INK, 1.8, r=3)
        if up:
            s.text(x, 321, str(n), size=50, bold=True)
    s.save('08', lang, t['bowls'])


both(draw, TEXT)
