"""The eight pictures of A1 9.4, drawn from the vessels, the saucers and the lamp in sums.py."""
from math import atan2, cos, degrees, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import CENTRE, NODE, SADDLE, SPIRAL, VESSELS, cold, dot, flow, lamp, tea

COPPER, FELT = '#c98a5a', '#ddd6c6'
TEXT = {
    'en': dict(
        first='first vessel', second='second vessel', rod='copper rod', felt='felt', minute=['at the start', 'after 5 minutes'],
        temp='degrees', time='minutes', guess='Oliver’s guess', mid='middle', gap='gap', start='start (80, 20)', at5='after 5 minutes', rest='rest (50, 50)',
        t1='first vessel, degrees', t2='second vessel, degrees', equal='equal temperatures',
        kinds=['Saddle', 'Node', 'Spiral', 'Centre'], place='place, cm', secs='seconds', speed='speed, cm per second', room='the room, 10 degrees',
        road=[('Speed', 'x′ = Ax at each moment'), ('Eigenvectors', 'parts that keep their line'), ('Divide the start', 'middle and gap'),
              ('Let each part run', 'times e to the λt'), ('Add', 'the state at each moment'), ('Phase portrait', 'all starts at once')],
        titles=['Two vessels with a rod between them. At the start 80 and 20 degrees and a thick arrow, after five minutes 56.7 and 43.3 and a thin arrow',
                'Two curves come together at 50 degrees. Two straight dashed lines cross after three minutes and twenty seconds, when the true values are 61 and 39',
                'The point (80, 20) as the sum of the arrow (50, 50) and the arrow (30, −30). After five minutes the second arrow is (6.7, −6.7)',
                'A plane of two temperatures with small arrows. All paths are straight and end on the diagonal of equal temperatures',
                'Four small planes: a saddle, a node, a spiral that comes in, and closed curves round a centre',
                'A lamp at four moments, the curve of its place in time, and a closed curve in the plane of place and speed',
                'Two curves that come together and then both fall to 10 degrees',
                'Six steps: speed, eigenvectors, divide, run, add, phase portrait']),
    'vi': dict(
        first='bình thứ nhất', second='bình thứ hai', rod='thanh đồng', felt='nỉ', minute=['lúc đầu', 'sau 5 phút'],
        temp='độ', time='phút', guess='Oliver dự đoán', mid='mức giữa', gap='độ lệch', start='xuất phát (80; 20)', at5='sau 5 phút', rest='chỗ dừng (50; 50)',
        t1='bình thứ nhất, độ', t2='bình thứ hai, độ', equal='hai nhiệt độ bằng nhau',
        kinds=['Điểm yên ngựa', 'Nút', 'Tiêu điểm (xoắn ốc)', 'Tâm'], place='vị trí, cm', secs='giây', speed='vận tốc, cm mỗi giây', room='căn phòng, 10 độ',
        road=[('Tốc độ', 'x′ = Ax ở mọi lúc'), ('Vector riêng', 'không rời đường thẳng'), ('Tách điểm xuất phát', 'mức giữa và độ lệch'),
              ('Cho mỗi phần chạy', 'nhân với e mũ λt'), ('Cộng lại', 'trạng thái ở mọi lúc'), ('Chân dung pha', 'mọi điểm xuất phát')],
        titles=['Hai chiếc bình có thanh đồng ở giữa. Lúc đầu 80 và 20 độ với mũi tên to, sau năm phút 56,7 và 43,3 độ với mũi tên nhỏ',
                'Hai đường cong tiến về 50 độ. Hai đường thẳng đứt nét gặp nhau sau ba phút hai mươi giây, lúc giá trị thật là 61 và 39',
                'Điểm (80; 20) là tổng của mũi tên (50; 50) và mũi tên (30; −30). Sau năm phút mũi tên thứ hai là (6,7; −6,7)',
                'Mặt phẳng của hai nhiệt độ với những mũi tên nhỏ. Mọi đường đi đều thẳng và dừng ở đường chéo hai nhiệt độ bằng nhau',
                'Bốn mặt phẳng nhỏ: điểm yên ngựa, nút, tiêu điểm quay vào trong, và các đường khép kín quanh tâm',
                'Ngọn đèn ở bốn thời điểm, đường cong vị trí theo thời gian, và đường khép kín trong mặt phẳng vị trí và vận tốc',
                'Hai đường cong tiến lại gần nhau rồi cùng hạ xuống 10 độ',
                'Sáu bước: tốc độ, vector riêng, tách, cho chạy, cộng, chân dung pha']),
}


def heat(v):
    """A colour between blue for 20 degrees and orange for 80."""
    a, b, c = (42, 111, 187), (217, 115, 13), min(max((v - 20) / 60, 0), 1)
    return '#' + ''.join(f'{round(p + (q - p) * c):02x}' for p, q in zip(a, b, strict=True))


def vessels(t, num):
    s = Sheet(700, 270)
    for p, minute in enumerate((0, 5)):
        x0, v = 28 + p * 350, tea(minute)
        s.rect(x0 + 96, 132, 104, 18, COPPER, INK, 1.5)
        for k in (0, 1):
            x = x0 + k * 196
            s.rect(x - 7, 62, 114, 148, FELT, GREY, 1, 14)
            s.rect(x, 66, 100, 138, '#fff', INK, 2, 10)
            s.rect(x + 3, 92, 94, 109, heat(v[k]), r=7, opacity=.55)
            s.text(x + 50, 152, num(v[k]) if minute == 0 else num(v[k], 1), size=22, bold=True)
            s.text(x + 50, 232, t['first' if k == 0 else 'second'], size=14)
        s.arrow(x0 + 116, 118, x0 + 180, 118, ORANGE, 2 + (v[0] - v[1]) / 9, head=20 if minute == 0 else 12)
        s.text(x0 + 148, 172, t['rod'], size=14)
        s.text(x0 + 148, 34, t['minute'][p], size=16, bold=True)
    s.line(136, 196, 162, 206, GREY, 1.5)
    s.text(166, 213, t['felt'], at='start', size=16, bold=True)
    return s


def axes(s, t, x0, base, u, high, minutes, step=5, top=80):
    for v in range(0, top + 1, 10 if top < 60 else 20):
        s.line(x0, base - v * high, x0 + minutes * u, base - v * high, PALE if v else GREY, 1.5)
        s.text(x0 - 10, base - v * high + 5, v, at='end', size=14)
    for m in range(0, minutes + 1, step):
        s.text(x0 + m * u, base + 22, m, size=14)
    s.text(x0 + minutes * u / 2, base + 46, t['time'], size=15)
    s.text(x0 - 34, base - top * high - 18, t['temp'], at='start', size=15)


def curves(t, num):
    s, x0, base, u, high = Sheet(700, 350), 60, 290, 38, 3
    axes(s, t, x0, base, u, high, 15)
    s.line(x0, base - 50 * high, x0 + 15 * u, base - 50 * high, GREY, 1.5, '3 5')
    for k, c in ((0, ORANGE), (1, BLUE)):
        s.curve([(x0 + m * u / 10, base - tea(m / 10)[k] * high) for m in range(151)], c, 3)
        s.text(x0 + 6.1 * u, base - tea(6)[k] * high + (-14 if k == 0 else 26), t['first' if k == 0 else 'second'], at='start', size=15, bold=True)
        s.line(x0, base - (80 - 60 * k) * high, x0 + 10 / 3 * u, base - 50 * high, INK, 2, '7 5')
        s.dot(x0 + 10 / 3 * u, base - tea(10 / 3)[k] * high, c, 5)
        s.text(x0 + 10 / 3 * u + 10, base - tea(10 / 3)[k] * high + (-8 if k == 0 else 20), num(tea(10 / 3)[k], 0), at='start', size=15, bold=True)
    s.dot(x0 + 10 / 3 * u, base - 50 * high, INK, 5)
    s.text(x0 + 8 * u, 46, t['guess'], at='start', size=15)
    s.line(x0 + 8 * u - 44, 41, x0 + 8 * u - 8, 41, INK, 2, '7 5')
    return s


def parts(t, num):
    s = Sheet(700, 380)
    p = s.plane(170, 330, 3.6, (0, 90), (0, 70), step=10, names=(t['t1'], t['t2']), num=lambda v: v if v % 20 == 0 else '')
    a, b = p(50, 50), p(80, 20)
    v = tea(5)
    c = p(*v)
    s.arrow(*p(0, 0), *a, BLUE, 4, head=16)
    s.arrow(*a, *b, ORANGE, 4, head=16)
    s.dot(*c, INK, 5)
    s.dot(*b, INK, 5)
    s.text(a[0], a[1] - 14, t['rest'], size=15)
    s.text(b[0] + 12, b[1] + 20, t['start'], at='start', size=15)
    s.text(c[0] + 14, c[1] - 2, f"{t['at5']}: {num(v[0], 1)}; {num(v[1], 1)}", at='start', size=15)
    s.text(p(20, 20)[0] + 14, p(20, 20)[1] + 14, t['mid'], at='start', size=16, bold=True)
    s.text(p(68, 32)[0] + 12, p(68, 32)[1], t['gap'], at='start', size=16, bold=True)
    return s


def portrait(t, num):
    s = Sheet(700, 420)
    p = s.plane(150, 372, 4, (0, 90), (0, 80), step=20, names=(t['t1'], t['t2']), num=lambda v: v)
    for x in range(10, 91, 10):
        for y in range(5, 76, 10):
            vx, vy = dot(VESSELS, (x, y))
            if vx and not (x >= 70 and y >= 70):
                q, w = p(x, y), (3 + 8 * abs(vx) / 12) * vx / abs(vx)
                s.arrow(q[0] - w, q[1] - w, q[0] + w, q[1] + w, GREY, 1.5, head=8)
    s.line(*p(0, 0), *p(80, 80), INK, 2.5, '7 5')
    for start in ((80, 20), (90, 50), (45, 5), (10, 70), (5, 35), (40, 80)):
        m = sum(start) / 2
        q, e = p(*start), p(m, m)
        s.line(*q, *e, ORANGE, 3)
        z = p(*flow(VESSELS, start, 3))
        d = 1 if start[0] < m else -1
        s.arrow(z[0] + 8 * d, z[1] + 8 * d, *z, ORANGE, 3, head=18)
        s.dot(*q, ORANGE, 5)
        s.dot(*e, INK, 4.5)
    s.text(p(80, 80)[0] + 12, p(80, 80)[1] + 6, t['equal'], at='start', size=15, bold=True)
    return s


def gallery(t, num):
    s, r = Sheet(700, 716), 150
    jobs = [(SADDLE, ((1, 2), (1, -2))), (NODE, ((1, 1), (1, -1))), (SPIRAL, ()), (CENTRE, ())]
    for k, (m, lines) in enumerate(jobs):
        cx, cy = 175 + (k % 2) * 350, 188 + (k // 2) * 354
        u = r / 2.5
        s.text(cx, cy - r - 12, t['kinds'][k], size=17, bold=True)
        s.rect(cx - r, cy - r, 2 * r, 2 * r, '#fff', GREY, 1.5)
        s.line(cx - r, cy, cx + r, cy, PALE, 1.5)
        s.line(cx, cy - r, cx, cy + r, PALE, 1.5)
        for a, b in lines:
            w = 2.5 / max(abs(a), abs(b))
            s.line(cx - a * w * u, cy + b * w * u, cx + a * w * u, cy - b * w * u, INK, 1.5, '6 5')
            # the eigenvalue, close to the end of its line
            value = dot(m, (a, b))[0] / a
            z = (1.4 if k == 0 else 2.15) / max(abs(a), abs(b))
            s.add(f'<circle cx="{cx + a * z * u:.1f}" cy="{cy - b * z * u:.1f}" r="14" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
            s.text(cx + a * z * u, cy - b * z * u + 5, num(value), size=15, bold=True)
        if k == 0:
            starts = [(d * a, d * 2.5) for d in (1, -1) for a in (-1.6, -1.35, -1.15, -.9)]
        elif k == 1:
            starts = [(2.5, 0), (0, 2.5), (-2.5, 0), (0, -2.5), (2.5, -1.4), (-1.4, 2.5), (-2.5, 1.4), (1.4, -2.5), (2.5, 1.4), (-2.5, -1.4)]
        elif k == 2:
            starts = [(2.5, 0), (-2.5, 0)]
        else:
            starts = [(.45, 0), (.85, 0), (1.22, 0)]
        for z in starts:
            pts, x = [z], z
            limit = 105 if k == 3 else 420
            for _ in range(limit):
                x = flow(m, x, .03, 1)
                if max(abs(x[0]), abs(x[1])) > 2.5 or hypot(*x) < .03:
                    break
                pts.append(x)
            q = [(cx + a * u, cy - b * u) for a, b in pts]
            s.curve(q, BLUE, 2.2)
            for part in ((.3, .72) if k == 0 else (.12,) if k in (1, 3) else (.06, .2)):
                i = min(max(int(part * len(q)), 1), len(q) - 1)
                (a, b), (c, d) = q[i - 1], q[i]
                w = hypot(c - a, d - b) or 1
                s.arrow(c - (c - a) / w * 9, d - (d - b) / w * 9, c + (c - a) / w * 3, d + (d - b) / w * 3, BLUE, 2.2, head=18)
        s.dot(cx, cy, INK, 4.5)
    return s


def swing(t, num):
    s, ts = Sheet(700, 600), (0, pi / 4, pi / 2, 3 * pi / 4)
    # the lamp, seen from the side
    px, py, length = 350, 30, 150
    s.line(px - 60, py, px + 60, py, INK, 4)
    for k, m in enumerate(ts):
        a = lamp(m)[0] / 10 * .55
        x, y = px + length * sin(a), py + length * cos(a)
        if k == 3:
            continue
        o = 1 if k == 0 else .35
        s.add(f'<g opacity="{o}">')
        s.line(px, py, x, y, INK, 2)
        s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({-degrees(a):.1f})">')
        s.poly([(-9, 0), (9, 0), (24, 26), (-24, 26)], ORANGE, INK, 1.5)
        s.add(f'<circle cx="0" cy="31" r="7" fill="#f7d774" stroke="{INK}" stroke-width="1.5"/></g></g>')
        s.text(x + (44 if k == 0 else -44 if k == 2 else 0), y + (30 if k != 1 else 62), ('1', '2, 4', '3')[k], size=16, bold=True)
    # place in time
    x0, y0, u, v = 60, 400, 62, 10
    s.line(x0, y0, x0 + 4 * u, y0, GREY, 1.5)
    s.line(x0, y0 - 110, x0, y0 + 110, GREY, 1.5)
    for w in (-10, 10):
        s.line(x0, y0 - w * v, x0 + 4 * u, y0 - w * v, PALE, 1)
        s.text(x0 - 15, y0 - w * v + 5, num(w), at='end', size=14)
    s.text(x0 - 15, y0 + 5, 0, at='end', size=14)
    for m in range(1, 5):
        s.text(x0 + m * u, y0 + 134, m, size=14)
        s.line(x0 + m * u, y0 - 4, x0 + m * u, y0 + 4, GREY, 1.5)
    s.text(x0 - 40, y0 - 128, t['place'], at='start', size=15)
    s.text(x0 + 2 * u, y0 + 160, t['secs'], size=15)
    s.curve([(x0 + m / 25 * u, y0 - lamp(m / 25)[0] * v) for m in range(101)], BLUE, 3)
    # place and speed
    cx, cy, h = 530, 400, 5
    s.line(cx - 130, cy, cx + 130, cy, GREY, 1.5)
    s.line(cx, cy - 120, cx, cy + 120, GREY, 1.5)
    s.curve([(cx + lamp(m / 50 * pi)[0] * v, cy - lamp(m / 50 * pi)[1] * h) for m in range(51)], BLUE, 3)
    for m in (pi / 8, 5 * pi / 8):
        (a, b), (c, d) = lamp(m), lamp(m + .03)
        z, w = atan2(-(d - b) * h, (c - a) * v), (cx + a * v, cy - b * h)
        s.arrow(w[0] - 8 * cos(z), w[1] - 8 * sin(z), w[0] + 4 * cos(z), w[1] + 4 * sin(z), BLUE, 3, head=14)
    for w in (-10, 10):
        s.text(cx + w * v + (18 if w > 0 else -18), cy + 20, num(w), size=14)
    for w in (-20, 20):
        s.text(cx + 16, cy - w * h + (20 if w < 0 else -8), num(w), at='start', size=14)
    s.text(cx - 130, cy - 128, t['speed'], at='start', size=15)
    s.text(cx + 130, cy + 134, t['place'], at='end', size=15)
    for k, m in enumerate(ts):
        a, b = lamp(m)
        s.dot(x0 + m * u, y0 - a * v, ORANGE, 11, k + 1)
        s.dot(cx + a * v, cy - b * h, ORANGE, 11, k + 1)
    return s


def felt(t, num):
    s, x0, base, u, high = Sheet(700, 340), 60, 280, 9.5, 2.9
    axes(s, t, x0, base, u, high, 60, 10)
    s.line(x0, base - 10 * high, x0 + 60 * u, base - 10 * high, INK, 1.5, '6 5')
    s.text(x0 + 60 * u, base - 10 * high + 18, t['room'], at='end', size=15)
    for k, c in ((0, ORANGE), (1, BLUE)):
        s.curve([(x0 + m * u / 4, base - cold(m / 4)[k] * high) for m in range(241)], c, 3)
    s.text(x0 + 5 * u, base - 62 * high, t['first'], at='start', size=15, bold=True)
    s.text(x0 + 3.5 * u, base - 20 * high, t['second'], at='start', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((vessels, curves, parts, portrait, gallery, swing, felt, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
