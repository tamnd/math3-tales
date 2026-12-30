"""The four pictures of the workshop of A1 chapter 1: the lamps of the play, the ways of the ant, the shadow of a pencil, three kinds of answer."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PENCIL, TRIPS, add, corners, routes, shadow

NIGHT, GREEN, GOLD, WHITE = '#26304a', '#2f8f4e', '#8a6a00', '#ffffff'
GLOW = {'red': (10, 0, 0), 'green': (0, 10, 0), 'yellow': (10, 10, 0), 'blue': (0, 0, 10)}
TEXT = {
    'en': dict(c=',', yours='yours', card='the card', lamps=['red', 'green', 'yellow'], start='origin', sugar='sugar', wall='the wall', light='light', axes=('right', 'up'), shade='shadow', pencil='pencil', cm='cm', kinds=['one recipe', 'many recipes', 'no recipe'],
               lines=[['3 of u and 2 of v'], ['6 red, 2 green', '4 red, 2 yellow'], ['the cat is asleep']], names=['the point (8, 9)', 'orange (6, 2, 0)', 'violet (5, 0, 9)'],
               titles=['A sheet with two halves, brown on the left and orange on the right, and three lamps with the dials at 2, 2 and 0', 'Six ways from the origin to (5, 1) along the arrows (4, 2), (-1, 3) and (2, -4) look like a wire box',
                       'A pencil at the angles 0, 30, 45, 60 and 90 degrees to a wall, with shadows of 14, 12.1, 9.9, 7 and 0 centimetres', 'Three cases: one recipe for the point (8, 9), many for orange, none for violet']),
    'vi': dict(c=';', yours='đèn của bạn', card='màu trên thẻ', lamps=['đỏ', 'xanh lá', 'vàng'], start='gốc tọa độ', sugar='hạt đường', wall='bức tường', light='ánh sáng', axes=('phải', 'lên'), shade='bóng', pencil='bút chì', cm='cm', kinds=['một công thức', 'nhiều công thức', 'không có công thức'],
               lines=[['3 lần u và 2 lần v'], ['6 đỏ, 2 xanh lá', '4 đỏ, 2 vàng'], ['con mèo đang ngủ']], names=['điểm (8; 9)', 'màu cam (6; 2; 0)', 'màu tím (5; 0; 9)'],
               titles=['Tấm vải có hai nửa, bên trái màu nâu, bên phải màu cam, và ba ngọn đèn với núm vặn ở vạch 2, 2 và 0', 'Sáu đường từ gốc tọa độ đến (5; 1) theo các mũi tên (4; 2), (-1; 3) và (2; -4) trông như cái hộp bằng dây thép',
                       'Cây bút tạo với tường góc 0, 30, 45, 60 và 90 độ, bóng dài 14; 12,1; 9,9; 7 và 0 xentimét', 'Ba trường hợp: một công thức cho điểm (8; 9), nhiều công thức cho màu cam, không có công thức nào cho màu tím']),
}


def pair(t, v):
    return '(' + (t['c'] + ' ').join(str(x).replace('-', '−') for x in v) + ')'


def light(v, full=10):
    """The colour on a screen for an amount of light."""
    return '#' + ''.join(f'{round(255 * min(1, c / full) ** (1 / 2.2)):02x}' for c in v)


def dial(s, x, y, value, r=24):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    for i in range(11):
        a = radians(225 - 27 * i)
        s.line(x + (r - 6) * cos(a), y - (r - 6) * sin(a), x + (r - 2) * cos(a), y - (r - 2) * sin(a), INK, 1.2)
    a = radians(225 - 27 * value)
    s.line(x, y, x + (r - 9) * cos(a), y - (r - 9) * sin(a), INK, 4)


def lamp(s, x, y, colour):
    s.path(f'M{x - 17} {y - 44}H{x + 17}L{x + 25} {y - 8}H{x - 25}Z', colour, INK, 1.5)
    s.rect(x - 28, y - 8, 56, 8, '#5a4632', INK, 1.2)


def play(t, num):
    s, marks = Sheet(700, 380), (2, 2, 0)
    s.rect(0, 0, 700, 380, NIGHT)
    mine = (marks[0] + marks[2], marks[1] + marks[2], 0)
    for x, colour, words in ((130, mine, t['yours']), (350, (6, 2, 0), t['card'])):
        s.rect(x, 22, 220, 170, light(colour))
        s.text(x + 110, 218, f'{words} {pair(t, colour)}', WHITE, bold=True, size=17)
    s.rect(130, 22, 440, 170, 'none', '#8b93a5', 2)
    s.rect(90, 322, 520, 10, '#7a5a3a')
    for x, value, name, key in zip((190, 350, 510), marks, t['lamps'], ('red', 'green', 'yellow'), strict=True):
        lamp(s, x - 32, 322, light(GLOW[key]) if value else '#7f8794')
        dial(s, x + 32, 294, value)
        s.text(x, 356, f'{name}: {value}', WHITE, bold=True)
    return s


def ant(t, num):
    s = Sheet(700, 480)
    p = s.plane(180, 252, 40, (-2, 7), (-5, 5), numbers=False, names=t['axes'])
    seen = set()
    for way in routes():
        for tail, tip in zip(way, way[1:], strict=False):
            if (tail, tip) not in seen:
                seen.add((tail, tip))
                k = TRIPS.index((tip[0] - tail[0], tip[1] - tail[1]))
                s.arrow(*p(*tail), *p(*tip), (BLUE, ORANGE, GREEN)[k], 3.2, head=13)
    for x, y in corners():
        s.dot(*p(x, y), INK, 4.5)
    for place, (dx, dy), at in (((4, 2), (-14, -8), 'end'), ((-1, 3), (-10, 0), 'end'), ((2, -4), (-12, 14), 'end'), ((3, 5), (12, 4), 'start'), ((6, -2), (12, 6), 'start'), ((1, -1), (14, 20), 'start')):
        x, y = p(*place)
        s.text(x + dx, y + dy, pair(t, place), at=at, size=15)
    x, y = p(0, 0)
    s.text(x - 12, y + 20, t['start'], at='end', bold=True, size=15)
    x, y = p(*add(*TRIPS))
    s.rect(x - 7, y - 7, 14, 14, WHITE, INK, 2)
    s.text(x + 16, y + 5, f'{t["sugar"]} {pair(t, (5, 1))}', at='start', bold=True)
    for i, (name, trip) in enumerate(zip('abc', TRIPS, strict=True)):
        s.arrow(545, 60 + 34 * i, 590, 60 + 34 * i, (BLUE, ORANGE, GREEN)[i], 3.2, head=13)
        s.text(602, 65 + 34 * i, f'{name} = {pair(t, trip)}', (BLUE, ORANGE, GREEN)[i], at='start', bold=True, size=15)
    return s


def pencil(t, num):
    s, k = Sheet(700, 300), 7
    s.rect(20, 34, 660, 22, SAND, GREY, 1)
    s.text(350, 24, t['wall'], size=15)
    for i, turn in enumerate((0, 30, 45, 60, 90)):
        x, long, wide = 32 + 134 * i, PENCIL * k, shadow(turn) * k
        foot = (x, 200)
        tip = (x + long * cos(radians(turn)), 200 - long * sin(radians(turn)))
        for px, py in ((foot, tip) if turn < 90 else (tip,)):
            s.line(px, py - 4, px, 60, GREY, 1.2, '4 5')
        s.line(*foot, *tip, ORANGE, 8)
        s.line(x, 60, x + max(wide, 5), 60, INK, 8)
        if 0 < turn < 90:
            s.line(x, 200, x + 44, 200, GREY, 1.2)
            s.path(f'M{x + 28} 200A28 28 0 0 0 {x + 28 * cos(radians(turn)):.1f} {200 - 28 * sin(radians(turn)):.1f}', stroke=GREY, width=1.5)
        s.text(x + 4, 224, f'{turn}°', at='start', bold=True)
        s.text(x + 4, 246, f'{num(round(shadow(turn), 1))} {t["cm"]}', at='start', size=15)
    for x in (120, 270, 420, 570):
        s.arrow(x, 292, x, 262, GOLD, 2.5)
    s.text(81, 86, t['shade'], size=15)
    s.text(81, 186, t['pencil'], '#a4560a', size=15)
    s.text(345, 284, t['light'], GOLD, size=15)
    return s


def answers(t, num):
    s = Sheet(700, 250)
    for i, (kind, name, lines) in enumerate(zip(t['kinds'], t['names'], t['lines'], strict=True)):
        x = 20 + 226 * i
        s.rect(x, 14, 208, 222, PALE, GREY, 1.2, 10)
        s.text(x + 104, 42, kind, (BLUE, ORANGE, GREY)[i], bold=True, size=17)
        s.text(x + 104, 170, name, size=15, bold=True)
        for j, line in enumerate(lines):
            s.text(x + 104, 196 + 22 * j, line, size=15)
    q = 9
    ox, oy = 78, 150
    here = (0, 0)
    for step, colour in [((2, 1), BLUE)] * 3 + [((1, 3), ORANGE)] * 2:
        there = add(here, step)
        s.arrow(ox + q * here[0], oy - q * here[1], ox + q * there[0], oy - q * there[1], colour, 2.5, head=8)
        here = there
    s.dot(ox + q * 8, oy - q * 9, INK, 4.5)
    s.rect(300, 64, 100, 78, light((6, 2, 0)), INK, 1.2)
    s.rect(526, 64, 100, 78, light((5, 0, 9)), INK, 1.2)
    s.line(526, 64, 626, 142, WHITE, 4)
    s.line(526, 142, 626, 64, WHITE, 4)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((play, ant, pencil, answers), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
