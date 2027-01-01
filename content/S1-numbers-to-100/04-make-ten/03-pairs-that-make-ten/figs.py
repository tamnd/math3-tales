"""Pictures of "Buns for the Empty Seats". The board on the landing, the ferry from above with its ten seats, and the buns."""
import kit
from landing import DARK, INK, RUST, WOOD, ferry, head, seat
from sheet import Sheet, both

SEATS = 10
FERRIES = {'02': 6, '05': 8, '07': 4}                # the picture and the people who sit there
BOARDS = {'01': 4, '03': 2, '06': 6}                 # the picture and the free seats
NEW = {'02': 0, '05': 4, '07': 2}                    # each ferry has other people: the first hat in the list of colours
assert [SEATS - n for n in FERRIES.values()] == list(BOARDS.values())
PAIRS = [(5, 5), (6, 4), (7, 3), (8, 2), (9, 1), (10, 0)]
assert all(a + b == SEATS for a, b in PAIRS) and [a for a, _ in PAIRS] == list(range(5, 11))
FINGERS, UNDER, FOLDED = 10, 3, 2
assert FINGERS - FOLDED == FERRIES['05'] and FOLDED == BOARDS['03']
COATS = ('#cf4a3c', '#3f78b5', '#5f8f5b', '#8161ab', '#edc03e', '#4a5560')    # no brown hat: it looks like a bun

TEXT = {
    'en': dict(
        t01='The board on the hut says: 4 free', t03='The board on the hut says: 2 free', t06='The board on the hut says: 6 free',
        t02='The ferry from above. People with hats sit on some seats, and a bun lies on each empty seat',
        t04='The two hands of Oliver. Two fingers are folded down, and the others stand up',
        t05='The ferry from above with other people. Each passenger has a bun, and the empty seats have none',
        t07='The ferry from above with fewer people. Each one has a bun, and the other seats are empty',
        t08='Six small ferries, with one person more in each new one. Below each ferry stands how many people sit, and how many seats are free',
        t09='Two hands drawn on paper. A striped sock lies over some of the fingers',
        free='free'),
    'vi': dict(
        t01='Tấm bảng trên bến ghi: 4 chỗ trống', t03='Tấm bảng trên bến ghi: 2 chỗ trống', t06='Tấm bảng trên bến ghi: 6 chỗ trống',
        t02='Con đò nhìn từ trên xuống. Mấy ghế có khách đội mũ ngồi, mỗi ghế trống có một chiếc bánh mì',
        t04='Hai bàn tay của Oliver. Hai ngón gập xuống, các ngón khác giơ lên',
        t05='Con đò nhìn từ trên xuống, có khách mới. Mỗi người khách có một chiếc bánh mì, ghế trống thì không có',
        t07='Con đò nhìn từ trên xuống, khách ít hơn. Mỗi người có một chiếc bánh mì, các ghế khác trống',
        t08='Sáu con đò nhỏ, mỗi con đò thêm một người khách. Dưới mỗi con đò ghi số người ngồi và số ghế trống',
        t09='Hai bàn tay vẽ trên giấy. Một chiếc tất kẻ sọc nằm đè lên mấy ngón tay',
        free='chỗ trống'),
}


def bun(x, y, k=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="#8f5a1f" stroke-width="2" stroke-linejoin="round"><path d="M-19 9 Q-23 -14 0 -16 Q23 -14 19 9 Q0 15 -19 9 Z" fill="#e0a04a"/>'
            '<path d="M-9 -9 L-5 1 M1 -11 L4 0 M10 -8 L13 1" fill="none" stroke="#fbe3b4" stroke-width="2.6" stroke-linecap="round"/></g>')


def water(s, lines):
    s.rect(0, 0, s.w, s.h, '#9dcbd8')
    for x, y in lines:
        s.path(f'M{x} {y} q12 -9 24 0 t24 0', stroke='#fff', width=3, opacity=0, extra='stroke-linecap="round" stroke-opacity=".8"')


def board(number, t):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dff0f4')
    s.rect(60, 0, 580, 300, WOOD)
    for x in range(118, 640, 58):
        s.line(x, 0, x, 300, DARK, 1.6)
    s.line(350, 8, 220, 60, INK, 3)
    s.line(350, 8, 480, 60, INK, 3)
    s.dot(350, 8, INK, 6)
    s.rect(170, 52, 360, 200, '#3f4a4d', DARK, 11, r=8)
    s.text(350, 172, number, '#fffdf7', size=124, bold=True)
    s.text(350, 226, t['free'], '#fffdf7', size=42, bold=True)
    s.rect(560, 262, 40, 12, '#fffdf7', '#8a8a8a', 1.5, r=5)
    return s


def person(x, y, k, number, first=0):
    """Somebody from above: two shoulders, a nose and a hat with a brim. first moves the colours, so that each ferry has other people."""
    hat, coat = COATS[(number + first) % 6], COATS[(number + first + 2 + number % 2) % 6]
    return (f'<g transform="translate({x:.1f} {y - 3 * k:.1f}) scale({k})" stroke="{INK}" stroke-width="1.5"><path d="M-22 4 Q-22 -8 -10 -8 H10 Q22 -8 22 4 Q22 13 14 13 H-14 Q-22 13 -22 4 Z" fill="{coat}"/>'
            f'<path d="M-4 11 Q0 21 4 11 Z" fill="{kit.SKIN}"/></g>' + head(x, y - 4 * k, .8 * k, colour=hat))


def boat(people, buns_on='people', first=0):
    s = Sheet(700, 360)
    water(s, [(14, 60), (20, 330), (640, 50), (646, 318), (330, 352)])
    k = 1.86

    def passenger(x, y, k, number):
        return person(x, y, k, number, first) + (bun(x + 11 * k, y + 15 * k, .62 * k) if buns_on == 'people' else '')
    ferry(s, 44, 22, k, taken=range(1, people + 1), passenger=passenger)
    if buns_on == 'seats':
        empty = range(people + 1, SEATS + 1)
        assert len(empty) == SEATS - people
        for n in empty:
            x, y = seat(44, 22, n, k)
            s.add(bun(x, y, 1.25))
    return s


def hands(s):
    """Ten paper fingers from left to right. Returns the tip of each one."""
    left = [((132, 225), (90, 122)), ((160, 212), (143, 84)), ((192, 206), (196, 68)), ((224, 212), (249, 88)), ((226, 268), (316, 186))]   # the small finger first, the thumb last
    right = [((700 - a, b), (700 - c, d)) for (a, b), (c, d) in reversed(left)]
    for colour, width, grow in ((INK, 45, 2.5), ('#f7e3cd', 40, 0)):
        for (a, b), (c, d) in left + right:
            s.line(a, b, c, d, colour, width)
        for x in (182, 518):
            s.add(f'<ellipse cx="{x}" cy="244" rx="{70 + grow}" ry="{52 + grow}" fill="{colour}"/>')
    return [tip for _, tip in left + right]


def fists(s):
    """Oliver's own two hands. The last two fingers of the hand on the right are folded down. Returns the tips of those that stand."""
    left = [((118, 212), (78, 112)), ((148, 198), (132, 66)), ((182, 194), (188, 50)), ((214, 202), (243, 72)), ((222, 262), (316, 186))]
    right = [((700 - a, b), (700 - c, d)) for (a, b), (c, d) in reversed(left)]
    up, skin = left + right[:FINGERS // 2 - FOLDED], '#f0cba8'
    for x, turn in ((168, 4), (532, -4)):
        s.add(f'<path d="M{x - 48} 272 H{x + 48} L{x + 54 + turn} 372 H{x - 54 + turn} Z" fill="#3f78b5" stroke="{INK}" stroke-width="2.5"/>')
    for colour, width, grow in ((INK, 45, 2.5), (skin, 40, 0)):
        for (a, b), (c, d) in up:
            s.line(a, b, c, d, colour, width)
        for x in (168, 532):
            s.add(f'<ellipse cx="{x}" cy="238" rx="{72 + grow}" ry="{56 + grow}" fill="{colour}"/>')
    for x, y in ((553, 212), (586, 226)):
        s.add(f'<rect x="{x - 17}" y="{y - 16}" width="34" height="54" rx="16" fill="{skin}" stroke="{INK}" stroke-width="2.5"/>')
    return [tip for _, tip in up]


def draw(lang, t, num):
    for name, free in BOARDS.items():
        board(free, t).save(name, lang, t['t' + name])
    for name, people in FERRIES.items():
        boat(people, 'seats' if name == '02' else 'people', NEW[name]).save(name, lang, t['t' + name])

    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#dff0f4')
    assert len(fists(s)) == FINGERS - FOLDED
    s.save('04', lang, t['t04'])

    s = Sheet(700, 560)
    water(s, [(334, 90), (334, 276), (334, 462)])
    for i, (sit, free) in enumerate(PAIRS):
        x, y = 24 + 352 * (i % 2), 14 + 184 * (i // 2)
        ferry(s, x + 20, y, .78, taken=range(1, sit + 1), passenger=person)
        s.rect(x + 54, y + 136, 82, 38, '#fffdf7', INK, 1.5, r=7)
        s.rect(x + 168, y + 136, 82, 38, '#3f4a4d', INK, 1.5, r=7)
        s.text(x + 95, y + 166, sit, size=32, bold=True)
        s.text(x + 209, y + 166, free, '#fffdf7', size=32, bold=True)
    s.save('08', lang, t['t08'])

    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#dcbb8c')
    s.rect(20, 16, 660, 288, '#fffdf7', '#8a8a8a', 1.5)
    tips = hands(s)
    assert len(tips) == FINGERS
    covered = tips[-UNDER:]
    x0, x1 = covered[0][0] - 24, covered[-1][0] + 26
    assert sum(x0 < x < x1 for x, _ in tips) == UNDER
    s.path(f'M{x0} 40 H{x1} V190 Q{x1} 226 {x1 - 30} 244 L{x0 + 24} 286 Q{x0 - 24} 300 {x0 - 32} 262 Q{x0 - 30} 242 {x0} 226 Z', fill='#3f78b5', stroke=INK, width=2.5)
    for y in (70, 102, 134, 166):
        s.rect(x0 + 2, y, x1 - x0 - 4, 11, '#fffaf0')
    s.rect(x0, 38, x1 - x0, 16, RUST, INK, 2)
    s.save('09', lang, t['t09'])


both(draw, TEXT)
