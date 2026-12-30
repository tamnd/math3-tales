"""The six pictures of the workshop of A1 12: two keys, their swings, an egg by post, an egg box, a bowl with a marble and the machine at the door."""
from math import cos, pi, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOWLS, DOOR, EGGS, FAST, SLOW, keys, kind, times, value

BROWN, SHELL, CLAY = '#8f5a35', '#efe3c8', '#d9a27c'
TEXT = {
    'en': dict(
        c=',', front='from the front', above='from above', string='string', thread='thread', ways=['both forwards', 'one each way', 'only the first'], first='first key', second='second key', time='time', aside='how far it is from its place of rest', still='it hangs still',
        less='below 8: inside', rim='exactly 8: on the rim', more='above 8: outside', guess='your guess', post='answers from the museum',
        cup='cup: a bowl', cone='cone: a hilltop', between='between two cups: a saddle', ways2=['up towards the cones,', 'down towards the cups'], back='comes back', stays='stays there', away='runs away', twelve='twelve lines to test',
        before='before', after='after', long='longest', short='shortest',
        titles=['Two chairs with a string between them and two keys on threads. Beside it three small plans: both arrows to the front, one to the front and one to the back, and only the first one',
                'Two waves. The swing of the first key becomes smaller and stops in the middle, while the swing of the second becomes larger, and then the other way round',
                'A sheet with 49 points. Three of them have their values: 5 at (1, 0), 5 at (0, 1) and 16 at (1, 1). A dashed line shows the first guess',
                'An egg box from above: six cups, two cones between them, and a saddle between each two neighbouring cups',
                'A round bowl from above with a dashed line, a marble on it, and arrows on the lines that have been tested',
                'A circle with two perpendicular arrows goes through the machine and becomes a long thin ellipse. The two arrows become its half axes']),
    'vi': dict(
        c=';', front='nhìn từ phía trước', above='nhìn từ trên xuống', string='sợi dây', thread='đoạn chỉ', ways=['cả hai ra trước', 'một trước, một sau', 'chỉ chiếc đầu'], first='chiếc thứ nhất', second='chiếc thứ hai', time='thời gian', aside='lệch khỏi chỗ treo im bao nhiêu', still='treo im',
        less='nhỏ hơn 8: bên trong', rim='đúng 8: trên vành', more='lớn hơn 8: bên ngoài', guess='hướng đang đoán', post='giá trị bảo tàng gửi',
        cup='hốc: hình bát', cone='chóp: đỉnh đồi', between='giữa hai hốc: yên ngựa', ways2=['về phía chóp thì lên,', 'về phía hốc thì xuống'], back='lăn về giữa', stays='nằm yên', away='lăn đi mất', twelve='có mười hai đường để thử',
        before='trước', after='sau', long='dài nhất', short='ngắn nhất',
        titles=['Hai chiếc ghế, sợi dây ở giữa và hai chìa khóa treo bằng chỉ. Bên cạnh là ba hình nhỏ: cả hai mũi tên ra trước, một ra trước một ra sau, và chỉ có mũi tên thứ nhất',
                'Hai đường sóng. Độ đung đưa của chiếc thứ nhất nhỏ dần rồi tắt ở giữa, trong khi của chiếc thứ hai lớn dần, sau đó thì ngược lại',
                'Tờ giấy có 49 điểm. Ba điểm đã có giá trị: 5 tại (1; 0), 5 tại (0; 1) và 16 tại (1; 1). Đường nét đứt là hướng đoán đầu tiên',
                'Hộp trứng nhìn từ trên xuống: sáu hốc, hai chóp ở giữa, và một chỗ yên ngựa giữa mỗi cặp hốc cạnh nhau',
                'Chiếc bát tròn nhìn từ trên xuống, có đường nét đứt, viên bi nằm trên đó, và mũi tên trên những đường đã thử',
                'Hình tròn có hai mũi tên vuông góc đi qua cỗ máy và thành đường elip dài và mảnh. Hai mũi tên thành hai bán trục']),
}


def key(s, x, y, colour):
    """A key that hangs from the point (x, y)."""
    s.ring(x, y + 11, 10, 10, colour, 5, '')
    s.line(x, y + 22, x, y + 58, colour, 5)
    for d in (44, 54):
        s.line(x, y + d, x + 11, y + d, colour, 5)


def string(t, num):
    s = Sheet(700, 300)
    s.text(150, 26, t['front'], bold=True)
    for x, way in ((36, -1), (264, 1)):  # two chairs, each with its back to the string
        s.line(x, 74, x, 270, BROWN, 7)
        s.line(x, 190, x + 30 * way, 190, BROWN, 7)
        s.line(x + 26 * way, 190, x + 26 * way, 270, BROWN, 7)
    s.path('M36 82Q150 112 264 82', stroke=INK, width=2.5)
    s.text(150, 82, t['string'], '#555', size=15)
    for x, colour in ((112, ORANGE), (188, BLUE)):
        s.line(x, 95, x, 158, GREY, 1.8)
        key(s, x, 158, colour)
    s.text(150, 134, t['thread'], '#555', size=14)
    s.line(320, 40, 320, 280, PALE, 2)
    s.text(510, 26, t['above'], bold=True)
    names = [f"(1{t['c']} 1)", f"(1{t['c']} −1)", f"(1{t['c']} 0)"]
    for i, (a, b) in enumerate(((1, 1), (1, -1), (1, 0))):
        x, y = 396 + 118 * i, 142
        s.line(x - 46, y, x + 46, y, INK, 2)
        for dx, v, colour in ((-22, a, ORANGE), (22, b, BLUE)):
            if v:
                s.arrow(x + dx, y, x + dx, y + 52 * v, colour, 4)
            else:
                s.dot(x + dx, y, colour, 6)
        s.text(x, 232, names[i], bold=True)
        s.text(x, 256, t['ways'][i], size=14)
    return s


def swings(t, num):
    s = Sheet(700, 300)
    x0, k, up = 60, 600, 46
    for row, (name, colour) in enumerate(((t['first'], ORANGE), (t['second'], BLUE))):
        y = 92 + 128 * row
        s.arrow(x0, y, x0 + k + 22, y, GREY, 1.4, head=8)
        s.arrow(x0, y + up + 4, x0, y - up - 12, GREY, 1.4, head=8)
        s.curve([(x0 + k * i / 900, y - up * keys(i / 900)[row]) for i in range(901)], colour, 2.4)
        s.text(x0, y - up - 18, name, at='start', bold=True, size=15)
        s.text(x0 + (k / 2 if row == 0 else 4), y - 24, t['still'], '#555', at='middle' if row == 0 else 'start', size=14)
    s.text(x0 + k + 22, 290, t['time'], '#555', 'end', size=14)
    s.text(x0 + k + 22, 28, t['aside'], '#555', 'end', size=14)
    assert (SLOW, FAST) == (10, 11)
    return s


def post(t, num):
    s = Sheet(700, 380)
    cx, cy, u = 196, 190, 52
    s.rect(cx - 182, cy - 182, 364, 364, SHELL, '#cbbf9f', 2, r=6)
    s.line(cx - 3.3 * u, cy, cx + 3.3 * u, cy, INK, 2.5, '9 8')
    s.text(cx + 3.35 * u, cy - 12, 'x', '#555', 'end', italic=True, size=17)
    s.text(cx + 14, cy - 3.2 * u, 'y', '#555', 'start', italic=True, size=17)
    known = {(0, 0), (1, 0), (0, 1), (1, 1)}
    for x in range(-3, 4):
        for y in range(-3, 4):
            px, py = cx + u * x, cy - u * y
            if (x, y) not in known:
                s.dot(px, py, GREY, 3.5)
                continue
            v = value(EGGS[0], x, y)
            colour = BLUE if v < 8 else ORANGE
            s.add(f'<circle cx="{px}" cy="{py}" r="16" fill="#fff" stroke="{colour}" stroke-width="3"/>')
            s.text(px, py + 6, num(v), bold=True)
    for i, (words, colour) in enumerate(((t['less'], BLUE), (t['rim'], INK), (t['more'], ORANGE))):
        s.add(f'<circle cx="424" cy="{112 + 38 * i}" r="10" fill="#fff" stroke="{colour}" stroke-width="3"/>')
        s.text(446, 118 + 38 * i, words, at='start')
    s.text(412, 78, t['post'], at='start', bold=True)
    s.line(410, 246, 440, 246, INK, 2.5, '9 8')
    s.text(452, 252, t['guess'], at='start')
    return s


def box(t, num):
    s = Sheet(700, 330)
    x0, y0, u = 82, 92, 132
    s.rect(18, 28, 392, 262, SAND, '#cbbf9f', 2, r=16)
    for i in range(3):
        for j in range(2):
            x, y = x0 + u * i, y0 + u * j
            for r, shade in ((44, .22), (30, .32), (15, .6)):
                s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BLUE}" fill-opacity="{shade}"/>')
    for i in range(2):
        x, y = x0 + u * (i + .5), y0 + u * .5
        for r, shade in ((25, .3), (15, .45), (6, 1)):
            s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ORANGE}" fill-opacity="{shade}"/>')
    places = [(x0 + u * (i + .5), y0 + u * j) for i in range(2) for j in range(2)] + [(x0 + u * i, y0 + u * .5) for i in range(3)]
    for x, y in places:
        s.poly([(x, y - 8), (x + 8, y), (x, y + 8), (x - 8, y)], fill=INK)
    for i, words in enumerate((t['cup'], t['cone'], t['between'])):
        y = 96 + 58 * i
        if i < 2:
            colour = (BLUE, ORANGE)[i]
            s.add(f'<circle cx="452" cy="{y}" r="18" fill="{colour}" fill-opacity=".3"/><circle cx="452" cy="{y}" r="8" fill="{colour}"/>')
        else:
            s.poly([(452, y - 9), (461, y), (452, y + 9), (443, y)], fill=INK)
        s.text(482, y + 6, words, at='start')
    for i, words in enumerate(t['ways2']):
        s.text(482, 240 + 20 * i, words, '#555', at='start', size=14)
    return s


def bowl(t, num):
    s = Sheet(700, 380)
    cx, cy, r = 196, 190, 150
    s.add(f'<circle cx="{cx}" cy="{cy}" r="178" fill="{CLAY}" stroke="{BROWN}" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="160" fill="{SHELL}"/>')

    def p(part, angle):
        return cx + r * part * cos(radians(angle)), cy - r * part * sin(radians(angle))
    signs = kind(BOWLS[1])
    for i in range(12):
        s.line(*p(1, 15 * i), *p(-1, 15 * i), '#d8cba9', 1.4)
    for i in (0, 3, 6):
        for side in (1, -1):
            assert signs[i] == 1
            s.arrow(*p(.96 * side, 15 * i), *p(.6 * side, 15 * i), BLUE, 4)
    s.line(*p(1.02, 135), *p(-1.02, 135), INK, 2.5, '9 8')
    x, y = p(.56, 135)
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="#3f8285" stroke="{INK}" stroke-width="1.8"/><circle cx="{x - 4:.1f}" cy="{y - 4:.1f}" r="3" fill="#fff"/>')
    s.text(412, 78, t['twelve'], at='start', bold=True)
    for i, (words, colour) in enumerate(((t['back'], BLUE), (t['stays'], GREY), (t['away'], ORANGE))):
        yy = 112 + 38 * i
        if colour == GREY:
            s.line(412, yy, 442, yy, colour, 4, '2 8')
        else:
            s.arrow(412, yy, 442, yy, colour, 4)
        s.text(456, yy + 6, words, at='start')
    return s


def door(t, num):
    s = Sheet(700, 224)
    k, cy = 48, 126
    lam = 9 + sqrt(80)  # the larger eigenvalue of the turned machine times the machine
    first = (4 / sqrt(16 + (lam - 1) ** 2), (lam - 1) / sqrt(16 + (lam - 1) ** 2))
    second = (first[1], -first[0])
    for cx, change, word in ((100, False, t['before']), (478, True, t['after'])):
        s.text(cx, 26, word, bold=True)
        rim = [(cos(pi * i / 90), sin(pi * i / 90)) for i in range(180)]
        s.poly([(cx + k * x, cy - k * y) for x, y in (times(DOOR, q) if change else q for q in rim)], SHELL, '#a5744f', 2)
        for arrow, colour in ((first, ORANGE), (second, BLUE)):
            x, y = times(DOOR, arrow) if change else arrow
            s.arrow(cx, cy, cx + k * x, cy - k * y, colour, 4 if not change or colour == ORANGE else 3, head=10 if colour == ORANGE or not change else 6)
    s.matrix(186, 96, [[num(v) for v in row] for row in DOOR], 32, 30)
    s.arrow(268, cy, 294, cy, INK, 3)
    s.text(560, 70, t['long'], at='middle')
    s.text(490, 160, t['short'], at='start')
    return s


def draw(lang, t, num):
    pictures = (string, swings, post, box, bowl, door)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
