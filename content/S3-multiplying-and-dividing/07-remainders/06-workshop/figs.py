"""The pictures of the workshop of S3 Chapter 7."""
from math import cos, pi, sin

from landing import CREAM, DARK, GOLD, INK, RUST, WOOD
from market import chalk_line, closed_box, cloth, egg, egg_box, gosling, hen
from sheet import Sheet, both

BLUE = '#3f78b5'


def plate(s, x, y, eggs=0, k=1.0):
    """A white plate with a blue rim from above, without hollows, with 0 to 6 eggs on it."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{70 * k}" fill="#fff" stroke="{INK}" stroke-width="2.2"/><circle cx="{x}" cy="{y}" r="{61 * k}" fill="none" stroke="{BLUE}" stroke-width="{5 * k}"/>')
    r = 0 if eggs == 1 else 21 if eggs < 4 else 34
    for i in range(eggs):
        a = pi * (2 * i / eggs - .5)
        s.add(egg(x + r * k * cos(a), y + r * k * sin(a), .92 * k))


def leaf(x, y, turn=0):
    """A cabbage leaf, 46 long, with its middle at (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({turn})" stroke="#3f7146" stroke-width="2" stroke-linejoin="round"><path d="M0 24 C-20 22 -24 2 -15 -8 C-16 -20 -4 -26 2 -23 C14 -26 20 -12 16 -4 C24 8 16 22 0 24 Z" fill="#8cc07a"/>'
            '<path d="M0 24 V-14 M0 10 L-11 0 M0 10 L11 0 M0 -2 L-7 -10 M0 -2 L8 -9" fill="none"/></g>')


def dice(x, y, n, k=1.0):
    spots = {1: (4,), 2: (0, 8), 3: (0, 4, 8), 4: (0, 2, 6, 8), 5: (0, 2, 4, 6, 8), 6: (0, 2, 3, 5, 6, 8)}[n]
    return (f'<g transform="translate({x} {y}) scale({k})"><rect x="-36" y="-36" width="72" height="72" rx="12" fill="#fffdf7" stroke="{INK}" stroke-width="2.6"/>'
            + ''.join(f'<circle cx="{(i % 3 - 1) * 20}" cy="{(i // 3 - 1) * 20}" r="6.6" fill="{INK}"/>' for i in spots) + '</g>')


def card(s, x, y, n, w=92, h=112, size=46):
    s.rect(x - w / 2, y - h / 2, w, h, '#fffdf7', INK, 2.4, r=8)
    s.text(x, y + size * .35, n, size=size, bold=True)


def scissors(x, y, turn=0, k=1.0):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})"><path d="M0 0 L70 -15 L66 -3 L2 7 Z M0 0 L70 15 L66 3 L2 -7 Z" fill="#c9cfd4" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
            f'<ellipse cx="-20" cy="-13" rx="18" ry="11" transform="rotate(24 -20 -13)" fill="none" stroke="{RUST}" stroke-width="7"/><ellipse cx="-20" cy="13" rx="18" ry="11" transform="rotate(-24 -20 13)" fill="none" stroke="{RUST}" stroke-width="7"/></g>')


TEXT = {
    'en': dict(start='Start', p1='Seventeen loose eggs, a plate with a question mark, and three empty boxes with six nests each', p2='Three cards with 17, 24 and 26, a dice that shows five, and a track with fifteen squares that turns back after square 8',
               p3='An egg box without its lid: one of the six hollows is cut off, and scissors lie beside it', p4='Three goslings and ten cabbage leaves', p5='A chalk line with the numbers 0, 5, 10, 15, 20 and 25, and an egg between 20 and 25 at 23',
               p6='Four plates with the letters A, B, C and D. A has two eggs, B has six, C has four and D has none', p7='Five closed egg boxes and two loose eggs', p8='Seventeen hens and one crate with five openings', p9='Plates for 12 to 17 eggs: none, one, two, none, and then two question marks'),
    'vi': dict(start='Xuất phát', p1='Mười bảy quả trứng rời, chiếc đĩa có dấu hỏi, và ba hộp trống, mỗi hộp có sáu ổ', p2='Ba tấm thẻ ghi 17, 24 và 26, con xúc xắc ra mặt năm, và đường đua mười lăm ô, qua ô số 8 thì vòng ngược lại',
               p3='Vỉ trứng không nắp: một trong sáu hõm đã được cắt rời, chiếc kéo nằm bên cạnh', p4='Ba chú ngỗng con và mười lá bắp cải', p5='Vạch phấn có các số 0, 5, 10, 15, 20, 25, và một quả trứng ở chỗ số 23, giữa 20 và 25',
               p6='Bốn chiếc đĩa A, B, C, D. Đĩa A có hai quả trứng, đĩa B sáu quả, đĩa C bốn quả, đĩa D trống', p7='Năm hộp trứng đóng nắp và hai quả trứng rời', p8='Mười bảy cô gà mái và một chiếc lồng có năm khoang', p9='Đĩa ứng với 12 đến 17 quả trứng: 0, 1, 2, 0 quả, rồi hai dấu hỏi'),
}


def draw(lang, t, num):
    # 1: the play before the first box
    s = Sheet(700, 330)
    cloth(s)
    for i in range(17):
        s.add(egg(46 + 44 * (i % 10), 54 + 52 * (i // 10), 1.1))
    plate(s, 590, 100, 0, 1.05)
    s.text(590, 122, '?', RUST, size=62, bold=True)
    for x in (108, 262, 416):
        egg_box(s, x, 256, .9, 0)
    s.save('01', lang, t['p1'])

    # 2: the game
    s = Sheet(700, 330)
    cloth(s, '#f3dfb8')
    for x, n in ((96, 17), (214, 24), (332, 26)):
        card(s, x, 92, n)
    s.add(dice(560, 92, 5, 1.1))
    for i in range(15):
        x, y = 128 + 64 * (i if i < 8 else 15 - i), 196 + 62 * (i // 8)
        s.rect(x, y, 60, 54, '#fffdf7' if i < 14 else GOLD, INK, 2, r=5)
        s.text(x + 30, y + 37, i + 1, size=27, bold=True)
    s.text(78, 231, t['start'], size=19, bold=True)
    s.dot(54, 254, RUST, 11)
    s.dot(88, 254, BLUE, 11)
    s.save('02', lang, t['p2'])

    # 3: the plate out of an egg box
    s = Sheet(700, 300)
    cloth(s, '#f3dfb8')
    s.path('M136 50 H436 V156 H336 V250 H136 Q120 250 120 234 V66 Q120 50 136 50 Z', '#b9bab8', INK, 2.6)
    s.path('M372 176 H472 V254 Q472 270 456 270 H372 Z', '#b9bab8', INK, 2.6)
    for x, y in ((174, 102), (276, 102), (378, 102), (174, 200), (276, 200), (422, 223)):
        s.add(f'<circle cx="{x}" cy="{y}" r="36" fill="#7d8280" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y + 4}" r="24" fill="#6c716f"/>')
    s.add(scissors(600, 116, 155, 1.15))
    s.save('03', lang, t['p3'])

    # 4: ten leaves for three goslings
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#cfe0b4')
    for x in (150, 350, 550):
        s.add(gosling(x, 128, 1.75, 1))
    for i in range(10):
        s.add(leaf(64 + 64 * i, 222 + (-16, 14)[i % 2], (i * 37) % 80 - 40))
    s.save('04', lang, t['p4'])

    # 5: the line of fives
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#6f7f86')
    at = chalk_line(s, 60, 136, 23, 25, 5, size=28, floor=False)
    s.path(f'M{at(23)} 124 v-20', stroke=GOLD, width=5, opacity=0)
    s.add(egg(at(23), 72, 1.4))
    s.save('05', lang, t['p5'])

    # 6: four plates for bags of five
    s = Sheet(700, 230)
    cloth(s)
    for i, eggs in enumerate((2, 6, 4, 0)):
        x = 98 + 168 * i
        plate(s, x, 92, eggs, 1.05)
        s.text(x, 202, 'ABCD'[i], size=28, bold=True)
    s.save('06', lang, t['p6'])

    # 7: closed boxes
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, CREAM)
    s.rect(0, 196, 700, 34, WOOD)
    s.line(0, 196, 700, 196, DARK, 2.4)
    for i in range(5):
        s.add(closed_box(112 + 168 * (i % 3) + (84 if i > 2 else 0), 196 - 62 * (i // 3), 1.04))
    s.add(egg(590, 176, 1.15), egg(636, 176, 1.15))
    s.save('07', lang, t['p7'])

    # 8: hens that travel
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#dfe9c9')
    for i in range(17):
        s.add(hen(50 + 74 * (i % 9) + 37 * (i // 9), 84 + 82 * (i // 9), .74, 1, ('brown', 'white', 'grey')[i * 2 % 3 if i % 4 else 0]))
    s.rect(236, 218, 228, 128, '#8a6236', INK, 2.6, r=5)
    s.rect(246, 230, 208, 104, '#3f3225')
    for i in range(4):                                       # four bars, so five openings of 33.6
        s.rect(round(279.6 + 43.6 * i, 1), 226, 10, 112, WOOD, INK, 1.4)
    for y in (218, 334):
        s.rect(230, y, 240, 14, WOOD, INK, 2, r=3)
    s.save('08', lang, t['p8'])

    # 9: plates in a row
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, CREAM)
    for i, n in enumerate(range(12, 18)):
        x, y = 122 + 228 * (i % 3), 124 + 204 * (i // 3)
        s.text(x - 82, y + 12, n, size=36, bold=True)
        if i < 4:
            plate(s, x + 22, y, n % 3, 1.05)
        else:
            s.ring(x + 22, y, 72, 72, RUST, 3, '8 7')
            s.text(x + 22, y + 20, '?', RUST, size=56, bold=True)
    s.save('09', lang, t['p9'])


both(draw, TEXT)
