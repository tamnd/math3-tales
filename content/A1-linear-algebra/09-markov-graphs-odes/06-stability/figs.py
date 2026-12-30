"""The seven pictures of A1 9.6, drawn from the street, the door and the two papers in sums.py."""
from math import cos, exp

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CLOSED, DAMP, RIPPLE, awning, door, euler

GREEN, WATER = '#398d76', '#bcd7ee'
TEXT = {
    'en': dict(
        fates=['rings on the water', 'flower pot', 'rumour'], units=['seconds', 'hours', 'hours'], people='people', height='height', shift='shift',
        re='real part of λ', im='part with i', dies='dies', grows='grows', lamp='lamp', pot='pot', rumour='rumour',
        oil='oil', closed='closed', place='place of the door', secs='seconds', forever='never', after='s',
        speed='rule for speeds', step='rule for steps', radius='size 1',
        life='the vessel', paper10='steps of 10 minutes', paper2='steps of 2 minutes', degrees='degrees', minutes='minutes',
        awning='awning', bell='bell', time='time',
        road=[('A state of rest', 'and a small push'), ('The matrix', 'for speeds or for steps'), ('Its eigenvalues', 'one for each part'),
              ('The right rule', 'Re λ < 0 or |λ| < 1'), ('All parts die?', 'then it is stable'), ('How long?', 'ask the slowest part')],
        titles=['Three pictures with a curve under each: rings on water with a falling curve, a moved pot with a level line, and people with a rising curve',
                'A plane with fifteen small curves. On the left they die away, in the middle they keep their size, on the right they grow',
                'Four curves of a door. With oil 0 it swings for ever, with 0.4 it swings less and less, with 2 it closes soon, with 5 it creeps',
                'Two planes. On the left everything left of the vertical axis is blue, on the right the inside of a circle. The point −2 is marked in both',
                'The true curve of a vessel goes to 50 degrees, and so do short steps. The path with steps of ten minutes jumps from 80 to −10, 170 and −190',
                'The curve of the awning goes up to 7.4 and comes down again, the curve of the bell falls from 1',
                'Six steps: rest, matrix, eigenvalues, rule, all parts die, how long']),
    'vi': dict(
        fates=['gợn sóng', 'chậu hoa', 'lời đồn'], units=['giây', 'giờ', 'giờ'], people='người', height='độ cao', shift='độ lệch',
        re='phần thực của λ', im='phần có i', dies='tắt dần', grows='lớn lên', lamp='đèn', pot='chậu hoa', rumour='lời đồn',
        oil='dầu', closed='khép', place='vị trí cánh cửa', secs='giây', forever='không bao giờ', after='giây',
        speed='quy tắc cho tốc độ', step='quy tắc cho từng bước', radius='độ lớn 1',
        life='bình trà thật', paper10='bước 10 phút', paper2='bước 2 phút', degrees='độ', minutes='phút',
        awning='mái hiên', bell='chuông', time='thời gian',
        road=[('Trạng thái nghỉ', 'và một cú đẩy nhỏ'), ('Ma trận', 'cho tốc độ hay từng bước'), ('Các trị riêng', 'mỗi phần một số'),
              ('Chọn đúng quy tắc', 'Re λ < 0 hay |λ| < 1'), ('Mọi phần đều tắt?', 'thế là ổn định'), ('Bao lâu?', 'hỏi phần chậm nhất')],
        titles=['Ba hình, dưới mỗi hình là một đường cong: gợn sóng với đường đi xuống, chậu hoa với đường nằm ngang, người kể với đường đi lên',
                'Mặt phẳng có mười lăm đường cong nhỏ. Bên trái chúng tắt dần, ở giữa giữ nguyên độ lớn, bên phải lớn lên',
                'Bốn đường cong của cánh cửa. Dầu 0 thì bật mãi, 0,4 thì lắc nhỏ dần, 2 thì khép sớm, 5 thì bò chậm',
                'Hai mặt phẳng. Bên trái là phần bên trái trục đứng tô xanh, bên phải là phần trong đường tròn. Điểm −2 được đánh dấu ở cả hai',
                'Đường thật của bình trà đi về 50 độ, bước ngắn cũng vậy. Đường với bước mười phút nhảy từ 80 xuống −10, lên 170, xuống −190',
                'Đường của mái hiên lên tới 7,4 rồi xuống, đường của chuông đi xuống từ 1',
                'Sáu bước: trạng thái nghỉ, ma trận, trị riêng, quy tắc, mọi phần tắt, bao lâu']),
}


def pot(s, x, y, ghost=False):
    s.add(f'<g opacity="{.25 if ghost else 1}">')
    s.poly([(x - 17, y - 28), (x + 17, y - 28), (x + 12, y), (x - 12, y)], '#b5653a', INK, 1.5)
    s.path(f'M{x} {y - 28}v-22', stroke=GREEN, width=3)
    for dx, dy in ((-7, -50), (7, -50), (0, -58)):
        s.dot(x + dx, y + dy, ORANGE, 6)
    s.add('</g>')


def fates(t, num):
    s = Sheet(700, 330)
    for k in range(3):
        x, y = 48 + k * 226, 280
        w, h = 160, 105
        s.text(x + w / 2, 26, t['fates'][k], size=16, bold=True)
        s.line(x, y, x + w, y, GREY, 1.5)
        s.line(x, y, x, y - h - 6, GREY, 1.5)
        span = (8, 8, 12)[k]
        for m in range(0, span + 1, span // 2):
            s.text(x + m * w / span, y + 20, m, size=14)
        s.text(x + w / 2, y + 42, t['units'][k], size=14)
        s.text(x + 6, y - h - 6, t[('height', 'shift', 'people')[k]], at='start', size=14)
        if k == 0:
            for r in (12, 28, 46):
                s.ring(x + w / 2, 92, r * 1.6, r * .62, BLUE, 3.2 - r / 20)
            s.curve([(x + m * w / 80, y - exp(RIPPLE * m / 10) * h * .85) for m in range(81)], BLUE, 3)
        elif k == 1:
            s.line(x, 126, x + w, 126, INK, 1.5)
            pot(s, x + 100, 126, True)
            pot(s, x + 52, 126)
            s.arrow(x + 100, 142, x + 56, 142, INK, 2, head=10)
            s.line(x, y - h * .5, x + w, y - h * .5, INK, 3)
        else:
            for i, r in enumerate((11, 18, 29)):
                cx = x + (18, 58, 122)[i]
                s.add(f'<ellipse cx="{cx}" cy="{96 - r * .5:.1f}" rx="{r * 1.15:.1f}" ry="{r * .9:.1f}" fill="{SAND}" stroke="{ORANGE}" stroke-width="2.5"/>')
                s.poly([(cx - r * .3, 96 + r * .3), (cx + r * .3, 96 + r * .3), (cx - r * .5, 96 + r)], SAND, ORANGE, 2)
                s.text(cx, 101 - r * .5, (10, 17, 89)[i], size=14, bold=True)
            s.curve([(x + m * w / 120, y - 10 * 1.2 ** (m / 10) * h / 95) for m in range(121)], ORANGE, 3)
            for m, v in ((0, 10), (12, 89)):
                s.text(x + m * w / 12 - 8 * (m > 0) - 8 * (m == 0), y - v * h / 95 + 5, v, at='end', size=14)
    return s


def plane(t, num):
    s = Sheet(700, 430)
    cx, cy, dx, dy = 350, 214, 122, 118
    s.rect(24, 24, cx - 24, 380, BLUE, opacity=.1)
    s.line(24, cy, 676, cy, GREY, 1.5)
    s.line(cx, 24, cx, 404, INK, 3.5)
    for i in range(-2, 3):
        for j in range(-1, 2):
            a, b = i * .16, j * 2.2
            x, y = cx + i * dx, cy - j * dy
            colour = BLUE if i < 0 else INK if i == 0 else ORANGE
            s.rect(x - 46, y - 40, 92, 80, '#fff', colour, 1.5, 6)
            s.line(x - 42, y, x + 42, y, PALE, 1.5)
            s.curve([(x - 42 + 84 * m / 120, y - exp(a * m / 10 * .52) * cos(b * m / 10 * .52) * (26 if i <= 0 else 13 if i == 1 else 5)) for m in range(121)], colour, 2.5)
    s.text(cx - 2 * dx - 46, 420, t['dies'], BLUE, 'start', 16, True)
    s.text(cx + 2 * dx + 46, 420, t['grows'], ORANGE, 'end', 16, True)
    s.text(cx + dx * 1.5, cy - 52, t['re'], size=14)
    s.arrow(660, cy, 690, cy, GREY, 1.5, head=9)
    s.text(cx + 10, 18, t['im'], at='start', size=14)
    s.text(cx - dx, cy - dy + 58, t['lamp'], size=15, bold=True)
    s.text(cx, cy + 28, t['pot'], size=15, bold=True)
    s.text(cx + 2 * dx, cy + 28, t['rumour'], size=15, bold=True)
    return s


def damper(t, num):
    s, x0, u, h = Sheet(700, 420), 60, 37, 38
    for k, c in enumerate(DAMP):
        y = 62 + k * 92
        s.line(x0, y, x0 + 15 * u, y, INK, 1.5, '6 5')
        s.line(x0, y - h, x0, y + h, GREY, 1.5)
        s.curve([(x0 + m * u / 10, y - door(c, m / 10) * h) for m in range(151)], (ORANGE, BLUE, GREEN, INK)[k], 3)
        s.text(x0 - 10, y - h + 8, 1, at='end', size=14)
        s.text(x0 - 10, y + 5, 0, at='end', size=14)
        s.text(692, y - 20, f"{t['oil']} {num(c)}", at='end', size=16, bold=True)
        if c:
            s.dot(x0 + CLOSED[c] * u, y, INK, 4.5)
            s.text(x0 + CLOSED[c] * u, y + 22, f"{CLOSED[c]} {t['after']}", size=14)
    for m in range(0, 16, 5):
        s.text(x0 + m * u, 396, m, size=14)
    s.text(x0 + 7.5 * u, 414, t['secs'], size=14)
    s.text(8, 16, t['place'], at='start', size=14)
    return s


def rules(t, num):
    s, u = Sheet(700, 330), 52
    for k in (0, 1):
        x, y = 185 + 340 * k, 180
        s.rect(x - 150, y - 125, 300, 250, '#fff', GREY, 1.5)
        if k == 0:
            s.rect(x - 150, y - 125, 150, 250, BLUE, opacity=.2)
        else:
            s.add(f'<circle cx="{x}" cy="{y}" r="{u}" fill="{BLUE}" fill-opacity=".2" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="6 5"/>')
            s.text(x + 44, y - 44, t['radius'], BLUE, 'start', 15)
        s.line(x - 150, y, x + 150, y, GREY, 1.5)
        s.line(x, y - 125, x, y + 125, BLUE if k == 0 else GREY, 2.5 if k == 0 else 1.5, '6 5' if k == 0 else None)
        for v in (-2, -1, 1, 2):
            s.line(x + v * u, y - 4, x + v * u, y + 4, GREY, 1.5)
            s.text(x + v * u + (12 * v if k and abs(v) == 1 else 0), y + 22, num(v), size=14)
        s.dot(x - 2 * u, y, GREEN if k == 0 else ORANGE, 7)
        s.text(x - 2 * u, y - 16, t['dies' if k == 0 else 'grows'], GREEN if k == 0 else ORANGE, size=15, bold=True)
        s.text(x, 36, t['speed' if k == 0 else 'step'], size=17, bold=True)
    return s


def paper(t, num):
    s, x0, y0, u, h = Sheet(700, 400), 66, 185, 13, .72
    for v in (-200, -100, 0, 100, 200):
        s.line(x0, y0 - v * h, x0 + 30 * u, y0 - v * h, GREY if v == 0 else PALE, 1.5)
        s.text(x0 - 10, y0 - v * h + 5, num(v), at='end', size=14)
    for m in (0, 10, 20, 30):
        s.text(x0 + m * u, y0 + 200 * h + 24, m, size=14)
    s.text(x0 + 15 * u, y0 + 200 * h + 48, t['minutes'], size=14)
    s.text(x0 - 40, 22, t['degrees'], at='start', size=14)
    big, small = euler(3), euler(15, 2)
    s.curve([(x0 + 10 * k * u, y0 - p[0] * h) for k, p in enumerate(big)], ORANGE, 3)
    for k, p in enumerate(big):
        s.dot(x0 + 10 * k * u, y0 - p[0] * h, ORANGE, 6)
        if k:
            s.text(x0 + 10 * k * u + 12, y0 - p[0] * h + (20 if p[0] < 0 else -8), num(round(p[0])), ORANGE, 'start', 15, True)
    s.curve([(x0 + m * u / 4, y0 - (50 + 30 * exp(-.3 * m / 4)) * h) for m in range(121)], BLUE, 3)
    for k, p in enumerate(small):
        s.dot(x0 + 2 * k * u, y0 - p[0] * h, GREEN, 4)
    for k, (word, colour) in enumerate((('life', BLUE), ('paper2', GREEN), ('paper10', ORANGE))):
        if k != 1:
            s.line(500, 120 + 30 * k, 528, 120 + 30 * k, colour, 3)
        if k:
            s.dot(514, 120 + 30 * k, colour, 5)
        s.text(538, 125 + 30 * k, t[word], at='start', size=15)
    return s


def shop(t, num):
    s, x0, y0, u, h = Sheet(700, 310), 70, 250, 68, 26
    for v in range(0, 9, 2):
        s.line(x0, y0 - v * h, x0 + 8 * u, y0 - v * h, GREY if v == 0 else PALE, 1.5)
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
    for m in range(9):
        s.text(x0 + m * u, y0 + 22, m, size=14)
    s.text(x0 + 4 * u, y0 + 46, t['time'], size=14)
    for k, c in ((0, ORANGE), (1, BLUE)):
        s.curve([(x0 + m * u / 20, y0 - awning(m / 20)[k] * h) for m in range(161)], c, 3)
    s.dot(x0 + u, y0 - awning(1)[0] * h, ORANGE, 5)
    s.text(x0 + u + 14, y0 - awning(1)[0] * h - 2, num(awning(1)[0], 1), at='start', size=16, bold=True)
    s.text(x0 + 3 * u, y0 - awning(2.8)[0] * h, t['awning'], ORANGE, 'start', 16, True)
    s.text(x0 + .25 * u, y0 - 1.15 * h, t['bell'], BLUE, 'start', 16, True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((fates, plane, damper, rules, paper, shop, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
