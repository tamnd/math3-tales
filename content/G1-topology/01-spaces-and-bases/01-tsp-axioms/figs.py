"""The eight pictures of G1 1.1, drawn from the towns in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PULLED, REPAIRED, REST

ROOF, WALL, GREEN = '#b5523b', '#fbf3e4', '#398d76'
KEEPER = ('clara', dict(coat='#3f6b5a', hair='#8a4b2b'))
TEXT = {
    'en': dict(
        rest='at rest', pulled='pulled', garden='garden', harbour='harbour', key='dashed edge: open', thumbs='{} thumbs',
        inside='0 and 1 are not in it', out='1 is in it', edges=['this edge is not in the set', 'this edge is in the set'], room='room of 0.9', small='room of 0.99', noroom='no room here',
        first='first district', second='second district', shared='smaller room, in both', lamps='lamp {}', post='only the post is left',
        lists=['first list', 'second list', 'the second list, repaired'], everybody='all four', missing='missing', nobody='the empty district is on it',
        towns=['indiscrete', 'garden and harbour', 'discrete'], sets=['2 open sets', '4 open sets', '16 open sets'], own='each set of houses is one',
        d1='a district for house 1', d2='the only district for house 0', ruler='with a ruler', half='half of r', alone='only 0 is in this room',
        leaves=['leaves out 3 and 5', 'leaves out 1'], both='in both', on='and so on',
        road=[('A rubber map', 'lengths change'), ('A list', 'what always stays'), ('Room', 'on all sides'),
              ('Three laws', 'all, union, overlap'), ('Many towns', '355 with four houses'), ('No ruler', 'and still a place')],
        titles=['Two maps with houses A, B, C and D. On the pulled map A is far from B. A dashed line runs round A and B, another one round C and D',
                'Two number lines. Above, the piece between 0 and 1 with a room round 0.9 and a room round 0.99. Below, the piece with the point 1, which has no room on the right',
                'On the left two crossing pieces of a line and a person in both. On the right a lamp post with five lit pieces that become shorter',
                'Three lists of districts on four houses. Two lists lack a district, which is drawn in orange. The third one is complete',
                'Three times the same four houses, with one district, with two districts and with a district for each house',
                'House 1 with a trumpet in a district for itself, and houses 0 and 1 in one district. Beside it a circle round house 0 that has half of the distance r',
                'A row of houses 1 to 9. A first line of marks lacks 3 and 5, a second one lacks 1',
                'Six steps: rubber map, list, room, three laws, many towns, no ruler']),
    'vi': dict(
        rest='để yên', pulled='bị kéo', garden='Vườn', harbour='Cảng', key='mép nét đứt: tập mở', thumbs='{} ngón tay',
        inside='không kể 0 và 1', out='có cả số 1', edges=['mép này không thuộc tập', 'mép này thuộc tập'], room='khoảng quanh 0,9', small='khoảng quanh 0,99', noroom='phía này không còn khoảng nào',
        first='khu thứ nhất', second='khu thứ hai', shared='khoảng nhỏ, nằm trong cả hai', lamps='bóng {}', post='chỉ còn lại cột đèn',
        lists=['danh sách thứ nhất', 'danh sách thứ hai', 'danh sách hai, đã đủ'], everybody='cả bốn nhà', missing='còn thiếu', nobody='khu phố rỗng thì đã có',
        towns=['tô pô tầm thường', 'Vườn và Cảng', 'tô pô rời rạc'], sets=['2 tập mở', '4 tập mở', '16 tập mở'], own='tập hợp nhà nào cũng là một',
        d1='một khu phố của nhà 1', d2='khu phố duy nhất của nhà 0', ruler='nếu có thước', half='nửa r', alone='trong khoảng này chỉ có nhà 0',
        leaves=['bỏ nhà 3 và nhà 5', 'bỏ nhà 1'], both='thuộc cả hai', on='còn nữa',
        road=[('Bản đồ cao su', 'độ dài thay đổi'), ('Danh sách', 'cái luôn giữ nguyên'), ('Một khoảng', 'ở mọi phía'),
              ('Ba điều luật', 'tất cả, hợp, giao'), ('Nhiều thị trấn', '355 với bốn nhà'), ('Không có thước', 'mà vẫn là một nơi')],
        titles=['Hai bản đồ có các nhà A, B, C, D. Trên bản đồ bị kéo, A ở xa B. Một đường nét đứt bao quanh A và B, một đường khác bao quanh C và D',
                'Hai trục số. Ở trên, đoạn giữa 0 và 1 với một khoảng quanh 0,9 và một khoảng quanh 0,99. Ở dưới, đoạn có cả điểm 1, bên phải điểm này không còn khoảng nào',
                'Bên trái, hai đoạn chồng lên nhau và một người thuộc cả hai. Bên phải, một cột đèn với năm đoạn sáng ngắn dần',
                'Ba danh sách khu phố trên bốn ngôi nhà. Hai danh sách thiếu một khu phố, vẽ màu cam. Danh sách thứ ba đầy đủ',
                'Ba lần cùng bốn ngôi nhà, với một khu phố, hai khu phố và mỗi nhà một khu phố',
                'Nhà 1 có chiếc kèn trong một khu phố riêng, nhà 0 và nhà 1 trong một khu phố. Bên cạnh là vòng tròn quanh nhà 0 có bán kính bằng nửa khoảng cách r',
                'Một dãy nhà từ 1 đến 9. Hàng dấu thứ nhất thiếu 3 và 5, hàng thứ hai thiếu 1',
                'Sáu bước: bản đồ cao su, danh sách, khoảng quanh mình, ba điều luật, nhiều thị trấn, không có thước']),
}


def zone(s, x, y, w, h, colour, opacity=.12, r=22, width=2.2, dash='8 6'):
    """A district: a dashed edge, because it is open."""
    s.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" '
          f'stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def house(s, x, y, name, k=1.0, colour=ROOF):
    """(x, y) is the middle of the floor."""
    s.rect(x - 16 * k, y - 26 * k, 32 * k, 26 * k, WALL, INK, 1.5)
    s.poly([(x - 21 * k, y - 25 * k), (x, y - 43 * k), (x + 21 * k, y - 25 * k)], colour, INK, 1.5)
    s.text(x, y - 7 * k, name, bold=True, size=max(14, round(16 * k)))


def trumpet(s, x, y):
    s.line(x, y, x + 20, y - 8, '#b98a1c', 4)
    s.poly([(x + 17, y - 7), (x + 31, y - 21), (x + 35, y - 7)], '#e3c982', '#b98a1c', 1.5)


def maps(t, num):
    s = Sheet(700, 396)
    for top, at, words in ((38, REST, t['rest']), (228, PULLED, t['pulled'])):
        k, x0 = 42, 150
        a, b, c = (x0 + at[h] * k for h in 'ABC')
        s.text(26, top + 14, words, bold=True, at='start')
        s.rect(100, top - 14, c - 100 + 144, 146, '#efe6d2', '#b9a67c', 2, r=10)
        zone(s, a - 34, top + 12, b - a + 68, 84, GREEN)
        zone(s, c - 34, top + 12, 68 + 58, 84, BLUE)
        for x, n in ((a, 'A'), (b, 'B'), (c, 'C'), (c + 58, 'D')):
            house(s, x, top + 84, n)
        s.text((a + b) / 2, top + 32, t['garden'], size=15)
        s.text(c + 29, top + 32, t['harbour'], size=15)
        s.size(a, top + 108, b, top + 108)
        s.text((a + b) / 2, top + 126, t['thumbs'].format(at['B'] - at['A']), size=14)
        s.size(b + 4, top + 108, c, top + 108)
        s.text((b + c) / 2, top + 126, t['thumbs'].format(at['C'] - at['B']), size=14)
    s.add(kit.person(KEEPER, 640, 372, 1.0, -1, 20))
    s.line(26, 384, 66, 384, INK, 2.2, '8 6')
    s.text(76, 389, t['key'], at='start', size=15)
    return s


def rooms(t, num):
    s, x = Sheet(700, 330), (lambda v: 70 + 520 * v)
    for y, closed in ((92, False), (246, True)):
        s.line(24, y, 676, y, GREY, 1.5)
        s.line(x(0), y, x(1), y, BLUE, 7)
        for v in (0, 1):
            solid = closed and v == 1
            s.add(f'<circle cx="{x(v)}" cy="{y}" r="8" fill="{BLUE if solid else "#fff"}" stroke="{BLUE}" stroke-width="2.5"/>')
            s.text(x(v), y + 32, num(v))
        s.text(x(.3), y - 18, t['out'] if closed else t['inside'], size=15)
        s.line(x(.8), y - 14, x(.95), y - 14, ORANGE, 4)
        s.dot(x(.9), y, ORANGE, 7)
        s.text(x(.9), y + 32, num(.9))
    s.text(x(.95), 62, t['room'], size=15, at='end')
    s.line(x(.98), 78, x(.995), 78, ORANGE, 4)
    s.line(x(.987), 70, x(.987), 44, GREY, 1.2)
    s.text(676, 36, t['small'], size=15, at='end')
    s.arrow(x(1) + 14, 228, x(1) + 60, 228, INK, 2)
    s.text(676, 206, t['noroom'], size=15, at='end')
    for x0, dash, fill, words in ((40, '8 6', '#fff', t['edges'][0]), (366, '', BLUE, t['edges'][1])):
        s.line(x0, 316, x0 + 40, 316, BLUE, 2.2, dash)
        s.add(f'<circle cx="{x0 + 58}" cy="316" r="7" fill="{fill}" stroke="{BLUE}" stroke-width="2.5"/>')
        s.text(x0 + 74, 321, words, size=15, at='start')
    return s


def crossing(t, num):
    s = Sheet(700, 330)
    # left: two districts and a person in both
    for y, a, b, colour, words in ((86, 30, 228, GREEN, t['first']), (150, 120, 318, BLUE, t['second'])):
        zone(s, a, y - 16, b - a, 32, colour, r=16)
        s.text((a + b) / 2 + (-46 if colour == GREEN else 68), y - 24, words, size=15)
    for x in (120, 228):
        s.line(x, 170 if x == 120 else 104, x, 236, GREY, 1.2, '3 4')
    s.line(24, 236, 326, 236, GREY, 1.5)
    s.line(120, 236, 228, 236, ORANGE, 6)
    s.add(kit.person('oliver', 184, 236, .62))
    s.text(174, 266, t['shared'], size=15)
    # right: the lamps
    s.line(346, 20, 346, 320, PALE, 2)
    x0, unit = 552, 118
    s.rect(x0 - 4, 26, 8, 262, '#6d6d6d')
    for n in range(1, 6):
        y, half = 70 + 42 * (n - 1), unit / n
        s.poly([(x0, y - 16), (x0 - half, y + 8), (x0 + half, y + 8)], '#f4d35e', opacity=.45)
        s.line(x0 - half, y + 8, x0 + half, y + 8, ORANGE, 2.4, '7 5')
        s.dot(x0, y - 16, '#e0a800', 5)
        s.text(x0 - unit - 4, y - 6, t['lamps'].format(n), size=14, at='end')
        s.text(x0 + half + 8, y + 13, '1' if n == 1 else f'1/{n}', size=14, at='start')
    s.dot(x0, 288, ORANGE, 7)
    s.text(x0, 316, t['post'], size=15)
    return s


PLACES = dict(A=(0, 0), B=(1, 0), C=(1, 1), D=(0, 1))


def block(s, x, y, step=74, k=.8):
    """Four houses in a square. The return value gives the box of a set of houses."""
    def box(names, pad=6):
        xs, ys = [PLACES[n][0] for n in names], [PLACES[n][1] for n in names]
        return x + min(xs) * step - 22 - pad, y + min(ys) * step - 38 - pad, (max(xs) - min(xs)) * step + 44 + 2 * pad, (max(ys) - min(ys)) * step + 44 + 2 * pad
    for n, (i, j) in PLACES.items():
        house(s, x + i * step, y + j * step, n, k)
    return box


def corner(s, box, colour, r=20):
    """The district ABC: the houses A and B above, C under B."""
    (x, y, _w, h), (x2, _y, w2, h2) = box('AB', 13), box('BC', 13)
    right, low = x2 + w2, y + h2
    s.add(f'<path d="M{x + r} {y} H{right - r} Q{right} {y} {right} {y + r} V{low - r} Q{right} {low} {right - r} {low} H{x2 + r} Q{x2} {low} {x2} {low - r} '
          f'V{y + h} H{x + r} Q{x} {y + h} {x} {y + h - r} V{y + r} Q{x} {y} {x + r} {y} Z" fill="{colour}" fill-opacity=".07" stroke="{colour}" '
          f'stroke-width="{3 if colour == ORANGE else 2.2}" stroke-dasharray="8 6"/>')


def tickets(t, num):
    s = Sheet(700, 306)
    for i, (sets, gone) in enumerate(((('A', 'B'), ('AB',)), (('AB', 'BC'), ('B',)), (('AB', 'BC', 'B'), ()))):
        x0 = 14 + i * 230
        s.rect(x0, 12, 212, 282, SAND, '#c9bfa5', 1.5, r=8)
        s.text(x0 + 106, 36, t['lists'][i], bold=True, size=15 if i < 2 else 14)
        box = block(s, x0 + 64, 108, step=84)
        zone(s, *box('ABCD', 20), GREY, .06, 34, 1.8)
        if i:
            corner(s, box, ORANGE if i == 1 else BLUE)
        for name in sets:
            zone(s, *box(name, 8 if len(name) == 2 else (1 if i == 2 else 5)), BLUE, .1)
        for name in gone:
            zone(s, *box(name, 8 if len(name) == 2 else 0), ORANGE, .12, width=3)
        if gone:
            s.text(x0 + 106, 262, t['missing'] + ': ' + ('AB' if i == 0 else 'B, ABC'), size=15, bold=True)
        s.text(x0 + 106, 284, t['nobody'], size=14)
    assert len(REPAIRED) == 6
    return s


def towns(t, num):
    s = Sheet(700, 300)
    for i in range(3):
        x0 = 14 + i * 230
        box = block(s, x0 + 64, 114, step=84)
        zone(s, *box('ABCD', 16), GREY if i else BLUE, .06 if i else .12, 30, 1.8 if i else 2.2)
        for name in ((), ('AB', 'CD'), 'ABCD')[i]:
            zone(s, *box(name, 6), BLUE)
        s.text(x0 + 106, 34, t['towns'][i], bold=True)
        s.text(x0 + 106, 266, t['sets'][i], size=15)
    s.text(14 + 460 + 106, 286, t['own'], size=14)
    return s


def trumpeter(t, num):
    s = Sheet(700, 310)
    zone(s, 36, 60, 274, 132, BLUE)
    zone(s, 206, 78, 90, 98, ORANGE, .14)
    house(s, 88, 160, '0', 1.2)
    house(s, 246, 160, '1', 1.2)
    trumpet(s, 256, 112)
    s.text(251, 34, t['d1'], size=15)
    s.line(251, 42, 251, 76, GREY, 1.2)
    s.text(173, 222, t['d2'], size=15)
    s.line(360, 20, 360, 280, PALE, 2)
    # with a ruler
    a, b = 470, 640
    s.ring(a, 140, 84, colour=ORANGE, width=2.2)
    house(s, a, 158, '0', 1.2)
    house(s, b, 158, '1', 1.2)
    s.size(a, 240, a + 84, 240)
    s.text(a - 10, 245, t['half'], size=14, at='end')
    s.size(a, 262, b, 262)
    s.text(a - 10, 267, 'r', italic=True, at='end')
    s.text(530, 34, t['ruler'], bold=True)
    s.text(530, 294, t['alone'], size=15)
    return s


def street(t, num):
    s = Sheet(700, 236)
    step, x0 = 56, 190
    for i in range(9):
        x = x0 + i * step
        house(s, x, 72, str(i + 1), .95)
        for y, out, colour in ((112, (3, 5), GREEN), (156, (1,), BLUE)):
            if i + 1 in out:
                s.add(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{GREY}" stroke-width="2"/>')
            else:
                s.dot(x, y, colour, 11)
        if i + 1 not in (1, 3, 5):
            s.dot(x, 200, ORANGE, 11)
    for y, words in ((112, t['leaves'][0]), (156, t['leaves'][1]), (200, t['both'])):
        s.text(12, y + 5, words, size=15, at='start')
    s.arrow(x0 + 8 * step + 24, 62, 690, 62, GREY, 2)
    s.text(690, 20, t['on'], size=14, at='end')
    return s


def road(t, num):
    s = Sheet(700, 220)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((maps, rooms, crossing, tickets, towns, trumpeter, street, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
