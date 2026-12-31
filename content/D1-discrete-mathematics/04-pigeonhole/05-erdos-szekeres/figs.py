"""The seven pictures of D1 4.5: the queue, two stairs, the cards, two people, the wall of cards, nine and the tenth, and the road."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import NINE, QUEUE, cards

WOOD, SEA = '#ead9b5', '#cfe0e8'
COATS = ('#b9574b', '#5a7d9a', '#8a6a4a', '#6d8f5e', '#a06f9c', '#c9a24a', '#4f8b8b', '#8c8c98', '#c07f56', '#6b6fa8')
SKIN = ('#f0cfae', '#d9a77e', '#8f5f41', '#e8bd97')
TEXT = {
    'en': dict(
        up='Up', down='Down', grows='grows', rises='rises', falls='falls', earlier='earlier', later='later', taller='later and taller', shorter='later and shorter', tenth='the tenth',
        road=[('A row of ten', 'is there a stair of four?'), ('Two numbers', 'Up and Down for each'), ('No equal cards', 'the later one gains'),
              ('Only nine', 'cards with 1, 2 and 3'), ('Ten people', 'somebody has a 4'), ('Nine can avoid it', 'three falling groups')],
        titles=['Ten people of different heights on a landing, with the numbers 4, 7, 2, 9, 5, 1, 8, 3, 10, 6 from left to right',
                'The queue twice. Above, the people 4, 7, 9 and 10 are joined by a rising line. Below, the people 7, 5 and 3 are joined by a falling line',
                'The queue with a card under each person: 1 1, 2 1, 1 2, 3 1, 2 2, 1 3, 3 2, 2 3, 4 1, 3 3',
                'Two pairs of people. On the left the later one is taller and an arrow at Up goes upwards. On the right the later one is shorter and an arrow at Down goes upwards',
                'A wall of nine holes with the columns Up 1 to 3 and the rows Down 1 to 3. The holes hold the people 4, 7, 9, then 2, 5, 8, then 1, 3, 6. Number 10 stands outside at Up 4',
                'Nine people in three falling groups, 3 2 1, 6 5 4, 9 8 7, and a dashed tenth place, once above and once below the last one',
                'Six boxes: a row of ten, two numbers, no equal cards, only nine, ten people, nine can avoid it']),
    'vi': dict(
        up='Lên', down='Xuống', grows='tăng', rises='cao dần', falls='thấp dần', earlier='đứng trước', later='đứng sau', taller='đứng sau và cao hơn', shorter='đứng sau và thấp hơn', tenth='người thứ mười',
        road=[('Hàng mười người', 'có cầu thang bốn người?'), ('Hai con số', 'số Lên và số Xuống'), ('Không trùng thẻ', 'người đứng sau hơn một số'),
              ('Chỉ chín thẻ', 'ghi các số 1, 2 và 3'), ('Mười người', 'có người mang số 4'), ('Chín thì tránh được', 'ba nhóm thấp dần')],
        titles=['Mười người cao thấp khác nhau trên bến phà, từ trái sang phải mang các số 4, 7, 2, 9, 5, 1, 8, 3, 10, 6',
                'Hàng người vẽ hai lần. Ở trên, những người số 4, 7, 9 và 10 được nối bằng một đường đi lên. Ở dưới, những người số 7, 5 và 3 được nối bằng một đường đi xuống',
                'Hàng người, dưới mỗi người có một tấm thẻ: 1 1, 2 1, 1 2, 3 1, 2 2, 1 3, 3 2, 2 3, 4 1, 3 3',
                'Hai cặp người. Bên trái, người đứng sau cao hơn và mũi tên cạnh chữ Lên hướng lên. Bên phải, người đứng sau thấp hơn và mũi tên cạnh chữ Xuống hướng lên',
                'Bức tường chín ô, cột là số Lên từ 1 đến 3, hàng là số Xuống từ 1 đến 3. Trong các ô có những người số 4, 7, 9, rồi 2, 5, 8, rồi 1, 3, 6. Số 10 đứng ngoài, ở số Lên 4',
                'Chín người trong ba nhóm thấp dần, 3 2 1, 6 5 4, 9 8 7, và chỗ thứ mười vẽ nét đứt, một lần cao hơn và một lần thấp hơn người cuối',
                'Sáu khung: hàng mười người, hai con số, không trùng thẻ, chỉ chín thẻ, mười người, chín thì tránh được']),
}


def tall(h):
    return 40 + 8.4 * h


def person(s, x, y, h, k=1.0, pale=False, number=True):
    """A person who stands at (x, y). h from 1 to 10 gives the height."""
    top, o = tall(h) * k, .28 if pale else 1
    i = round(h) - 1
    coat, skin = COATS[i % 10], SKIN[i * 3 % 4]
    legs = 12 * k
    s.add(f'<g opacity="{o}"><path d="M{x - 5 * k} {y}V{y - legs}M{x + 5 * k} {y}V{y - legs}" stroke="{INK}" stroke-width="{4 * k}"/>'
          f'<path d="M{x - 13 * k} {y - legs + 2}L{x - 8 * k:.1f} {y - top + 17 * k:.1f}Q{x} {y - top + 12 * k:.1f} {x + 8 * k:.1f} {y - top + 17 * k:.1f}L{x + 13 * k} {y - legs + 2}Z" fill="{coat}" stroke="{INK}" stroke-width="1.2"/>'
          f'<circle cx="{x}" cy="{y - top + 9 * k:.1f}" r="{9 * k}" fill="{skin}" stroke="{INK}" stroke-width="1.2"/>')
    if i % 3 == 0:
        s.add(f'<path d="M{x - 13 * k} {y - top + 5 * k:.1f}H{x + 13 * k}M{x - 8 * k} {y - top + 4 * k:.1f}v{-7 * k}h{16 * k}v{7 * k}" fill="{INK}" stroke="{INK}" stroke-width="{2.4 * k}"/>')
    elif i % 3 == 1:
        s.add(f'<path d="M{x - 9.5 * k} {y - top + 9 * k:.1f}a{9.5 * k} {10 * k} 0 0 1 {19 * k} 0q{-9 * k} {-6 * k} {-19 * k} 0Z" fill="#6b4a2f" stroke="{INK}" stroke-width=".8"/>')
    s.add('</g>')
    if number:
        s.dot(x, y + 17, '#fff' if pale else INK, 12)
        if pale:
            s.ring(x, y + 17, 12, colour=GREY, width=1, dash='')
        s.text(x, y + 22, h, GREY if pale else '#fff', size=15, bold=True)


def deck(s, y, x1=14, x2=686):
    s.rect(x1, y, x2 - x1, 7, WOOD, INK, 1.2)


def at(k):
    return 62 + k * 64


def queue(t, num):
    s = Sheet(700, 228)
    s.rect(0, 120, 700, 60, SEA)
    deck(s, 180)
    for k, h in enumerate(QUEUE):
        person(s, at(k), 180, h, 1.05)
    return s


def two(t, num):
    s = Sheet(700, 400)
    for y, stair, colour, word in ((160, (4, 7, 9, 10), ORANGE, t['rises']), (350, (7, 5, 3), BLUE, t['falls'])):
        deck(s, y)
        for k, h in enumerate(QUEUE):
            person(s, at(k), y, h, 1, h not in stair)
        pts = [(at(QUEUE.index(h)), y - tall(h) - 11) for h in stair]
        for a, b in zip(pts, pts[1:], strict=False):
            s.arrow(*a, *b, colour, 3)
        s.text(40, y - 128, word, '#a34f00' if colour == ORANGE else BLUE, at='start', size=18, bold=True)
    return s


def card(s, x, y, up, down, k=1.0, hot=False):
    s.rect(x - 15 * k, y, 30 * k, 50 * k, '#fff', INK, 1.3, r=4)
    s.line(x - 15 * k, y + 25 * k, x + 15 * k, y + 25 * k, GREY, 1)
    s.text(x, y + 19 * k, up, '#a34f00', size=17 * k, bold=True)
    s.text(x, y + 44 * k, down, BLUE, size=17 * k, bold=True)


def cardrow(t, num):
    s = Sheet(700, 262)
    deck(s, 138, 60, 694)
    for k, (h, c) in enumerate(zip(QUEUE, cards(QUEUE), strict=True)):
        x = 90 + k * 62
        person(s, x, 138, h, .95)
        card(s, x, 190, *c)
    s.text(8, 209, t['up'], '#a34f00', at='start', bold=True)
    s.text(8, 234, t['down'], BLUE, at='start', bold=True)
    return s


def pair(t, num):
    s = Sheet(700, 262)
    for x, a, b, head, which in ((30, 5, 9, t['taller'], 0), (380, 9, 5, t['shorter'], 1)):
        s.text(x + 145, 26, head, bold=True, size=17)
        deck(s, 190, x, x + 290)
        person(s, x + 60, 190, a, 1.05, number=False)
        person(s, x + 160, 190, b, 1.05, number=False)
        s.arrow(x + 60, 190 - tall(a) * 1.05 - 12, x + 156, 190 - tall(b) * 1.05 - (10 if b > a else 14), ORANGE if which == 0 else BLUE, 3)
        s.text(x + 60, 222, t['earlier'])
        s.text(x + 160, 222, t['later'])
        s.text(x + 212, 120, t['down'] if which else t['up'], BLUE if which else '#a34f00', at='start', size=18, bold=True)
        s.text(x + 212, 142, t['grows'], BLUE if which else '#a34f00', at='start', size=18, bold=True)
        s.arrow(x + 278, 138, x + 278, 90, BLUE if which else ORANGE, 4)
    return s


def wall(t, num):
    s = Sheet(700, 400)
    x, y, u = 150, 60, 104
    s.rect(x, y, 3 * u, 3 * u, WOOD, INK, 1.6, r=6)
    who = {c: h for h, c in zip(QUEUE, cards(QUEUE), strict=True)}
    for up in (1, 2, 3, 4):
        cx = x + (up - .5) * u + (24 if up == 4 else 0)
        s.text(cx, y - 14, f"{t['up']} {up}", '#a34f00', bold=True)
        for down in (1, 2, 3):
            if (up, down) in who:
                cy = y + (down - .5) * u
                if up < 4:
                    s.dot(cx, cy, '#fff', 46)
                    s.ring(cx, cy, 46, colour=INK, width=1.3, dash='')
                h = who[up, down]
                person(s, cx - 12, cy + 34, h, .55, number=False)
                s.dot(cx + 22, cy + 2, INK if up < 4 else ORANGE, 13)
                s.text(cx + 22, cy + 7, h, '#fff', size=15, bold=True)
    for down in (1, 2, 3):
        s.text(x - 16, y + (down - .5) * u + 5, f"{t['down']} {down}", BLUE, at='end', bold=True)
    s.ring(x + 3.5 * u + 24, y + u / 2, 46, colour=ORANGE, width=2)
    return s


def nine(t, num):
    s = Sheet(700, 250)
    deck(s, 190)
    for k, h in enumerate(NINE):
        person(s, 44 + k * 52 + k // 3 * 12, 190, h, 1)
    x = 594
    for h, colour in ((9.8, ORANGE), (5, BLUE)):
        top = 190 - tall(h)
        s.path(f'M{x - 14} 188L{x - 9} {top + 18:.1f}M{x + 14} 188L{x + 9} {top + 18:.1f}', stroke=colour, width=2, extra='stroke-dasharray="5 4"')
        s.ring(x, top + 9, 10, colour=colour, width=2)
    s.text(x, 215, t['tenth'], bold=True)
    last = 44 + 8 * 52 + 24
    s.arrow(last + 14, 190 - tall(7) - 2, x - 16, 190 - tall(9.8) + 6, ORANGE, 3)
    s.arrow(last + 14, 190 - tall(7) + 14, x - 16, 190 - tall(5) + 6, BLUE, 3)
    s.text(x, 48, t['rises'], '#a34f00', bold=True)
    s.text(x + 20, 134, t['falls'], BLUE, at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((queue, two, cardrow, pair, wall, nine, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
