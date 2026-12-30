"""The five pictures of the workshop: doors and rugs, the strip in thirds, the tree of the cups, the slippers, the shop window."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import alive, piece, right, rows, rugs_needed

WOOD, WARM = '#c9a57a', '#e3a45c'
TEXT = {
    'en': dict(
        first='Rugs by the first burning lamp', sleeper="The sleeper's rug", read='the postman reads', spare='back to the cupboard', cuts=['no line', '0', '0, 1', '0, 1, 1'], cm='cm',
        cup='cup', lady='the old lady',
        neighbours='and infinitely many others', shop='RULERS',
        titles=['Eight doors, of which 1 to 4 are open and dark. Below them the rugs 1 to 4 are filled and the rugs 5 to 8 are only outlines, and under all lies the rug of the sleeper',
                'Four strips below each other. From one to the next a third is kept, from 27 to 9 to 3 to 1 centimetre',
                'A tree that grows from the left to the right through seven cups. Most branches end at a cross, two go on',
                'The old lady with slippers and a row of other people with the same slippers, and more behind them',
                'A shop window with straight, round and egg-shaped rulers and a glass case with a ruler without marks, and Oliver in front of it']),
    'vi': dict(
        first='Thảm theo ngọn đèn sáng đầu tiên', sleeper='Thảm của người ngủ', read='bác đưa thư đọc', spare='cất lại vào tủ', cuts=['chưa đọc', '0', '0, 1', '0, 1, 1'], cm='cm',
        cup='chén', lady='bà cụ',
        neighbours='và vô hạn người khác', shop='BÁN THƯỚC',
        titles=['Tám cánh cửa, cửa 1 đến 4 mở và đèn tắt. Bên dưới, thảm 1 đến 4 được tô màu, thảm 5 đến 8 chỉ có viền, dưới cùng là thảm của người ngủ',
                'Bốn dải giấy xếp từ trên xuống. Mỗi lần giữ lại một phần ba, từ 27 xuống 9, 3 rồi 1 xăng-ti-mét',
                'Một cái cây mọc từ trái sang phải qua bảy chiếc chén. Phần lớn các nhánh dừng ở dấu chéo, hai nhánh đi tiếp',
                'Bà cụ đi đôi dép mới, bên cạnh là một hàng người đi đôi dép giống hệt, phía sau còn nhiều người nữa',
                'Một ô kính bày thước thẳng, thước tròn, thước hình quả trứng và một chiếc thước không có vạch trong hộp kính, Oliver đứng phía trước']),
}


def frame(s, x, y, w, h, fill, colour, dashed):
    s.add(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="6" fill="{fill}" stroke="{colour}" stroke-width="2"' + (' stroke-dasharray="5 5"' if dashed else '') + '/>')


def doors(t):
    s, seen = Sheet(700, 344), {1, 2, 3, 4}
    for n in range(1, 9):
        x, need = 24 + 76 * (n - 1), n in rugs_needed(seen)
        s.text(x + 29, 48, n, bold=True)
        s.rect(x, 58, 58, 92, '#fff' if n in seen else WOOD, INK, 2)
        if n in seen:
            s.dot(x + 29, 94, INK, 12)
            s.text(x + 29, 138, '0', bold=True)
        else:
            s.dot(x + 48, 106, INK, 4)
        frame(s, x, 192, 58, 46, WARM if need else '#fff', INK if need else GREY, not need)
        s.text(x + 29, 221, n, INK, bold=need)
    for y in (104, 215):
        for k in range(3):
            s.dot(642 + 12 * k, y, INK, 3)
    s.text(167, 22, t['read'], size=15)
    s.text(300, 180, t['first'], bold=True)
    s.text(471, 258, t['spare'], size=15)
    s.rect(24, 276, 590, 46, '#d9e4f1', INK, 2, r=8)
    s.text(319, 305, t['sleeper'], bold=True)
    return s


def strip(t):
    s, x0, u = Sheet(700, 304), 108, 20
    at = lambda v: x0 + u * float(v)
    for j, lines in enumerate(([], [0], [0, 1], [0, 1, 1])):
        a, b = piece(lines)
        y = 34 + 68 * j
        s.text(x0 - 20, y + 22, t['cuts'][j], at='end', bold=True, size=15)
        if j:
            c, d = piece(lines[:-1])
            frame(s, at(c), y, at(d) - at(c), 32, 'none', GREY, True)
            for lamp in (0, 1):
                e, f = piece([*lines[:-1], lamp])
                if lamp != lines[-1]:
                    s.rect(at(e), y, at(f) - at(e), 32, SAND, INK, 1.5)
                    if f - e > 2:
                        s.text(at(f if lamp == 0 else e), y + 52, int(f if lamp == 0 else e), size=15)
            for v in (c, d):
                if v not in (a, b):
                    s.text(at(v), y + 52, int(v), size=15)
        s.rect(at(a), y, at(b) - at(a), 32, WARM, INK, 2)
        for v in (a, b):
            s.text(at(v), y + 52, int(v), size=15, bold=True)
    s.text(at(27) + 14, 86, t['cm'], at='start', size=15)
    return s


def tree(t):
    s = Sheet(700, 372)
    leaves = [a for n in range(1, 8) for a in rows(n) if n == 7 or not any(right((*a, v)) for v in (0, 1))]
    leaves.sort()
    ys = {a: 74 + 270 * i / (len(leaves) - 1) for i, a in enumerate(leaves)}
    for n in range(6, -1, -1):
        for a in (rows(n) if n else [()]):
            if a not in ys:
                kids = [ys[(*a, v)] for v in (0, 1) if (*a, v) in ys]
                ys[a] = sum(kids) / len(kids)
    at = lambda a: (56 + 78 * len(a), ys[a])
    for a in sorted(ys, key=len, reverse=True):
        if a:
            live = alive(a)
            s.line(*at(a[:-1]), *at(a), ORANGE if live else GREY, 4 if live else 2.5)
    for a in ys:
        x, y = at(a)
        if not a:
            s.dot(x, y, INK, 4)
            continue
        live = alive(a)
        s.dot(x, y, INK if live else GREY, 10)
        if not a[-1]:
            s.dot(x, y, '#fff', 7.5)
        if a in leaves and len(a) < 7:
            s.line(x + 12, y, x + 34, y, GREY, 2.5)
            for d in (-1, 1):
                s.line(x + 36, y - 8 * d, x + 52, y + 8 * d, '#a5542f', 3)
        elif len(a) == 7:
            s.arrow(x + 14, y, x + 58, y, ORANGE, 4)
    s.text(56, 34, t['cup'], bold=True, size=15)
    for n in range(1, 8):
        s.text(56 + 78 * n, 34, n, bold=True)
        s.line(56 + 78 * n, 44, 56 + 78 * n, 52, INK, 1.5)
    return s


def slipper(x, y, z=.8):
    return f'<path transform="translate({x:.1f} {y}) scale({z:.2f})" d="M-11 0 h26 q2 -9 -10 -11 q-5 5 -16 4 z" fill="#e0a92e" stroke="{INK}" stroke-width="1.8"/>'


def slippers(t):
    s, floor = Sheet(700, 262), 196
    crowd = [('clara', '#7d6b91', '#dcdcdc'), ('dealer', '#4d7c5a', '#5a4632'), ('nell', '#a5542f', '#26211f'), ('officer', '#26365e', '#8d8a86'), ('magnus', '#6b5b8c', '#d9b25a')]
    for k, (who, coat, hair) in enumerate(crowd):
        x = 62 + 88 * k + (14 if k else 0)
        s.add(kit.person((who, dict(coat=coat, hair=hair)), x, floor, 1, 1 if k % 2 == 0 else -1), slipper(x - 8, floor + 3), slipper(x + 13, floor + 3))
    for k, (who, z) in enumerate((('clara', .82), ('dealer', .68), ('nell', .56), ('officer', .46))):
        x = 506 + 47 * k - 4 * k * k
        s.add('<g opacity=".5">', kit.person((who, dict(coat=GREY, hair='#6b6b6b')), x, floor, z, -1), '</g>', slipper(x - 8 * z, floor + 3, .8 * z), slipper(x + 13 * z, floor + 3, .8 * z))
    for k in range(3):
        s.dot(652 + 12 * k, floor - 26, INK, 3)
    s.line(20, floor + 5, 680, floor + 5, INK, 1.5)
    s.text(62, 238, t['lady'], bold=True)
    s.text(420, 238, t['neighbours'], bold=True)
    return s


def shop(t):
    s = Sheet(700, 330)
    s.rect(40, 74, 500, 214, SAND, INK, 2.5)
    s.rect(40, 26, 500, 40, '#a5542f', INK, 2.5, r=6)
    s.text(290, 53, t['shop'], '#fff', size=20, bold=True)
    s.rect(70, 100, 230, 22, '#fff', INK, 2)
    for k in range(24):
        s.line(70 + 10 * k, 100, 70 + 10 * k, 100 + (12 if k % 5 == 0 else 7), INK, 1.4)
    s.rect(70, 142, 90, 18, '#fff', INK, 2)
    for k in range(10):
        s.line(70 + 10 * k, 142, 70 + 10 * k, 142 + (10 if k % 5 == 0 else 6), INK, 1.4)
    for x, y, a, b in ((116, 224, 42, 42), (238, 218, 38, 52)):
        pts = [(x + a * cos(pi * k / 24) * (1 - .16 * sin(pi * k / 24) * (a != b)), y + b * sin(pi * k / 24)) for k in range(49)]
        s.poly(pts, '#fff', INK, 2)
        for k in range(24):
            p = pts[2 * k]
            f = .82 if k % 6 == 0 else .9
            s.line(p[0], p[1], x + f * (p[0] - x), y + f * (p[1] - y), INK, 1.4)
    s.rect(340, 130, 172, 120, '#e8f1f7', BLUE, 2.5)
    s.rect(362, 184, 128, 20, '#fff', INK, 2)
    s.line(352, 146, 372, 138, '#fff', 4)
    s.rect(330, 250, 192, 18, WOOD, INK, 2)
    s.line(20, 288, 680, 288, INK, 2.5)
    s.add(kit.person('oliver', 612, 286, 1.1, -1))
    return s


def draw(lang, t, num):
    for i, s in enumerate([doors(t), strip(t), tree(t), slippers(t), shop(t)], 1):
        s.save(f'{i:02}', lang, t['titles'][i - 1])


both(draw, TEXT)
