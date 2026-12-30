"""The eight pictures of G1 12.6: the long table, the passports, the point taken out, the two roads, the strings, the underground and the window."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import STRINGS, back, stretch

BRASS, DARK, CLAY, CASE = '#d8b25c', '#8a6a24', '#c0673c', '#8a5a3a'
CLOTH, NIGHT, LAMP = '#efe3cc', '#26365e', '#f2c94c'
GUESTS = [('officer', dict(h=132, coat='#8a5a2b', hair='#5a4632')), ('nell', dict(h=138, coat='#4a7a8c', hair='#2f2320')), ('dealer', dict(h=130, coat='#6b5b8c', hair='#3b3b44')),
          ('boris', dict(h=150, coat='#8a2f4a', hair='#6b4a2a')), 'bernard', 'edmund', ('clara', dict(h=134, coat='#b8501e', hair='#5a4632')),
          ('abel', dict(h=140, coat='#55753a')), ('magnus', dict(h=146, coat='#2d4f9e')), ('dealer', dict(h=136, coat='#4d7c5a', hair='#8d8a86')),
          ('oliver', dict(h=134, coat='#7a4a72', hair='#26211f')), ('dealer', dict(h=140, coat='#2f5a5a', hair='#3b3b44'))]
TEXT = {
    'en': dict(
        places=['segment', 'segment without its ends', 'ring', 'fractions', 'two points', 'machines from 0 to 1'], hole='√2', one='1 piece', two='2 pieces',
        short='short road', far='endless road', things=['', 'round tile', 'clay', 'scissors', 'map', 'suitcase', 'directory', 'painting', 'journal, sieve', 'keys', 'box', 'threads', 'machine'],
        base='everything else stands on these', out=['algebraic topology', 'manifolds', 'functional analysis', 'measure theory'],
        under='under the town', map='on the map',
        road=[('Open sets', 'a place without a ruler'), ('Bending', 'there and back, no tear'), ('Pieces and packing', 'connected, compact'),
              ('Keeping apart', 'walls, paint, sieves'), ('Rulers', 'who can have one?'), ('Machines', 'functions become points')],
        titles=['Twelve guests behind a long table. On it lie a round tile, ring, scissors, map, suitcase, book, painting, sieve, keys, box, map with threads and brass machine, and a ruler at the end',
                'Six small drawings: a segment with full ends, one with dashed ends, a ring, five rows of dots with a gap at the root of 2, two points with a neighbourhood round a and one round both, and three machine curves',
                'A segment without a point in two colours, and a ring without a point in one colour',
                'Ten lines go from points of the short road above to points of the endless road below, and they spread towards the ends',
                'The things of chapters 3 to 12 joined by strings, a board with tile and clay below them, and four dotted strings that leave the table',
                'On the left a crooked net of tunnels with seven stations, on the right the same net with straight lines',
                'Six steps: open sets, bending, pieces and packing, keeping apart, rulers, machines',
                'A train window at night, held open by a ruler. Oliver and Alice wave to a small bright square, and the cat sleeps in a basket on the luggage']),
    'vi': dict(
        places=['đoạn thẳng', 'đoạn thẳng bỏ hai đầu', 'chiếc vòng', 'các phân số', 'hai điểm', 'các máy từ 0 đến 1'], hole='√2', one='1 mảnh', two='2 mảnh',
        short='con đường ngắn', far='con đường vô tận', things=['', 'gạch tròn', 'đất sét', 'kéo', 'bản đồ', 'vali', 'danh bạ', 'bức tranh', 'nhật ký, rây', 'chìa khóa', 'chiếc hộp', 'sợi chỉ', 'cỗ máy'],
        base='mọi thứ khác đứng trên hai món này', out=['tô pô đại số', 'đa tạp', 'giải tích hàm', 'lý thuyết độ đo'],
        under='dưới lòng thành phố', map='trên bản đồ',
        road=[('Tập mở', 'vùng đất không có thước'), ('Uốn cong', 'đi và về, không rách'), ('Mảnh và vali', 'liên thông, compact'),
              ('Tách nhau ra', 'tường, màu vẽ, rây'), ('Thước đo', 'vùng đất nào có được?'), ('Cỗ máy', 'hàm số thành điểm')],
        titles=['Mười hai vị khách sau chiếc bàn dài. Trên bàn có viên gạch tròn, chiếc vòng, kéo, bản đồ, vali, cuốn sổ, bức tranh, chiếc rây, chìa khóa, chiếc hộp, bản đồ có sợi chỉ và cỗ máy đồng, cuối bàn là chiếc thước',
                'Sáu hình nhỏ: đoạn thẳng có hai đầu đặc, đoạn thẳng có hai đầu nét đứt, chiếc vòng, năm hàng chấm có khe ở căn bậc hai của 2, hai điểm với một lân cận quanh a và một lân cận quanh cả hai, và ba đường của ba cỗ máy',
                'Đoạn thẳng thiếu một điểm có hai màu, chiếc vòng thiếu một điểm chỉ có một màu',
                'Mười đường nối các điểm của con đường ngắn ở trên với các điểm của con đường vô tận ở dưới, càng gần hai đầu càng tỏa ra',
                'Các món đồ của chương 3 đến 12 nối với nhau bằng dây, bên dưới là tấm ván có gạch và đất sét, và bốn sợi dây nét chấm đi ra khỏi bàn',
                'Bên trái là mạng đường hầm ngoằn ngoèo có bảy ga, bên phải cũng là mạng ấy với những đường thẳng',
                'Sáu bước: tập mở, uốn cong, mảnh và vali, tách nhau ra, thước đo, cỗ máy',
                'Cửa sổ tàu ban đêm được chiếc thước chống mở. Oliver và Alice vẫy tay về phía quảng trường nhỏ sáng đèn, con mèo ngủ trong giỏ trên hành lý']),
}


def ruler(s, x, y, long, wide=12, up=False):
    s.rect(*((x, y - long, wide, long) if up else (x, y, long, wide)), '#e8c98a', DARK, 1)
    for i in range(1, int(long // 7)):
        a = 7 if i % 5 == 0 else 4
        if up:
            s.line(x, y - 7 * i, x + a, y - 7 * i, DARK, 1)
        else:
            s.line(x + 7 * i, y, x + 7 * i, y + a, DARK, 1)


def thing(s, k, x, y):
    """The thing of chapter k, about 40 wide and 34 high; (x, y) is the middle of its base."""
    if k == 1:
        s.add(f'<circle cx="{x}" cy="{y - 17}" r="17" fill="{CLAY}" fill-opacity=".45" stroke="#7a3b1e" stroke-width="1.6" stroke-dasharray="4 3"/>')
    if k == 2:
        s.ring(x + 8, y - 13, 10, 10, CLAY, 7, '')
        s.path(f'M{x - 20} {y - 26}h15l-2 26h-11z', CLAY, '#7a3b1e')
    if k == 3:
        s.line(x - 12, y - 32, x + 6, y - 8, GREY, 3)
        s.line(x + 6, y - 32, x - 12, y - 8, GREY, 3)
        s.ring(x - 14, y - 5, 5, 5, ORANGE, 3, '')
        s.ring(x + 8, y - 5, 5, 5, ORANGE, 3, '')
        s.rect(x + 14, y - 17, 10, 17, '#fff', INK, 1.2)
        s.rect(x + 15, y - 22, 8, 5, BLUE)
    if k == 4:
        s.poly([(x - 20, y - 4), (x - 17, y - 27), (x - 5, y - 23), (x + 6, y - 29), (x + 20, y - 24), (x + 17, y - 1), (x + 4, y - 6), (x - 7, y)], '#cfe0c2', '#55753a', 1.3)
        s.line(x - 5, y - 23, x - 7, y, '#55753a', 1)
        s.line(x + 6, y - 29, x + 4, y - 6, '#55753a', 1)
    if k == 5:
        s.path(f'M{x - 7} {y - 24}v-7h14v7', 'none', CASE, 3)
        s.rect(x - 20, y - 25, 40, 25, '#c98f62', CASE, 1.5, r=4)
        s.line(x - 20, y - 14, x + 20, y - 14, CASE, 2)
    if k == 6:
        for i in range(4):
            s.rect(x - 18 + i, y - 8 * (i + 1), 36, 8, '#fff', INK, 1)
        s.rect(x - 15, y - 36, 36, 5, BLUE, INK, 1)
    if k == 7:
        for i in range(8):
            g = round(255 * i / 7)
            s.rect(x - 20 + 5 * i, y - 28, 5.3, 26, f'#{g:02x}{g:02x}{g:02x}')
        s.rect(x - 20, y - 28, 40, 26, 'none', DARK, 2.4)
    if k == 8:
        s.rect(x - 22, y - 26, 17, 26, '#7a3b2e', INK, 1, r=2)
        s.rect(x - 19, y - 21, 11, 6, '#fff')
        s.ring(x + 10, y - 13, 13, 13, DARK, 3, '')
        for d in (-6, 0, 6):
            s.line(x + 10 + d, y - 23, x + 10 + d, y - 3, GREY, 1)
            s.line(x, y - 13 + d, x + 20, y - 13 + d, GREY, 1)
    if k == 9:
        s.ring(x, y - 27, 7, 7, DARK, 2, '')
        for d in (-13, 0, 13):
            s.line(x + d / 4, y - 21, x + d, y - 3, BRASS, 4)
            s.line(x + d, y - 4, x + d + 6, y - 6, BRASS, 3)
    if k == 10:
        s.path(f'M{x - 18} {y - 20}h36l8 -9h-36z', '#fff', DARK, 1.4)
        s.rect(x - 18, y - 20, 36, 20, '#e9d9bd', DARK, 1.4)
        s.poly([(x - 14, y - 21), (x - 8, y - 27), (x + 20, y - 27), (x + 14, y - 21)], '#5a4632')
    if k == 11:
        s.rect(x - 20, y - 28, 40, 27, '#fff', INK, 1.2)
        for i, c in enumerate((BLUE, ORANGE, '#55753a')):
            s.curve([(x - 18 + 3 * j, y - 21 + 7 * i + 3 * sin(j / 1.6 + i)) for j in range(13)], c, 1.1)
    if k == 12:
        s.rect(x - 14, y - 26, 28, 26, BRASS, DARK, 1.5, r=4)
        s.rect(x - 7, y - 20, 14, 9, '#fff', DARK, 1)
        s.path(f'M{x - 9} {y - 26}l-4 -8h12l-4 8z', BRASS, DARK)
        s.line(x + 14, y - 13, x + 22, y - 13, DARK, 3)
        s.line(x + 22, y - 13, x + 22, y - 21, DARK, 3)


def one(t, num):
    s = Sheet(700, 256)
    s.rect(0, 0, 700, 256, '#f7f1e6')
    s.add('<g transform="translate(0 -52)">')
    for x in range(0, 700, 100):  # The lamps of the square.
        s.path(f'M{x} 66q50 26 100 0', 'none', GREY, 1.2)
        s.dot(x + 50, 82, LAMP, 7)
    for i, who in enumerate(GUESTS):
        x = 40 + 53 * i
        if i == 7:
            s.add(kit.person(('officer', dict(h=130, coat='#3b5a6e', hair='#6b4a2a')), x - 13, 270, .8, 1, -70))
            x += 13
        s.add(kit.person(who, x, 278, .98, 1 if i < 6 else -1, -75))
        if i == 3:
            s.poly([(x - 14, 141), (x - 14, 123), (x - 7, 133), (x, 121), (x + 7, 133), (x + 14, 123), (x + 14, 141)], LAMP, DARK, 1.3)
    s.path('M14 218H686L696 296H4z', CLOTH, DARK, 1.5)
    s.line(9, 256, 691, 256, DARK, 1)
    for k in range(1, 13):
        thing(s, k, 40 + 53 * (k - 1), 250)
        s.text(40 + 53 * (k - 1), 281, str(k), bold=True)
    ruler(s, 652, 238, 36, 10)
    s.add('</g>')
    return s


def two(t, num):
    s = Sheet(700, 330)
    for i, name in enumerate(t['places']):
        x, y = 20 + 226 * (i % 3), 16 + 156 * (i // 3)
        s.rect(x, y, 208, 142, '#fff', GREY, 1.2, r=9)
        s.text(x + 104, y + 128, name)
    s.line(56, 74, 192, 74, BLUE, 5)
    s.dot(56, 74, BLUE, 8)
    s.dot(192, 74, BLUE, 8)
    s.line(290, 74, 410, 74, BLUE, 5)
    s.ring(282, 74, 8, 8, BLUE, 2, '4 3')
    s.ring(418, 74, 8, 8, BLUE, 2, '4 3')
    s.ring(576, 70, 38, 38, BLUE, 5, '')
    for q in range(1, 6):  # The fractions p/q between 1 and 2, a row for each q.
        s.text(36, 180 + 17 * q, str(q), size=14)
        for p in range(q, 2 * q + 1):
            s.dot(60 + 150 * (p / q - 1), 175 + 17 * q, BLUE if p * p < 2 * q * q else ORANGE, 3.8)
    r = 60 + 150 * (2 ** .5 - 1)
    s.line(r, 182, r, 266, INK, 1.4, '5 4')
    s.text(r, 283, t['hole'], size=14)
    s.ring(350, 228, 78, 42, GREY, 2, '6 5')
    s.ring(314, 228, 28, 24, ORANGE, 2, '6 5')
    s.dot(314, 228, BLUE, 6)
    s.dot(386, 228, BLUE, 6)
    s.text(314, 216, 'a', italic=True)
    s.text(386, 220, 'b', italic=True)
    s.line(494, 270, 664, 270, INK, 1.4)
    s.line(504, 182, 504, 276, INK, 1.4)
    for f, c in ((lambda u: u * u, BLUE), (lambda u: .5 + .4 * sin(6 * u), ORANGE), (lambda u: 1 - .8 * u, '#55753a')):
        s.curve([(504 + 150 * i / 40, 270 - 78 * f(i / 40)) for i in range(41)], c, 2.6)
    return s


def three(t, num):
    s = Sheet(700, 210)
    s.line(50, 90, 178, 90, BLUE, 7)
    s.line(202, 90, 320, 90, ORANGE, 7)
    s.dot(50, 90, BLUE, 9)
    s.dot(320, 90, ORANGE, 9)
    s.ring(190, 90, 9, 9, INK, 1.8, '4 3')
    s.text(185, 186, t['two'], bold=True)
    a0 = -pi / 2 + .2
    s.curve([(520 + 66 * cos(a0 + (2 * pi - .4) * i / 90), 88 + 66 * sin(a0 + (2 * pi - .4) * i / 90)) for i in range(91)], BLUE, 7)
    s.ring(520, 22, 9, 9, INK, 1.8, '4 3')
    s.text(520, 186, t['one'], bold=True)
    return s


def four(t, num):
    s = Sheet(700, 256)
    u, y1, y2 = 60, 62, 190
    s.text(350, 24, t['short'])
    s.text(350, 244, t['far'])
    for k in range(-21, 22):
        y = k / 4
        x = back(y)
        whole = k % 4 == 0
        s.line(350 + u * x, y1, 350 + u * y, y2, BLUE if whole else PALE, 1.6 if whole else 1)
    s.line(350 - u, y1, 350 + u, y1, INK, 4)
    for d in (-1, 1):
        s.ring(350 + d * u, y1, 6, 6, INK, 1.8, '3 3')
        s.arrow(350, y2, 350 + 336 * d, y2, INK, 4)
        s.text(350 + d * (u + 26), y1 + 6, num(d), at='middle')
    for y in range(-5, 6):
        s.dot(350 + u * back(y), y1, ORANGE, 3)
        s.dot(350 + u * y, y2, ORANGE, 5)
        s.text(350 + u * y, y2 + 26, num(y), size=15)
    assert abs(stretch(back(4.0)) - 4) < 1e-9
    return s


PLACE = {3: (250, 60), 8: (590, 62), 5: (290, 190), 9: (420, 130), 12: (590, 190), 11: (470, 262), 10: (330, 300), 7: (205, 262), 6: (80, 262), 4: (636, 290)}


def five(t, num):
    s = Sheet(700, 470)
    s.rect(24, 20, 652, 340, CLOTH, DARK, 1.5, r=14)
    for a, b in STRINGS:
        (x1, y1), (x2, y2) = PLACE[a], PLACE[b]
        s.line(x1, y1, x2, y2, ORANGE if b == 9 or (a, b) in ((9, 12), (5, 12)) else BLUE, 2.4)
    for x1, y1, x2, y2 in ((590, 190, 688, 24), (80, 262, 56, 412), (205, 262, 84, 412), (640, 338, 640, 412), (350, 408, 350, 436)):
        s.path(f'M{x1} {y1}Q{(x1 + x2) / 2 + 14} {(y1 + y2) / 2} {x2} {y2}', 'none', INK, 2.4, extra='stroke-dasharray="2 6" stroke-linecap="round"')
    for k, (x, y) in PLACE.items():
        s.ring(x, y - 4, 30, 25, DARK, 1.2, '')
        s.add(f'<ellipse cx="{x}" cy="{y - 4}" rx="29" ry="24" fill="#fff"/>')
        thing(s, k, x, y + 11)
        s.text(x - 16 * (k == 12), y - 38 if k in (6, 7, 12) else y + 38, f'{k}  {t["things"][k]}', size=14)
    s.rect(142, 368, 416, 40, '#fff', DARK, 1.5, r=8)
    s.text(350, 393, f'{t["things"][1]} (1), {t["things"][2]} (2): {t["base"]}', size=14)
    s.text(684, 434, t['out'][0], at='end', size=14, italic=True)
    s.text(16, 434, t['out'][1], at='start', size=14, italic=True)
    s.text(350, 456, t['out'][3], size=14, italic=True)
    s.text(688, 14, t['out'][2], at='end', size=14, italic=True)
    return s


UNDER = {'A': (30, 70), 'B': (96, 120), 'C': (170, 112), 'D': (236, 176), 'E': (308, 150), 'F': (200, 46), 'G': (150, 214)}
TIDY = {'A': (400, 132), 'B': (464, 132), 'C': (528, 132), 'D': (592, 132), 'E': (656, 132), 'F': (528, 68), 'G': (528, 196)}


def smooth(points, n=16):
    """A soft curve through the points."""
    p = [points[0], *points, points[-1]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:], strict=False):
        for i in range(n + 1):
            u = i / n
            out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * u * u + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * u ** 3) for k in (0, 1)))
    return out


def six(t, num):
    s = Sheet(700, 270)
    s.rect(12, 14, 322, 216, SAND, r=10)
    s.rect(372, 14, 316, 216, '#fff', GREY, 1.4, r=10)
    s.curve(smooth([UNDER['A'], (56, 112), UNDER['B'], (130, 96), UNDER['C'], (214, 136), UNDER['D'], (276, 190), UNDER['E']]), BLUE, 6)
    s.curve(smooth([UNDER['F'], (206, 82), UNDER['C'], (128, 160), UNDER['G']]), ORANGE, 6)
    s.line(400, 132, 656, 132, BLUE, 6)
    s.line(528, 68, 528, 196, ORANGE, 6)
    for net in (UNDER, TIDY):
        for k, (x, y) in net.items():
            s.dot(x, y, INK, 8)
            s.dot(x, y, '#fff', 5)
            if k in 'FG' or net is TIDY:
                s.text(x + 18, y - 12, k, bold=True)
            else:
                s.text(x + 4, y - 15 if k != 'C' else y + 28, k, bold=True)
    s.text(173, 256, t['under'])
    s.text(530, 256, t['map'])
    return s


def seven(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def eight(t, num):
    s = Sheet(700, 372)
    s.rect(0, 0, 700, 372, '#a5713f')
    for x in range(0, 700, 58):
        s.line(x, 0, x, 372, '#8a5a2b', 1.5)
    s.rect(176, 34, 348, 236, NIGHT, '#5a3a1a', 10)
    for x, y in ((206, 140), (252, 164), (300, 128), (398, 146), (440, 122), (492, 158), (478, 200), (222, 206)):
        s.dot(x, y, '#fff', 1.6)
    s.path('M181 265V232Q270 214 350 222T519 214V265z', '#1b2747')
    s.add('<path d="M330 265L346 226H356L380 265z" fill="#53628c"/>')
    s.poly([(334, 224), (366, 224), (362, 214), (338, 214)], LAMP, opacity=.95)  # The square, as small as a stamp.
    for x in (332, 368):
        s.rect(x - 5, 204, 10, 20, '#53628c')
        s.dot(x, 210, LAMP, 1.8)
    s.dot(351, 208, '#fff6d8', 2.6)
    s.rect(181, 39, 338, 66, '#7f8fb5', opacity=.75)  # The pane, pushed up.
    s.rect(176, 100, 348, 11, '#5a3a1a')
    s.rect(160, 266, 380, 14, '#5a3a1a')
    ruler(s, 440, 266, 155, 16, up=True)
    s.add(kit.person('oliver', 232, 362, 1.35, 1, 58))
    s.add(kit.person('alice', 300, 362, 1.3, 1, 62))
    s.rect(566, 268, 112, 80, '#c98f62', CASE, 3, r=8)  # The luggage with Möbius's paper band.
    s.path('M604 268v-10h36v10', 'none', CASE, 5)
    s.path('M566 300Q596 292 616 304T678 298V312Q650 322 622 310T566 314z', '#fff', INK, 1.4)
    s.line(612, 302, 632, 314, INK, 1.4)
    s.path('M572 226H672L660 264H584z', '#d9b27a', DARK, 2)
    for i in range(6):
        s.line(584 + 16 * i, 228, 590 + 14 * i, 262, DARK, 1)
    s.add(f'<ellipse cx="620" cy="219" rx="34" ry="16" fill="{INK}"/><circle cx="594" cy="214" r="12" fill="{INK}"/><path d="M585 206l1 -12l8 7zM595 203l7 -9l3 12z" fill="{INK}"/>')
    s.path('M588 215q4 4 8 0', 'none', '#fff', 1.4)
    s.path('M650 224Q640 240 612 230', 'none', INK, 7)
    return s


def draw(lang, t, num):
    for i, (pic, title) in enumerate(zip((one, two, three, four, five, six, seven, eight), t['titles'], strict=True), 1):
        pic(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
