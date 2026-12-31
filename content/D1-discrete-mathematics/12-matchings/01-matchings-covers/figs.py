"""The eight pictures of D1 12.1: the board with ribbons, pairs, guards, dancers and a ring."""
from math import cos, pi, sin

from kit import cat, person
from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import ALICE, CHAIN, GUARDS, JOBS, LINES, OLIVER, PEOPLE, RING

CLERK = ('abel', dict(coat='#3d5a50', hair='#6b4a2b'))
TEXT = {
    'en': dict(
        names=dict(baker='baker', smith='smith', fiddler='fiddler', gardener='gardener', sailor='sailor', lamps='lamps', soup='soup', flags='flags', chairs='chairs', gate='gate'),
        order=['chairs', 'flags', 'gate', 'lamps', 'soup'], can='people', do='jobs', stuck='their jobs are taken', one='one pair', two='two pairs',
        ways=['first way', 'second way', 'third way'], pair='a pair', guard='a guard',
        road=[('Five offers', 'who can do what'), ('Ribbons', 'a graph with two sides'), ('Pairs', 'one hand for each card'),
              ('Stuck at three', 'not yet the best'), ('Guards', 'each pair needs its own'), ('Four and four', 'no more is possible')],
        titles=['A board with five people on the left, five jobs on the right and ten ribbons. The clerk stands beside it and the cat sits below',
                'The same board. The jobs stand in the order of the alphabet, and the ribbons cross in another way',
                'Three thick lines: baker and lamps, smith and flags, fiddler and soup. The gardener and the sailor have no pair',
                'Two small boards with two people and two jobs: on the left one pair, on the right two pairs',
                'Four dancers in three squares, with two pairs in each',
                'The board with four pairs, and a shield on the baker, the fiddler, the lamps and the flags',
                'Five children in a ring, with two pairs and three shields',
                'Six steps: offers, ribbons, pairs, stuck at three, guards, four and four']),
    'vi': dict(
        names=dict(baker='thợ bánh', smith='thợ rèn', fiddler='vĩ cầm', gardener='làm vườn', sailor='thủy thủ', lamps='đèn', soup='súp', flags='cờ', chairs='ghế', gate='cổng'),
        order=['gate', 'flags', 'lamps', 'chairs', 'soup'], can='người', do='việc', stuck='việc đã có người', one='một cặp', two='hai cặp',
        ways=['cách thứ nhất', 'cách thứ hai', 'cách thứ ba'], pair='một cặp', guard='một lính gác',
        road=[('Năm người giúp', 'ai biết làm việc gì'), ('Ruy băng', 'đồ thị có hai bên'), ('Các cặp', 'mỗi thẻ một bàn tay'),
              ('Tắc ở số ba', 'chưa phải nhiều nhất'), ('Lính gác', 'mỗi cặp một lính riêng'), ('Bốn và bốn', 'không thể nhiều hơn')],
        titles=['Tấm bảng có năm người bên trái, năm việc bên phải và mười dải ruy băng. Bác thư ký đứng cạnh, con mèo ngồi dưới',
                'Vẫn tấm bảng ấy. Các việc xếp theo thứ tự chữ cái, ruy băng bắt chéo kiểu khác',
                'Ba nét đậm: thợ bánh với đèn, thợ rèn với cờ, anh kéo vĩ cầm với súp. Người làm vườn và thủy thủ chưa có cặp',
                'Hai tấm bảng nhỏ, mỗi bảng hai người hai việc: bên trái một cặp, bên phải hai cặp',
                'Bốn người khiêu vũ trong ba hình vuông, mỗi hình có hai cặp',
                'Tấm bảng với bốn cặp, và khiên ở thợ bánh, anh kéo vĩ cầm, đèn và cờ',
                'Năm em nhỏ thành vòng tròn, có hai cặp và ba chiếc khiên',
                'Sáu bước: xung phong, ruy băng, các cặp, tắc ở số ba, lính gác, bốn và bốn']),
}


def shield(s, x, y, k=1.0):
    """A guard: an orange shield with a white cross."""
    s.path(f'M{x - 14 * k:.1f} {y - 14 * k:.1f}H{x + 14 * k:.1f}V{y + 2 * k:.1f}C{x + 14 * k:.1f} {y + 12 * k:.1f} {x + 5 * k:.1f} {y + 16 * k:.1f} {x:.1f} {y + 19 * k:.1f}'
           f'C{x - 5 * k:.1f} {y + 16 * k:.1f} {x - 14 * k:.1f} {y + 12 * k:.1f} {x - 14 * k:.1f} {y + 2 * k:.1f}z', ORANGE, '#fff', 2)
    s.line(x, y - 9 * k, x, y + 11 * k, '#fff', 2.5)
    s.line(x - 9 * k, y - 2 * k, x + 9 * k, y - 2 * k, '#fff', 2.5)


def board(s, t, people, jobs, lines, x1, x2, y0, dy, pairs=(), guards=(), loose=()):
    at = {p: (x1, y0 + i * dy) for i, p in enumerate(people)} | {j: (x2, y0 + i * dy) for i, j in enumerate(jobs)}
    for a, b in lines:
        if (a, b) not in pairs:
            s.line(*at[a], *at[b], '#a9a9a9', 1.8)
    for a, b in pairs:
        s.line(*at[a], *at[b], BLUE, 6)
    taken = {e for pair in pairs for e in pair}
    for name, (x, y) in at.items():
        if name in guards:
            shield(s, x, y)
        elif name in taken:
            s.dot(x, y, BLUE, 9)
        else:
            s.add(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>')
        away = 24 if name in guards else 18
        s.text(x - away - 4 * (name in loose) if x == x1 else x + away, y + 6, t['names'][name], at='end' if x == x1 else 'start', size=17, bold=name in loose)
    return at


def first(t, num):
    s = Sheet(700, 330)
    s.rect(150, 12, 420, 306, SAND, INK, r=10)
    s.text(258, 44, t['can'], at='end', size=15, bold=True)
    s.text(472, 44, t['do'], at='start', size=15, bold=True)
    board(s, t, PEOPLE, JOBS, LINES, 270, 460, 78, 53)
    s.add(person(CLERK, 80, 316, 1.25, 1, 12), cat(630, 316, 1.0, look=-1))
    return s


def again(t, num):
    s = Sheet(700, 290)
    board(s, t, PEOPLE, t['order'], LINES, 230, 470, 30, 57)
    return s


def oliver(t, num):
    s = Sheet(700, 290)
    at = board(s, t, PEOPLE, JOBS, LINES, 290, 520, 30, 57, OLIVER, loose=('gardener', 'sailor'))
    for p in ('gardener', 'sailor'):
        s.ring(*at[p], 13, colour=ORANGE, width=2.5)
    s.path('M168 196C146 200 146 262 168 266', stroke=INK, width=1.5)
    s.text(142, 236, t['stuck'], at='end', size=14)
    return s


def small(t, num):
    s = Sheet(700, 180)
    for x, pairs, word in ((0, CHAIN[1:2], t['one']), (350, (CHAIN[0], CHAIN[2]), t['two'])):
        board(s, t, ['baker', 'gardener'], ['lamps', 'soup'], [(p, j) for p, j in LINES if p in ('baker', 'gardener')], x + 125, x + 245, 36, 74, pairs)
        s.text(x + 185, 164, word, bold=True)
    s.line(350, 20, 350, 160, '#d0d0d0', 1.5)
    return s


def dancers(t, num):
    s = Sheet(700, 210)
    for k, pairs in enumerate((((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))):
        x0 = 72 + k * 230
        at = [(x0, 30), (x0 + 96, 30), (x0, 126), (x0 + 96, 126)]
        for a in range(4):
            for b in range(a):
                s.line(*at[a], *at[b], '#c4c4c4', 1.8)
        for a, b in pairs:
            s.line(*at[a], *at[b], BLUE, 6)
        for i, (x, y) in enumerate(at):
            s.dot(x, y, BLUE, 14, label=i + 1)
        s.text(x0 + 48, 184, t['ways'][k])
    return s


def guarded(t, num):
    s = Sheet(700, 340)
    board(s, t, PEOPLE, JOBS, LINES, 230, 470, 30, 57, ALICE, GUARDS)
    s.line(190, 316, 230, 316, BLUE, 6)
    s.text(242, 322, t['pair'], at='start', size=15)
    shield(s, 392, 313, .8)
    s.text(414, 322, t['guard'], at='start', size=15)
    return s


def ring(t, num):
    s, at = Sheet(700, 290), [(350 + 112 * sin(2 * pi * i / 5), 142 - 112 * cos(2 * pi * i / 5)) for i in range(5)]
    for a, b in RING:
        pair = (a, b) in ((1, 2), (3, 4))
        s.line(*at[a], *at[b], BLUE if pair else '#a9a9a9', 6 if pair else 1.8)
    for i, (x, y) in enumerate(at):
        if i in (1, 3, 0):
            shield(s, x, y)
        else:
            s.dot(x, y, BLUE, 9)
    s.line(530, 104, 566, 104, BLUE, 6)
    s.text(578, 110, t['pair'], at='start', size=15)
    shield(s, 548, 152, .8)
    s.text(578, 160, t['guard'], at='start', size=15)
    assert all(a in (1, 3, 0) or b in (1, 3, 0) for a, b in RING)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((first, again, oliver, small, dancers, guarded, ring, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
