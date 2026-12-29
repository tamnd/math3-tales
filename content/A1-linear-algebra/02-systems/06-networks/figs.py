"""The eight pictures of A1 2.6, drawn from the flows in the city."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GATES, RING, flow

GREEN = '#4c8a5a'
TEXT = {
    'en': dict(
        bed="the mayor's bed", unknown='?', houses='houses', on='on to C', come='from A', square='square B', meter='meter', new='tells us t', old='repeats 60',
        minus='minus', night='15 pails go round', battery='10 volts', lamp=['2 ohms', '2 ohms', '4 ohms'], amp='ampere', node='node',
        road=[('A map', 'nodes and pipes'), ('In = out', 'one equation per node'), ('0 = 0', 'one is a repetition'),
              ('A ring', 'one free flow'), ('A minus sign', 'against the arrow'), ('One meter', 'on the ring')],
        titles=['Three squares A, B, C joined by three pipes; 100 pails come in at A, 40 leave at B and 60 at C; a bed stands above the pipe z',
                'The square B: x comes in from A, 40 go to the houses, z goes on to C',
                'Three maps with t = 0, 25 and 60 and the same numbers at the gates',
                'The second map minus the first map leaves a ring of 25 pails from A to B to C and back to A',
                'A meter at the gate of C and a meter on the pipe x',
                'The night map: 115 in x, 75 in z, and 15 in y against its arrow',
                'A battery and three lamps: 3 amperes divide into 2 and 1',
                'Six boxes from a map to one meter on the ring']),
    'vi': dict(
        bed='giường thị trưởng', unknown='?', houses='các nhà', on='sang C', come='từ A', square='quảng trường B', meter='đồng hồ', new='cho biết t', old='nhắc lại 60',
        minus='trừ', night='15 thùng chạy vòng quanh', battery='10 vôn', lamp=['2 ôm', '2 ôm', '4 ôm'], amp='ampe', node='nút',
        road=[('Bản đồ', 'gồm nút và ống'), ('Vào = ra', 'mỗi nút một phương trình'), ('0 = 0', 'một điều nhắc lại'),
              ('Vòng kín', 'một lưu lượng tự do'), ('Dấu trừ', 'chảy ngược mũi tên'), ('Một đồng hồ', 'trên vòng kín')],
        titles=['Ba quảng trường A, B, C nối nhau bằng ba ống; 100 thùng vào ở A, 40 thùng ra ở B, 60 thùng ra ở C; chiếc giường nằm trên ống z',
                'Quảng trường B: x thùng từ A đến, 40 thùng cho các nhà, z thùng chảy tiếp sang C',
                'Ba bản đồ với t = 0, 25 và 60, số đo ở các cổng như nhau',
                'Bản đồ thứ hai trừ bản đồ thứ nhất còn lại một vòng 25 thùng từ A đến B, đến C rồi về A',
                'Một đồng hồ ở cổng C và một đồng hồ trên ống x',
                'Bản đồ ban đêm: ống x 115, ống z 75, ống y 15 thùng chảy ngược mũi tên',
                'Một bộ pin và ba bóng đèn: 3 ampe chia thành 2 và 1',
                'Sáu ô từ tấm bản đồ đến một đồng hồ trên vòng kín']),
}


def pipe(s, a, b, colour=BLUE, width=4, dash='', back=False, room=24):
    """An arrow from node a to node b that keeps away from both of them."""
    if back:
        a, b = b, a
    d = ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5
    u, v = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    s.arrow(a[0] + room * u, a[1] + room * v, b[0] - room * u, b[1] - room * v, colour, width, dash, head=5 + 2 * width)


def city(s, cx, cy, k=1., words=('x', 'y', 'z'), gates=True, back=(), dry=(), colour=BLUE, size=17):
    """The map: A on the left, B at the top right, C at the bottom right. It returns the places of the nodes."""
    a, b, c = (cx - 130 * k, cy), (cx + 70 * k, cy - 95 * k), (cx + 70 * k, cy + 95 * k)
    r = 13 + 5 * k
    for name, (p, q) in {'x': (a, b), 'y': (a, c), 'z': (b, c)}.items():
        if name in dry:
            pipe(s, p, q, GREY, 1.5, '4 5', room=r + 4)
        else:
            pipe(s, p, q, ORANGE if name in back else colour, 4, back=name in back, room=r + 4)
    s.text(cx - 38 * k, cy - 55 * k - 8, words[0], size=size, bold=True)
    s.text(cx - 38 * k, cy + 55 * k + 20, words[1], size=size, bold=True, colour='#a35408' if 'y' in back else INK)
    s.text(b[0] + 12, cy + 6, words[2], at='start', size=size, bold=True)
    if gates:
        s.arrow(a[0] - r - 48 * k, a[1], a[0] - r - 4, a[1], GREEN, 3)
        s.arrow(b[0] + r + 4, b[1], b[0] + r + 48 * k, b[1], GREEN, 3)
        s.arrow(c[0] + r + 4, c[1], c[0] + r + 48 * k, c[1], GREEN, 3)
        s.text(a[0] - r - 26 * k, a[1] - 12, GATES[0], colour=GREEN, bold=True, size=size - 1)
        s.text(b[0] + r + 24 * k, b[1] - 12, GATES[1], colour=GREEN, bold=True, size=size - 1)
        s.text(c[0] + r + 24 * k, c[1] + 26, GATES[2], colour=GREEN, bold=True, size=size - 1)
    for name, (x, y) in zip('ABC', (a, b, c), strict=True):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 6, name, bold=True)
    return a, b, c


def meter(s, x, y, colour):
    s.add(f'<circle cx="{x}" cy="{y}" r="17" fill="#fff" stroke="{colour}" stroke-width="3.5"/>')
    s.line(x, y, x + 8, y - 8, INK, 2.5)
    s.dot(x, y, INK, 2.5)


def plan(t, num):
    s = Sheet(700, 310)
    city(s, 340, 155, 1.2, ('x = ?', 'y = ?', ''))
    s.text(500, 150, 'z = ?', at='start', size=17, bold=True)
    x, y = 365, 128
    s.rect(x - 4, y - 2, 126, 50, '#fff')
    s.path(f'M{x} {y + 44}v-44M{x} {y + 34}h118M{x + 118} {y + 44}v-26', stroke='#7a5230', width=5)
    s.rect(x + 4, y + 15, 112, 18, '#9ec1e6', INK, 1.2, r=5)
    s.rect(x + 6, y + 6, 30, 12, '#fff', INK, 1.2, r=4)
    s.text(500, 174, t['bed'], at='start', size=15)
    return s


def one_node(t, num):
    s = Sheet(700, 240)
    b = (350, 85)
    s.arrow(120, 85, 308, 85, BLUE, 5, head=15)
    s.arrow(392, 85, 580, 85, GREEN, 5, head=15)
    s.arrow(350, 127, 350, 205, BLUE, 5, head=15)
    s.add(f'<circle cx="{b[0]}" cy="{b[1]}" r="34" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
    s.text(350, 92, 'B', size=20, bold=True)
    s.text(210, 68, 'x', size=20, bold=True, italic=True)
    s.text(210, 116, t['come'], size=15)
    s.text(490, 68, '40', size=20, bold=True, colour=GREEN)
    s.text(490, 116, t['houses'], size=15)
    s.text(372, 164, 'z', size=20, bold=True, italic=True, at='start')
    s.text(372, 188, t['on'], size=15, at='start')
    s.text(350, 34, t['square'], size=15)
    s.text(160, 200, 'x = 40 + z', size=19, bold=True)
    return s


def three_maps(t, num):
    s = Sheet(700, 230)
    for cx, k in ((130, 0), (362, 25), (594, 60)):
        flows = flow(k)
        city(s, cx, 110, .52, tuple(num(v) for v in flows), dry=[n for n, v in zip('xyz', flows, strict=True) if v == 0], size=15)
        s.text(cx - 10, 215, f't = {k}', bold=True)
    return s


def ring(t, num):
    s = Sheet(700, 220)
    more, less = flow(25), flow(0)
    rest = [a - b for a, b in zip(more, less, strict=True)]
    city(s, 118, 110, .52, tuple(num(v) for v in more), size=15)
    city(s, 362, 110, .52, tuple(num(v) for v in less), dry='z', size=15)
    assert rest == [25 * r for r in RING]
    city(s, 612, 110, .52, tuple(num(abs(v)) for v in rest), gates=False, back='y', colour=ORANGE, size=15)
    s.text(238, 118, '−', size=32, bold=True)
    s.text(492, 118, '=', size=32, bold=True)
    return s


def meters(t, num):
    s = Sheet(700, 310)
    a, b, c = city(s, 340, 145, 1.1)
    x, y = a[0] + .68 * (b[0] - a[0]), a[1] + .68 * (b[1] - a[1])
    meter(s, x, y, GREEN)
    s.text(x - 24, y - 24, t['new'], bold=True, at='end')
    meter(s, c[0] + 108, c[1], ORANGE)
    s.text(c[0] + 134, c[1] + 6, t['old'], bold=True, at='start')
    return s


def night(t, num):
    s = Sheet(700, 290)
    city(s, 330, 140, 1.1, tuple(num(abs(v)) for v in flow(75)), back='y')
    s.path('M318 112a34 34 0 1 1 -14 24', stroke=ORANGE, width=3)
    s.poly([(296, 140), (304, 126), (313, 139)], ORANGE)
    s.text(332, 146, '15', bold=True, colour='#a35408')
    s.text(250, 268, t['night'], bold=True, colour='#a35408')
    return s


def lamp(s, x, y, word, side):
    s.add(f'<circle cx="{x}" cy="{y}" r="17" fill="#ffe9a8" stroke="{INK}" stroke-width="2"/>')
    s.path(f'M{x - 12} {y - 12}l24 24M{x + 12} {y - 12}l-24 24', stroke=INK, width=1.5)
    s.text(x + (26 if side == 'start' else 0), y + (5 if side == 'start' else -28), word, at=side, size=15)


def circuit(t, num):
    s = Sheet(700, 310)
    s.path('M150 170V60H540V250H150V198M370 60V250', stroke=INK, width=2.5)
    s.line(126, 170, 174, 170, INK, 3)
    s.line(136, 182, 164, 182, INK, 6)
    s.line(150, 182, 150, 200, INK, 2.5)
    s.text(116, 184, t['battery'], at='end', size=15)
    lamp(s, 260, 60, t['lamp'][0], 'middle')
    lamp(s, 370, 155, t['lamp'][1], 'start')
    lamp(s, 540, 155, t['lamp'][2], 'start')
    s.dot(370, 60, INK, 6)
    s.text(370, 42, t['node'], size=15)
    for x1, y1, x2, y2, word, tx, ty in ((300, 60, 340, 60, '3', 322, 48), (370, 84, 370, 122, '2', 390, 108), (430, 60, 480, 60, '1', 455, 48)):
        s.arrow(x1, y1, x2, y2, BLUE, 5, head=13)
        s.text(tx, ty, word, colour=BLUE, bold=True, size=18)
    for cx, cy, word in ((255, 160, '2·3 + 2·2 = 10'), (455, 200, '2·2 = 4·1')):
        s.text(cx, cy + 5, word, bold=True, size=15)
    s.text(345, 290, f"1, 2, 3: {t['amp']}", colour=BLUE, size=15)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


PICTURES = [plan, one_node, three_maps, ring, meters, night, circuit, way]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
