"""The five pictures of the workshop of A2 Chapter 14, drawn from the loads, the baking paper and the beans."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LOADS, TURN, turned

BRASS, GREEN = '#c9a24a', '#4d7c5a'
TEXT = {
    'en': dict(
        window='the window', lift='the lift carries 1200', before='before the turn', after='after the turn',
        first='first throw', second='second throw', card='card', jar='jar', note='notebook',
        titles=['Six loads before the shaft, a wheel of 1170 kilograms and five boxes, and the window of the engine with 0',
                'Two arrows to (3, 4) and (1, 3) in grey, and the same arrows after the turn in colour, to (5, 0) and (3, 1)',
                'Two arrows to (5, 3) and (0, 1) in grey, and the same arrows after the turn in colour, to (5.4, -2.2) and (0.8, 0.6)',
                'Two cups. A portion from the first has three white beans and one brown one, a portion from the second one white and one brown',
                'A pair of scales. The pan with the notebook hangs low, the pan with a jar and a card hangs high']),
    'vi': dict(
        window='ô kính', lift='thang chở được 1200', before='trước khi xoay', after='sau khi xoay',
        first='lần gieo đầu', second='lần gieo sau', card='tấm thẻ', jar='hũ', note='sổ tay',
        titles=['Sáu món hàng trước giếng thang máy, một bánh xe 1170 ki-lô-gam và năm cái hộp, và ô kính của cỗ máy hiện số 0',
                'Hai mũi tên tới (3; 4) và (1; 3) màu xám, và hai mũi tên ấy sau khi xoay, có màu, tới (5; 0) và (3; 1)',
                'Hai mũi tên tới (5; 3) và (0; 1) màu xám, và hai mũi tên ấy sau khi xoay, có màu, tới (5,4; -2,2) và (0,8; 0,6)',
                'Hai cái cốc. Một phần từ cốc thứ nhất có ba hạt trắng và một hạt nâu, một phần từ cốc thứ hai có một trắng và một nâu',
                'Một cái cân hai đĩa. Đĩa có quyển sổ tay trĩu xuống, đĩa có cái hũ và tấm thẻ nhô lên']),
}


def paper(lang, t, num, points, size):
    """Axes, the grey arrows, and the coloured ones after the turn with the clock."""
    c = '; ' if lang == 'vi' else ', '
    s = Sheet(700, size[2])
    p = s.plane(size[0], size[1], 62, (0, 6), size[3], True, 1)
    for point, colour, old_at, new_at in points:
        new = tuple(map(float, turned(point, *TURN)))
        for v, col, (dx, dy, at) in ((point, GREY, old_at), (new, colour, new_at)):
            s.arrow(*p(0, 0), *p(*v), col, 3.5 if col != GREY else 2.5)
            x, y = p(*v)
            s.text(x + dx, y + dy, '(' + c.join(num(a, 0 if a == int(a) else 1) for a in v) + ')', col, at, 17, col != GREY)
    s.line(520, 40, 556, 40, GREY, 2.5)
    s.text(566, 46, t['before'], GREY, 'start', 16)
    s.line(520, 65, 556, 65, BLUE, 3.5)
    s.line(520, 73, 556, 73, ORANGE, 3.5)
    s.text(566, 74, t['after'], INK, 'start', 16)
    return s


def draw(lang, t, num):
    title = iter(t['titles'])
    # 1 the loads and the window
    s = Sheet(700, 270)
    s.line(20, 220, 470, 220, INK, 3)
    s.ring(95, 155, 64, 64, INK, 5, None)
    s.ring(95, 155, 12, 12, INK, 3, None)
    for dx, dy in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        s.line(95 + 12 * dx, 155 + 12 * dy, 95 + 62 * dx, 155 + 62 * dy, INK, 3)
    s.text(95, 250, str(LOADS[0]), bold=True, size=18)
    x = 180
    for load in LOADS[1:]:
        w = 62 if load == 14 else 40
        s.rect(x, 220 - w, w, w, SAND, INK, 2, 3)
        s.text(x + w / 2, 250, str(load), bold=True, size=18)
        x += w + 12
    s.rect(500, 50, 176, 170, BRASS, INK, 2, 10, .55)
    s.text(588, 82, t['window'], size=16)
    s.rect(522, 96, 132, 56, '#fff', INK, 2, 6)
    s.text(588, 135, '0', bold=True, size=30)
    s.text(588, 190, t['lift'], size=14)
    s.save('01', lang, next(title))

    # 2 and 3 the two turns
    paper(lang, t, num, [((3, 4), BLUE, (12, 0, 'start'), (0, -12, 'middle')), ((1, 3), ORANGE, (-10, -8, 'middle'), (12, -6, 'start'))],
          (60, 290, 330, (0, 4))).save('02', lang, next(title))
    paper(lang, t, num, [((5, 3), BLUE, (12, 0, 'start'), (12, 14, 'start')), ((0, 1), ORANGE, (10, -10, 'start'), (12, 22, 'start'))],
          (60, 225, 430, (-3, 3))).save('03', lang, next(title))

    # 4 the two cups
    s = Sheet(700, 250)
    for x, white, name in ((60, 3, t['first']), (390, 1, t['second'])):
        s.path(f'M{x} 60h100l-10 120q-2 10 -12 10h-56q-10 0 -12 -10z', fill=PALE, stroke=INK, width=2.5)
        for k in range(14):
            bx, by = x + 24 + 17 * (k % 4) + 6 * (k // 4 % 2), 174 - 15 * (k // 4)
            s.add(f'<ellipse cx="{bx}" cy="{by}" rx="8" ry="6" fill="{"#8a5a2b" if k % (white + 1) == white else "#fff"}" stroke="{INK}" stroke-width="1.2"/>')
        s.arrow(x + 112, 125, x + 150, 125, GREY, 2.5)
        s.rect(x + 160, 78, 84, 94, '#fff', GREY, 1.5, 10)
        for k in range(white + 1):
            s.add(f'<ellipse cx="{x + 184 + 36 * (k % 2)}" cy="{104 + 40 * (k // 2)}" rx="13" ry="10" fill="{"#8a5a2b" if k == white else "#fff"}" stroke="{INK}" stroke-width="2"/>')
        s.text(x + 50, 222, name, size=16)
        s.text(x + 202, 200, f'{white} : 1', bold=True, size=18)
    s.save('04', lang, next(title))

    # 5 the scales
    s = Sheet(700, 300)
    s.rect(270, 272, 160, 12, BRASS, INK, 2, 4)
    s.line(350, 272, 350, 62, INK, 6)
    s.line(170, 92, 530, 42, BRASS, 8)
    s.dot(350, 67, INK, 7)
    for x, top, pan in ((170, 92, 232), (530, 42, 172)):
        s.line(x, top, x - 78, pan, GREY, 1.8)
        s.line(x, top, x + 78, pan, GREY, 1.8)
        s.path(f'M{x - 90} {pan}h180q-20 26 -60 26h-60q-40 0 -60 -26z', fill=BRASS, stroke=INK, width=2)
    s.rect(137, 176, 66, 56, BLUE, INK, 2, 4)
    s.line(147, 176, 147, 232, '#fff', 2)
    s.text(70, 204, t['note'], size=16)
    s.path('M494 118h34v6q8 4 8 12v30q0 6 -6 6h-38q-6 0 -6 -6v-30q0 -8 8 -12z', fill=SAND, stroke=INK, width=2)
    s.rect(550, 140, 46, 32, '#fff', INK, 2, 3)
    for y in (150, 158):
        s.line(556, y, 588, y, GREY, 1.5)
    s.text(460, 152, t['jar'], at='end', size=16)
    s.text(612, 152, t['card'], at='start', size=16)
    s.save('05', lang, next(title))


both(draw, TEXT)
