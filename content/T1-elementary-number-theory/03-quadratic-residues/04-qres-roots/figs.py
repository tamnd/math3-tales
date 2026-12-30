"""The pictures of T1 3.4: the goats with bells, twelve factors, the dial of eight, the dial of four, the rounds and the forty gates."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DIAL, SMALL, opens, rounds

CAVE = runpy.run_path(str(Path(__file__).resolve().parent.parent/'cave.py'))
gunn, goat, gate, spot, chip, legend = (CAVE[k] for k in ('gunn', 'goat', 'gate', 'spot', 'chip', 'legend'))

TEXT = {
    'en': {
        'titles': ['Goats with bells in front of the open gate 5', 'Twelve factors 2 in the hall of 23', 'The dial of eight numbers in the hall of 41',
                   'The dial of four numbers from an open gate', 'Two rounds of repair', 'The forty gates of the hall of 41', 'The steps of the tale'],
        'hall': 'the hall of 41', 'one': 'eleven make 1', 'whole': 'all twelve make 2', 'half': '2⁶ ≡ 18', 'start': 'end: 1', 'error': 'error factor 9', 'place': 'place',
        'need': '6 steps are missing', 'get': 'the caller gets 3: times 14', 'work': '2 · 14 = 28', 'gate2': 'from gate 2, which is open', 'miss': '1 step is missing, and it has no half',
        'try': 'try', 'err': 'error', 'sq': 'squarings to 1', 'round': 'round', 'found': 'the caller', 'open': 'open', 'shut': 'shut',
        'road': [('One more than half', 'cut the power in two'), ('Error factor', 'a try that is wrong by 9'), ('The dial', 'a shut gate draws it'),
                 ('An even place', 'half of the way exists'), ('Rounds', 'one squaring less each time'), ('Luck', 'two tries on average')],
    },
    'vi': {
        'titles': ['Đàn dê đeo chuông trước cổng 5 đang mở', 'Mười hai thừa số 2 trong gian 23', 'Mặt đồng hồ tám số trong gian 41',
                   'Mặt đồng hồ bốn số từ một cổng mở', 'Hai lượt sửa', 'Bốn mươi cánh cổng của gian 41', 'Các bước của câu chuyện'],
        'hall': 'gian 41', 'one': 'mười một thừa số cho 1', 'whole': 'cả mười hai cho 2', 'half': '2⁶ ≡ 18', 'start': 'cuối: 1', 'error': 'thừa số sai lệch 9', 'place': 'vạch',
        'need': 'còn thiếu 6 bước', 'get': 'người gọi nhận 3 bước: nhân 14', 'work': '2 · 14 = 28', 'gate2': 'từ cổng 2, một cổng mở', 'miss': 'còn thiếu 1 bước, không chia đôi được',
        'try': 'số thử', 'err': 'sai lệch', 'sq': 'số lần bình phương để về 1', 'round': 'lượt', 'found': 'người gọi', 'open': 'mở', 'shut': 'đóng',
        'road': [('Nửa vòng thêm một', 'chia đôi lũy thừa'), ('Thừa số sai lệch', 'lần thử lệch 9'), ('Mặt đồng hồ', 'do một cổng đóng vẽ ra'),
                 ('Vạch chẵn', 'có nửa quãng đường'), ('Các lượt sửa', 'mỗi lượt bớt một lần'), ('May mắn', 'trung bình hai lần chỉ')],
    },
}


def morning(t):
    s = Sheet(700, 290)
    s.line(14, 266, 686, 266, INK, 2)
    s.text(104, 40, t['hall'], bold=True)
    gate(s, 54, 140, 5, True, 92, 124)
    for i in range(7):
        s.line(92+i*7, 262, 98+i*7+(i % 3)*4, 254-(i % 2)*5, '#c79a2b', 2)
    for x, k, n, c, old in ((222, .9, 28, '#cbb497', False), (318, 1.1, 13, '#e6e0d2', True), (410, .8, 2, '#8f8172', False)):
        s.add(goat(x, 266, k, 1, c, old))
        s.line(x+22*k, 266-40*k, x+22*k, 266-32*k, INK, 1.4)
        s.add(f'<circle cx="{x+22*k:.0f}" cy="{266-24*k:.0f}" r="12" fill="#f3d27a" stroke="{INK}" stroke-width="1.4"/>')
        s.text(x+22*k, 271-24*k, n, size=14, bold=True)
    s.line(344, 218, 354, 211, '#c79a2b', 2.6)
    s.add(gunn(494, 266, 1, -1, 25), person('oliver', 574, 266, 1.05, -1, -10), person('alice', 640, 266, 1.05, -1, -25))
    return s


def twelve(t):
    s = Sheet(700, 210)
    for i in range(12):
        x = 38+i*52+(20 if i > 5 else 0)
        s.cell(x, 70, 40, 40, 2, BLUE if i == 11 else PALE, 1, '#fff' if i == 11 else INK, True)
    s.path('M38 58 V48 H618 V58', stroke=INK)
    s.text(328, 38, t['one'])
    for x in (38, 370):
        s.path(f'M{x} 122 V132 H{x+300} V122', stroke=BLUE)
        s.text(x+150, 156, t['half'], BLUE, bold=True)
    s.text(354, 194, t['whole']+':  18 · 18 ≡ 2', bold=True)
    return s


def dial(s, cx, cy, r, values, mark):
    n = len(values)
    s.ring(cx, cy, r, colour=GREY, dash=None)
    for k, v in enumerate(values):
        x, y = spot(cx, cy, r, k, n)
        hot = k in (0, mark)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="19" fill="{BLUE if k == 0 else ORANGE if hot else SAND}" stroke="{INK}" stroke-width="1.4"/>')
        s.text(x, y+6, v, '#fff' if hot else INK, bold=hot, size=17)
        a, b = spot(cx, cy, r-34, k, n)
        s.text(a, b+5, k, GREY, size=14)


def way(s, cx, cy, r, start, n):
    """An arc outside of the dial from the place of the error to the end."""
    a, b = spot(cx, cy, r, start+.2, n), spot(cx, cy, r, n-.25, n)
    s.path(f'M{a[0]:.1f} {a[1]:.1f}A{r} {r} 0 {int((n-start)/n > .5)} 1 {b[0]:.1f} {b[1]:.1f}', stroke=ORANGE, width=2.5)
    c = spot(cx, cy, r, n-.3, n)
    s.arrow(*c, *spot(cx, cy, r, n-.17, n), ORANGE, 2.5)


def eight(t):
    s = Sheet(700, 330)
    dial(s, 200, 166, 104, DIAL, 2)
    way(s, 200, 166, 136, 2, 8)
    for i, (k, bold) in enumerate((('error', True), ('need', False), ('get', False), ('work', True))):
        s.text(390, 116+i*34, t[k], ORANGE if i == 0 else INK, at='start', bold=bold)
    s.text(200, 171, t['place'], GREY, size=14)
    return s


def four(t):
    s = Sheet(700, 260)
    dial(s, 180, 132, 78, SMALL, 3)
    way(s, 180, 132, 110, 3, 4)
    s.text(180, 137, t['place'], GREY, size=14)
    s.text(350, 96, t['gate2'], at='start', bold=True)
    s.text(350, 132, t['error'], ORANGE, at='start', bold=True)
    s.text(350, 168, t['miss'], at='start')
    return s


def repair(t):
    s = Sheet(700, 230)
    for i, (x, e, n) in enumerate(rounds(5, 41, 3)):
        left = 20+i*236
        s.rect(left, 30, 188, 166, SAND if i < 2 else PALE, INK, 1.5, 9)
        s.text(left+94, 62, f"{t['try']} {x}" if i < 2 else f"{t['found']} {x}", BLUE if i == 2 else INK, bold=True, size=18)
        s.text(left+94, 96, f"{t['err']} {e}", ORANGE if e > 1 else INK, bold=True)
        s.text(left+94, 134, t['sq'], size=14)
        s.text(left+94, 176, n, bold=True, size=28)
        if i < 2:
            s.arrow(left+192, 112, left+232, 112, INK, 2.2)
            s.text(left+212, 96, i+1, bold=True)
    s.text(232, 220, f"{t['round']} 1", GREY, size=14)
    s.text(468, 220, f"{t['round']} 2", GREY, size=14)
    return s


def forty(t):
    s = Sheet(700, 230)
    for a in range(1, 41):
        chip(s, 60+((a-1) % 10)*64, 30+(a-1)//10*44, a, opens(a, 41), 16, 15)
    legend(s, 60, 212, t['open'], t['shut'], 130)
    return s


def draw(lang, t, num):
    for i, f in enumerate((morning, twelve, eight, four, repair, forty)):
        f(t).save(f'{i+1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
