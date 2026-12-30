"""The pictures of the workshop of T1 Chapter 3: the entrance, the hall of the play, the beans, the three rows and the two hills."""
import runpy
from pathlib import Path

from kit import WOOD, person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import RIDDLE, beans, callers, is_open

CAVE = runpy.run_path(str(Path(__file__).resolve().parent.parent/'cave.py'))
spot, chip, cavern, legend = (CAVE[k] for k in ('spot', 'chip', 'cavern', 'legend'))

TEXT = {
    'en': {
        'titles': ['Alice with the key and the beans at the entrance of the cave', 'The hall of 13 with the call of goat 5', 'Six beans on the strip for gate 5',
                   'Three rows of full and empty fields', 'Two hills with fog between them'],
        'beans': 'beans', 'call': 'goat 5 calls', 'square': '5 · 5 = 25, and 25 leaves 12', 'opens': 'gate 12 opens', 'who': 'callers: 5 and 8', 'open': 'open', 'shut': 'shut',
        'fold': 'the fold', 'half': 'lower half', 'upper': 'beyond the fold: 3 beans', 'row': 'Row',
        'left': 'Is gate 5 open in the hall of 41?', 'right': 'Is gate 41 open in the hall of 5?', 'fog': 'fog',
    },
    'vi': {
        'titles': ['Alice cầm chìa khóa và túi đậu ở cửa hang', 'Gian 13 khi dê số 5 gọi', 'Sáu hạt đậu trên băng giấy cho cổng 5',
                   'Ba hàng ô đậm và ô trống', 'Hai ngọn đồi với sương mù ở giữa'],
        'beans': 'đậu', 'call': 'dê số 5 gọi', 'square': '5 · 5 = 25, và 25 chia 13 dư 12', 'opens': 'cổng 12 mở', 'who': 'người gọi: 5 và 8', 'open': 'mở', 'shut': 'đóng',
        'fold': 'nếp gấp', 'half': 'nửa dưới', 'upper': 'bên kia nếp gấp: 3 hạt', 'row': 'Hàng',
        'left': 'Cổng 5 có mở trong gian 41 không?', 'right': 'Cổng 41 có mở trong gian 5 không?', 'fog': 'sương mù',
    },
}


def entrance(t):
    s = Sheet(700, 270)
    s.line(14, 246, 686, 246, INK, 2)
    cavern(s, 60, 34, 300, 212)
    s.path('M150 246 V150 C150 96 270 96 270 150 V246 Z', '#3a3532', INK, 2)
    s.add(person('alice', 420, 246, 1.15, -1, 30))
    s.ring(385, 122, 9, colour='#a97e1c', width=4, dash=None)
    s.path('M385 131 V166 M385 154 h9 M385 163 h9', stroke='#a97e1c', width=4)
    s.path('M508 246 C488 214 502 198 520 190 L510 176 H554 L544 190 C566 198 580 216 560 246 Z', '#cdb58a', INK, 1.6)
    s.path('M518 190 H546', stroke=WOOD, width=3)
    s.text(533, 226, t['beans'], bold=True, size=15)
    for x, y in ((588, 241), (604, 239), (622, 242)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4.4" fill="#8a4b2f" stroke="{INK}" stroke-width="1"/>')
    return s


def hall(t):
    s = Sheet(700, 330)
    cx, cy, r, n = 200, 166, 128, 13
    for x in callers(12, n):
        s.arrow(*spot(cx, cy, r-22, x, n), *spot(cx, cy, r-22, 12, n), ORANGE, 3 if x == 5 else 1.8)
    for k in range(n):
        x, y = spot(cx, cy, r, k, n)
        if k:
            chip(s, x, y, k, is_open(k, n), 17)
            if k in callers(12, n):
                s.ring(x, y, 22, colour=ORANGE, width=3, dash=None)
        else:
            s.text(x, y+6, 0, INK, bold=True)
    for i, k in enumerate(('call', 'square', 'opens', 'who')):
        s.text(390, 104+i*34, t[k], at='start', bold=i in (0, 2))
    legend(s, 400, 262, t['open'], t['shut'], 110)
    return s


def strip(t):
    s = Sheet(700, 178)
    w, x0 = 52, 38
    for k in range(1, 13):
        x = x0+(k-1)*w
        s.rect(x, 66, w, 62, SAND if k < 7 else '#fff', INK, 1.5)
        s.text(x+w/2, 118, k, bold=True, size=17)
        if k in beans(5):
            s.add(f'<ellipse cx="{x+w/2}" cy="84" rx="12" ry="8" fill="#8a4b2f" stroke="{INK}" stroke-width="1.2" transform="rotate(-18 {x+w/2} 84)"/>')
    s.line(x0+6*w, 40, x0+6*w, 144, ORANGE, 3, '7 5')
    s.text(x0+6*w, 30, t['fold'], ORANGE, bold=True)
    s.text(x0+3*w, 160, t['half'])
    s.text(x0+9*w, 160, t['upper'])
    return s


def three(t):
    s = Sheet(700, 176)
    for i, (name, row) in enumerate(RIDDLE.items()):
        y = 16+i*52
        s.text(20, y+22, f"{t['row']} {name}", at='start', bold=True)
        for k, v in enumerate(row):
            s.rect(98+k*19.4, y, 19.4, 32, BLUE if v else '#fff', GREY, 1)
    return s


def hills(t):
    s = Sheet(700, 290)
    s.path('M10 270 C90 250 110 120 180 118 C250 120 270 250 350 270 Z', '#a9bd8c', INK, 1.8)
    s.path('M350 270 C430 250 450 120 520 118 C590 120 610 250 690 270 Z', '#a9bd8c', INK, 1.8)
    for x, y, w in ((350, 156, 88), (326, 190, 104), (374, 224, 124), (346, 256, 150)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="24" fill="{PALE}" opacity=".92"/>')
    s.text(350, 212, t['fog'], italic=True)
    s.add(person('alice', 180, 122, .74, 1, 20), person('oliver', 520, 122, .74, -1, 20))
    s.text(180, 24, t['left'], bold=True)
    s.text(520, 24, t['right'], bold=True)
    return s


def draw(lang, t, num):
    for i, f in enumerate((entrance, hall, strip, three, hills)):
        f(t).save(f'{i+1:02d}', lang, t['titles'][i])


both(draw, TEXT)
