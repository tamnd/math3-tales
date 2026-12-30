"""The six pictures of T1 4.1: the two hills, the two dials, the coloured table, the staircase and the clock with 12 hours."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CLOCK, ODD, TABLE, squares

HE, SHE = ('bernard', dict(coat='#5d7a3a')), ('nell', dict(coat='#a9772a', hair='#c9c5bd'))
GRASS, STONE = '#d5e2c4', '#efece4'
TEXT = {
    'en': dict(
        no='No!', yes='Yes!', pears='pears', quinces='quinces', fog='fog', west='Quennadom’s hill', east='Pirrakarr’s hill',
        dials=['his dial, 7 marks', 'her dial, 11 marks'], stop=['11 stops at 4: a square', '7 stops at 7: no square'], key='a square',
        row='p', column='q', blue='p is a square on the dial of q', sand='p is no square there', ring='the mirror image has the other colour',
        top='219 on the dial of 383?', factor='219 = 3 · 73', ask=['3 on the dial of 383?', '73 on the dial of 383?'],
        turned=['383 on the dial of 3?', '383 on the dial of 73?'],
        walk=['stops at 2', 'stops at 18 = 2 · 3 · 3'], last=['2 on the dial of 3? No.', '2 on the dial of 73? Yes.'], back=['changed: yes', 'not changed: yes'], end='yes · yes = yes',
        is_='3 is a square', isnt='3 is no square', left=['÷3 leaves 1, ÷4 leaves 1', '÷3 leaves 2, ÷4 leaves 1', '÷3 leaves 1, ÷4 leaves 3', '÷3 leaves 2, ÷4 leaves 3'],
        road=[('Two questions', '7 on 11, and 11 on 7'), ('A table', 'its own mirror image'), ('The exception', 'both ÷4 leave 3'),
              ('The law', 'swap the two numbers'), ('A staircase', 'factor, swap, walk'), ('A clock', 'one number, all dials')],
        titles=['Two hills with fog between them. On the left a woman beside a bell calls No, on the right a man beside a pear tree calls Yes',
                'A dial with 7 marks where 1, 2 and 4 are blue, with a walk of 11 steps to 4, and a dial with 11 marks where 1, 3, 4, 5 and 9 are blue, with a walk of 7 steps to 7',
                'A square table of 14 primes from 3 to 47 in blue and sand. Rings stand where two primes meet that both leave 3 when they are divided by 4',
                'A staircase of questions from 219 on the dial of 383 through 3 and 73 down to the question for 2. Both branches end with yes',
                'A clock with the primes from 5 to 97 at the hours 1, 5, 7 and 11. Those at 1 and 11 are blue',
                'Six steps: two questions, table, exception, law, staircase, clock']),
    'vi': dict(
        no='Không!', yes='Có!', pears='lê', quinces='mộc qua', fog='sương mù', west='đồi của bà Quennadom', east='đồi của ông Pirrakarr',
        dials=['mặt của ông, 7 vạch', 'mặt của bà, 11 vạch'], stop=['11 dừng ở 4: số chính phương', '7 dừng ở 7: không phải số chính phương'], key='số chính phương trên mặt ấy',
        row='p', column='q', blue='p là số chính phương trên mặt q vạch', sand='không phải', ring='ô đối diện qua đường chéo có màu khác',
        top='219 trên mặt 383 vạch?', factor='219 = 3 · 73', ask=['3 trên mặt 383?', '73 trên mặt 383?'], turned=['383 trên mặt 3?', '383 trên mặt 73?'],
        walk=['dừng ở 2', 'dừng ở 18 = 2 · 3 · 3'], last=['2 trên mặt 3? Không.', '2 trên mặt 73? Có.'], back=['đổi ngược: có', 'giữ nguyên: có'], end='có · có = có',
        is_='trên mặt ấy, 3 là số chính phương', isnt='trên mặt ấy, 3 không phải', left=['chia 3 dư 1, chia 4 dư 1', 'chia 3 dư 2, chia 4 dư 1', 'chia 3 dư 1, chia 4 dư 3', 'chia 3 dư 2, chia 4 dư 3'],
        road=[('Hai câu hỏi', '7 với 11, và 11 với 7'), ('Một cái bảng', 'tự soi gương'), ('Ngoại lệ', 'cả hai chia 4 dư 3'),
              ('Luật', 'lật ngược câu hỏi'), ('Cầu thang', 'tách, lật, đi vòng'), ('Đồng hồ 12 giờ', 'một số, mọi mặt')],
        titles=['Hai ngọn đồi, ở giữa là sương mù. Bên trái một bà đứng cạnh quả chuông gọi Không, bên phải một ông đứng cạnh cây lê gọi Có',
                'Mặt 7 vạch có 1, 2, 4 màu xanh và một đường đi 11 bước đến 4. Mặt 11 vạch có 1, 3, 4, 5, 9 màu xanh và một đường đi 7 bước đến 7',
                'Bảng vuông của 14 số nguyên tố từ 3 đến 47 với hai màu xanh và cát. Vòng tròn nằm ở chỗ hai số cùng chia bốn dư 3 gặp nhau',
                'Cầu thang câu hỏi từ 219 trên mặt 383 vạch, qua 3 và 73, xuống đến câu hỏi về số 2. Cả hai nhánh đều kết thúc bằng có',
                'Đồng hồ với các số nguyên tố từ 5 đến 97 ở các giờ 1, 5, 7 và 11. Các số ở giờ 1 và 11 màu xanh',
                'Sáu bước: hai câu hỏi, bảng, ngoại lệ, luật, cầu thang, đồng hồ']),
}


def at(x, y, r, k, n):
    """The place of mark k on a dial with n marks: 0 at the top, and round with the clock."""
    a = radians(360 * k / n)
    return x + r * sin(a), y - r * cos(a)


def dial(s, x, y, r, n, blue=(), size=16):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r + 24}" fill="{STONE}" stroke="{INK}" stroke-width="2"/>')
    s.ring(x, y, r, colour=GREY, dash='')
    for k in range(n):
        p = at(x, y, r, k, n)
        s.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="15" fill="{BLUE if k in blue else "#fff"}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(p[0], p[1] + 5.5, k, '#fff' if k in blue else INK, size=size, bold=True)


def walk(s, x, y, r, n, steps, colour=ORANGE):
    """A walk inside the dial that goes a little nearer to the centre with each step."""
    pts = [at(x, y, r - 24 - .32 * i, i / 6, n) for i in range(6 * steps + 1)]
    s.curve(pts[:-2], colour, 3)
    s.arrow(*pts[-3], *at(x, y, r - 15, steps, n), colour, 3, head=12)


def tree(s, x, y, fruit, r=22):
    s.rect(x - 3, y - 26, 6, 28, '#8a6a45')
    s.dot(x, y - 40, '#8fb573', r)
    for dx, dy in ((-9, -46), (8, -50), (0, -34), (12, -36)):
        s.dot(x + dx, y + dy, fruit, 4)


def hills(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#eef4f8')
    s.path('M0 150C110 90 220 120 290 300H0Z', GRASS)
    s.path('M700 130C590 80 470 120 410 300H700Z', GRASS)
    for x, y, rx in ((350, 262, 118), (318, 226, 74), (392, 214, 66), (352, 184, 52)):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="24" fill="#fff" opacity=".9"/>')
    s.text(350, 266, t['fog'], size=16, italic=True)
    for x, y in ((40, 168), (92, 152)):
        tree(s, x, y, '#e2b52c')
    for x, y in ((660, 162), (606, 148)):
        tree(s, x, y, '#a9c23f')
    s.text(66, 196, t['quinces'], size=15)
    s.text(634, 192, t['pears'], size=15)
    s.path('M136 168V96H186V168', stroke='#8a6a45', width=5)
    s.path('M148 128C150 106 172 106 174 128L178 134H144Z', '#d9a941', INK, 1.5)
    s.dot(161, 138, INK, 4)
    s.add(kit.person(SHE, 222, 190, .72, 1, 35), kit.person(HE, 478, 190, .72, -1, 35))
    for x, y, tip, words in ((292, 72, 252, t['no']), (408, 72, 448, t['yes'])):
        s.rect(x - 42, y - 26, 84, 38, '#fff', INK, 1.5, 10)
        s.poly([(x + (tip > x) * 30 - 15 - 8, y + 11), (x + (tip > x) * 30 - 15 + 8, y + 11), (tip, y + 32)], '#fff', INK, 1.5)
        s.line(x + (tip > x) * 30 - 15 - 6, y + 11, x + (tip > x) * 30 - 15 + 6, y + 11, '#fff', 3)
        s.text(x, y, words, size=18, bold=True)
    s.text(110, 276, t['west'], size=16, bold=True)
    s.text(590, 276, t['east'], size=16, bold=True)
    return s


def dials(t, num):
    s = Sheet(700, 386)
    for x, n, steps, k in ((180, 7, 11, 0), (520, 11, 7, 1)):
        dial(s, x, 180, 110, n, squares(n))
        walk(s, x, 180, 110, n, steps)
        s.text(x, 28, t['dials'][k], size=17, bold=True)
        s.text(x, 186, f'{steps}', size=22, bold=True)
        s.text(x, 342, t['stop'][k], size=16)
    s.dot(300, 368, BLUE, 9)
    s.text(315, 373, t['key'], at='start', size=15)
    return s


def table(t, num):
    s, x0, y0, c = Sheet(700, 610), 128, 62, 33
    for j, q in enumerate(ODD):
        s.text(x0 + j * c + c / 2, y0 - 10, q, size=15, bold=q % 4 == 3)
        s.text(x0 - 12, y0 + j * c + c / 2 + 5, q, at='end', size=15, bold=q % 4 == 3)
    for i, p in enumerate(ODD):
        for j, q in enumerate(ODD):
            x, y = x0 + j * c, y0 + i * c
            if i == j:
                s.rect(x + 1, y + 1, c - 2, c - 2, '#fff', PALE, 1, 3)
                continue
            yes = TABLE[p, q] == 1
            s.rect(x + 1, y + 1, c - 2, c - 2, BLUE if yes else '#e6d3a8', r=3, opacity=.85 if yes else 1)
            if TABLE[q, p] != TABLE[p, q]:
                s.ring(x + c / 2, y + c / 2, 8, colour='#fff' if yes else INK, width=3, dash='')
    s.line(x0, y0, x0 + 14 * c, y0 + 14 * c, GREY, 1.5, '4 5')
    s.text(x0 - 34, y0 - 10, 'p', size=17, italic=True)
    s.text(x0 + 14 * c + 16, y0 - 10, 'q', size=17, italic=True)
    y = y0 + 14 * c + 24
    s.rect(128, y - 14, 18, 18, BLUE, r=3, opacity=.85)
    s.text(154, y, t['blue'], at='start', size=15)
    s.rect(452, y - 14, 18, 18, '#e6d3a8', r=3)
    s.text(478, y, t['sand'], at='start', size=15)
    s.ring(137, y + 28, 8, colour=INK, width=3, dash='')
    s.text(154, y + 33, t['ring'], at='start', size=15)
    return s


def stairs(t, num):
    s = Sheet(700, 470)

    def box(x, y, words, w=210, fill=SAND, bold=False):
        s.rect(x - w / 2, y, w, 38, fill, INK, 1.5, 8)
        s.text(x, y + 25, words, size=16, bold=bold)
    box(350, 12, t['top'], 250, bold=True)
    s.text(350, 76, t['factor'], size=16)
    for k, x in enumerate((180, 520)):
        s.arrow(350 + (x - 350) * .3, 54, x, 88, INK, 2)
        box(x, 92, t['ask'][k])
        s.arrow(x, 134, x, 180, ORANGE if k == 0 else INK, 3)
        if k == 0:
            s.line(x - 9, 148, x + 9, 166, ORANGE, 4)
            s.line(x - 9, 166, x + 9, 148, ORANGE, 4)
        box(x, 184, t['turned'][k])
        s.arrow(x, 226, x, 272, INK, 2)
        s.text(x + 14, 254, t['walk'][k], at='start', size=15)
        box(x, 276, t['last'][k])
        s.arrow(x, 318, x, 346, INK, 2)
        box(x, 350, t['back'][k], fill='#d6e4f3', bold=True)
        s.arrow(x, 392, 350 + (x - 350) * .42, 420, INK, 2)
    box(350, 420, t['end'], 210, '#d6e4f3', True)
    return s


def clock(t, num):
    s, x, y, r = Sheet(700, 506), 350, 262, 92
    s.add(f'<circle cx="{x}" cy="{y}" r="{r + 26}" fill="{STONE}" stroke="{INK}" stroke-width="2"/>')
    for h in range(1, 13):
        p, on = at(x, y, r, h, 12), h in (1, 5, 7, 11)
        if on:
            s.dot(*p, BLUE if h in (1, 11) else '#e6d3a8', 17)
        s.text(p[0], p[1] + 6, h, '#fff' if h in (1, 11) else INK if on else GREY, size=17, bold=on)
    for k, h in enumerate((1, 5, 7, 11)):
        ps = [p for p in CLOCK if p % 12 == h]
        right, low = h < 6, h in (5, 7)
        cx, cy = (560 if right else 140), (415 if low else 92)
        p = at(x, y, r + 30, h, 12)
        s.line(*p, cx + (-78 if right else 78), cy + (26 if low else 60), GREY, 1.5)
        for i, q in enumerate(ps):
            row, col = divmod(i, 4)
            fill, ink = (BLUE, '#fff') if CLOCK[q] == 1 else ('#e6d3a8', INK)
            s.rect(cx - 82 + col * 42, cy + row * 36, 38, 30, fill, r=6)
            s.text(cx - 63 + col * 42, cy + 21 + row * 36, q, ink, size=16, bold=True)
        s.text(cx, cy - 34, t['is_'] if h in (1, 11) else t['isnt'], size=16, bold=True)
        s.text(cx, cy - 13, t['left'][k], size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, make in enumerate((hills, dials, table, stairs, clock, road)):
        make(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
