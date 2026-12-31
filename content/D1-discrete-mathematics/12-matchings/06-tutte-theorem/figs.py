"""The seven pictures of D1 12.6: the sixteen guests, the walk of the clerk, small companies, an odd group, ten musicians, the eighth boat, the road."""
from math import cos, pi, sin

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CLERK, COACH, FIVE, GUESTS, KNOWN, RING3, RING5, RING6, SEVEN, STAR, TEN

TEXT = {
    'en': dict(
        coaches=['red coach', 'blue coach', 'yellow coach'], clerk='the clerk', shore='on the shore', five='5, odd', small=['3 in a ring', '5 in a ring', 'one with 3 friends', '6 in a ring'],
        group='odd group', inside='7 lines inside', ends='15 ends in all', walkers='out for a walk', one='one line: a bridge', three='no bridge: at least three', new='just introduced',
        road=[('Seven boats', 'and two on the shore'), ('A walk', 'three groups of five'), ('The only obstacle', 'Tutte, on trust'),
              ('An odd number', 'of lines goes out'), ('Ten musicians', 'no bridge, five boats'), ('A handshake', 'the eighth boat')],
        titles=['A clerk in the middle and three groups of five dots around him. Each dot has three lines, and seven lines are thick',
                'The same drawing with the clerk drawn as a white dot. Each group of five stands in a frame',
                'Four small drawings: a ring of three, a ring of five, a star with three arms and a ring of six. Odd groups stand in frames',
                'A group of five with one line that goes out, and a frame for a group with three lines that go out',
                'Five dots outside and five inside. Five thick lines join each outer dot to an inner one',
                'The first drawing once more with a new thick line between the blue and the yellow coach',
                'Six steps: seven boats, a walk, the only obstacle, an odd number, ten musicians, a handshake']),
    'vi': dict(
        coaches=['xe đỏ', 'xe xanh', 'xe vàng'], clerk='bác thư ký', shore='ở trên bờ', five='5, số lẻ', small=['vòng 3 người', 'vòng 5 người', 'một người có 3 bạn', 'vòng 6 người'],
        group='nhóm lẻ', inside='7 đường bên trong', ends='tất cả 15 đầu đường', walkers='đang đi dạo', one='một đường: cạnh cầu', three='không cạnh cầu: ít nhất ba', new='vừa được giới thiệu',
        road=[('Bảy chiếc thuyền', 'và hai người trên bờ'), ('Một người đi dạo', 'ba nhóm năm người'), ('Vật cản duy nhất', 'Tutte, tạm tin'),
              ('Số đường đi ra', 'luôn là số lẻ'), ('Mười nhạc công', 'không cạnh cầu, năm thuyền'), ('Một cái bắt tay', 'chiếc thuyền thứ tám')],
        titles=['Bác thư ký ở giữa, xung quanh là ba nhóm năm chấm. Mỗi chấm có ba đường, và bảy đường được vẽ đậm',
                'Vẫn hình ấy, bác thư ký là chấm trắng. Mỗi nhóm năm người nằm trong một khung',
                'Bốn hình nhỏ: vòng ba, vòng năm, hình sao ba cánh và vòng sáu. Các nhóm lẻ nằm trong khung',
                'Một nhóm năm người có một đường đi ra, và khung của một nhóm có ba đường đi ra',
                'Năm chấm vòng ngoài, năm chấm vòng trong. Năm đường đậm nối mỗi chấm ngoài với một chấm trong',
                'Hình đầu tiên thêm một đường đậm mới giữa xe xanh và xe vàng',
                'Sáu bước: bảy chiếc thuyền, một người đi dạo, vật cản duy nhất, số đường đi ra, mười nhạc công, một cái bắt tay']),
}
RED, YELLOW, THIN = '#b5473c', '#c79a2b', '#a9a9a9'
COLOUR = [RED, BLUE, YELLOW]
WAY = [pi, 0, pi / 2]


def places():
    """Where the sixteen stand: the clerk at (350, 84), the coaches to the left, to the right and below."""
    at = {CLERK: (350, 84)}
    for c, w in enumerate(WAY):
        for i, (r, d) in enumerate(((76, 0), (136, -44), (136, 44), (208, -36), (208, 36))):
            at[5 * c + i] = (350 + r * cos(w) - d * sin(w), 84 + r * sin(w) + d * cos(w))
    return at


def person_dot(s, x, y, fill, r=8):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill or "#fff"}" stroke="{fill or INK}" stroke-width="2.4"/>')


def company(s, t, thick, walk=False, frames=False):
    at = places()
    if frames:
        for x, y, w, h in ((118, 24, 180, 118), (402, 24, 180, 118), (286, 148, 128, 172)):
            s.rect(x, y, w, h, SAND, INK, 1.6, r=12)
    for a, b in GUESTS:
        if walk and CLERK in (a, b):
            s.line(*at[a], *at[b], THIN, 1.8, dash='5 5')
        else:
            on = (a, b) in thick
            s.line(*at[a], *at[b], INK if on else THIN, 6 if on else 1.8)
    for v, (x, y) in at.items():
        person_dot(s, x, y, (None if walk else INK) if v == CLERK else COLOUR[v // 5])
    s.text(350, 60, t['clerk'], size=16, bold=True)
    return at


def label_coaches(s, t, below=''):
    for x, y, at, i in ((130, 172, 'start', 0), (570, 172, 'end', 1), (426, 296, 'start', 2)):
        s.text(x, y, t['coaches'][i], COLOUR[i] if i != 2 else '#8d6a12', at=at, size=16, bold=True)
        if below:
            s.text(x, y + 21, below, at=at, size=15)


def sixteen(t, num):
    s = Sheet(700, 330)
    at = company(s, t, SEVEN)
    label_coaches(s, t)
    for v in KNOWN:
        s.ring(*at[v], 16, 16, ORANGE, 2.6)
    s.ring(56, 292, 12, 12, ORANGE, 2.6)
    s.text(76, 297, t['shore'], at='start', size=15)
    s.add(cat(652, 316, .9, look=-1))
    return s


def walk(t, num):
    s = Sheet(700, 330)
    company(s, t, [], walk=True, frames=True)
    label_coaches(s, t, t['five'])
    s.add(person(('abel', dict(coat='#3d5a50', hair='#6b4a2b')), 640, 310, .95, 1))
    return s


def small(t, num):
    s = Sheet(700, 210)
    for i, (n, lines, away) in enumerate(((3, RING3, ()), (5, RING5, ()), (4, STAR, (0,)), (6, RING6, (0, 2, 4)))):
        x, y, r = 92 + 172 * i, 96, (40, 46, 0, 52)[i]
        if n == 4:
            at = [(x, y)] + [(x + 56 * cos(-pi / 2 + 2 * pi * k / 3), y + 6 + 56 * sin(-pi / 2 + 2 * pi * k / 3)) for k in range(3)]
        else:
            at = [(x + r * cos(-pi / 2 + 2 * pi * k / n), y + r * sin(-pi / 2 + 2 * pi * k / n)) for k in range(n)]
        if not away:
            s.rect(x - 68, 22, 136, 136, SAND, INK, 1.6, r=12)
        for a, b in lines:
            s.line(*at[a], *at[b], THIN if away else INK, 2, dash='5 5' if away else None)
        for v, (px, py) in enumerate(at):
            if away and v not in away:
                s.rect(px - 17, py - 17, 34, 34, SAND, INK, 1.6, r=8)
            person_dot(s, px, py, None if v in away else BLUE)
        s.text(x, 192, t['small'][i], size=15, bold=True)
    return s


def outgoing(t, num):
    s = Sheet(700, 280)
    for left, k in ((20, 1), (365, 3)):
        s.rect(left, 44, 180, 160, SAND, INK, 1.6, r=12)
        s.text(left + 90, 32, t['group'], size=16, bold=True)
        s.text(left + 270, 32, t['walkers'], size=15)
        ys = [124] if k == 1 else [74, 124, 174]
        for y in ys:
            s.line(left + (152 if k == 1 else 140), y, left + 262, y, ORANGE, 4)
            person_dot(s, left + 270, y, None)
        if k == 1:
            at = [(left + 152, 124), (left + 98, 80), (left + 98, 168), (left + 30, 90), (left + 30, 158)]
            for a, b in COACH:
                s.line(*at[a], *at[b], INK, 2)
            for x, y in at:
                person_dot(s, x, y, BLUE)
        else:
            for y in ys:
                person_dot(s, left + 140, y, BLUE)
            s.text(left + 66, 134, 'k', size=28, italic=True)
        s.text(left + 160, 268, t['one' if k == 1 else 'three'], ORANGE, size=16, bold=True)
    s.text(110, 226, t['inside'], size=15)
    s.text(110, 246, t['ends'], GREY, size=14)
    return s


def ten(t, num):
    s = Sheet(700, 310)
    at = [(350 + r * cos(-pi / 2 + 2 * pi * k / 5), 166 + r * sin(-pi / 2 + 2 * pi * k / 5)) for r in (136, 66) for k in range(5)]
    for a, b in TEN:
        on = (a, b) in FIVE
        s.line(*at[a], *at[b], BLUE if on else THIN, 7 if on else 2)
    for x, y in at:
        person_dot(s, x, y, INK, 9)
    s.add(person(('oliver', dict()), 110, 290, 1.1, 1, 20), cat(590, 290, 1.0, look=-1))
    return s


def eighth(t, num):
    s = Sheet(700, 330)
    at = company(s, t, SEVEN)
    label_coaches(s, t)
    (x1, y1), (x2, y2) = (at[v] for v in KNOWN)
    s.line(x1, y1, x2, y2, ORANGE, 7)
    for v in KNOWN:
        person_dot(s, *at[v], COLOUR[v // 5])
    s.line(28, 292, 62, 292, ORANGE, 7)
    s.text(72, 297, t['new'], at='start', size=15)
    s.add(person(('abel', dict(coat='#3d5a50', hair='#6b4a2b')), 640, 316, .9, -1, 25))
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((sixteen, walk, small, outgoing, ten, eighth, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
