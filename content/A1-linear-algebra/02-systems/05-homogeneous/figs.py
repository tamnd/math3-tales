"""The eight pictures of A1 2.5, drawn from the loads of the floating beam."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BEAM, BURN, FIRST, SECOND, STILL, stairs, times, walk

PIVOT, GREEN, PURPLE = (BLUE, .45), '#6f9a52', '#9670b5'
ATOMS = {'C': ('#4a4f57', 15), 'H': ('#ffffff', 10), 'O': ('#c0503c', 14)}
TEXT = {
    'en': dict(
        weight='weight: +1', balloon='balloon: −1', tips='tips and sinks', sinks='level, sinks', still='stays still', free='free', pivot='pivot',
        left='left hook', right='right hook', back='middle, back', start='start = end', tip='for tipping', sink='for sinking', alice='Alice', oliver='Oliver', minus='minus', gone='no hat',
        x='price of an apple cake', y='price of a pear cake', zero='box for 0 coins', ten='box for 10 coins', shift='(5, 5)', slide='(1, −1)',
        gas='methane', air='pairs of oxygen', smoke='carbon dioxide', water='waters', count=['C', 'H', 'O'],
        road=[('Ax = 0', 'x = 0 is a solution'), ('r < n', 'there are others'), ('n − r of them', 'special solutions'),
              ('Sums, multiples', 'give all of them'), ('One solution p', 'of Ax = b'), ('x = p + h', 'all solutions')],
        titles=['A long beam under a balloon with three hooks, between the professor and Oliver, above the lettuces',
                'Three beams: one weight tips it, two weights sink it, two weights and two balloons leave it still',
                'Elimination turns the rows 1 −1 0 and 1 1 1 into 1 −1 0 and 0 2 1; the third column has no pivot',
                'A closed walk of four arrows in the plane: up right, up left, and two steps down',
                'The load of Alice minus the load of Oliver: the hat is gone, and two weights at each end and four balloons remain',
                'Two parallel lines: x + y = 0 through nought and x + y = 10, moved by the arrow (5, 5)',
                'Molecules before and after the flame: 1 carbon, 4 hydrogen and 4 oxygen atoms on each side',
                'Six boxes from Ax = 0 to x = p + h']),
    'vi': dict(
        weight='quả cân: +1', balloon='bóng bay: −1', tips='nghiêng và chìm', sinks='nằm ngang, chìm', still='đứng yên', free='tự do', pivot='phần tử trụ',
        left='móc trái', right='móc phải', back='móc giữa, lùi', start='chỗ đi cũng là chỗ về', tip='độ nghiêng', sink='độ chìm', alice='Alice', oliver='Oliver', minus='trừ', gone='không còn mũ',
        x='giá bánh táo', y='giá bánh lê', zero='hộp giá 0 đồng', ten='hộp giá 10 đồng', shift='(5; 5)', slide='(1; −1)',
        gas='methane', air='cặp oxygen', smoke='carbon dioxide', water='phân tử nước', count=['C', 'H', 'O'],
        road=[('Ax = 0', 'x = 0 là nghiệm'), ('r < n', 'còn nghiệm khác'), ('Có n − r', 'nghiệm đặc biệt'),
              ('Tổng và bội', 'cho mọi nghiệm'), ('Một nghiệm p', 'của Ax = b'), ('x = p + h', 'mọi nghiệm')],
        titles=['Chiếc đòn dài dưới quả bóng, có ba cái móc, giữa giáo sư và Oliver, phía trên luống xà lách',
                'Ba chiếc đòn: một quả cân làm nghiêng, hai quả cân làm chìm, hai quả cân với hai quả bóng thì đứng yên',
                'Phép khử biến các hàng 1 −1 0 và 1 1 1 thành 1 −1 0 và 0 2 1; cột thứ ba không có phần tử trụ',
                'Một vòng khép kín gồm bốn mũi tên: lên phải, lên trái, rồi hai bước xuống',
                'Cách treo của Alice trừ cách treo của Oliver: cái mũ biến mất, còn hai quả cân mỗi đầu và bốn quả bóng',
                'Hai đường thẳng song song: x + y = 0 qua gốc và x + y = 10, dời theo mũi tên (5; 5)',
                'Các phân tử trước và sau ngọn lửa: mỗi bên 1 carbon, 4 hydrogen và 4 oxygen',
                'Sáu ô từ Ax = 0 đến x = p + h']),
}


def balloon(s, x, y, r=11, colour=ORANGE, foot=None):
    """A balloon with its centre at (x, y) and its string down to foot."""
    s.line(x, y + r, *(foot or (x, y + r + 20)), GREY, 1.2)
    s.ring(x, y, r, r * 1.15, INK, 1.2, '')
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.15}" fill="{colour}" fill-opacity=".75" stroke="{INK}" stroke-width="1.2"/>')


def weight(s, x, y):
    """A small iron weight whose ring is at (x, y)."""
    s.ring(x, y + 4, 4, 4, INK, 1.8, '')
    s.path(f'M{x - 7} {y + 8}h14l4 18h-22z', '#5d6570', INK, 1.2)


def hat(s, x, y):
    s.line(x, y - 12, x, y, INK, 1.2)
    s.path(f'M{x - 15} {y + 22}v-22h30v22z', '#3b3f46', INK, 1.2)
    s.rect(x - 24, y + 21, 48, 5, '#3b3f46', INK, 1.2, r=2)


def beam(s, cx, cy, load, half=80, slope=0, hatted=False):
    """The floating beam. A positive number is weights below a hook, a negative one is balloons above it."""
    s.line(cx - half, cy + slope, cx + half, cy - slope, '#9a6b3c', 7)
    balloon(s, cx, cy - 66, 22, PALE, (cx, cy))
    for x, y, count in ((cx - half + 6, cy + slope, load[0]), (cx + half - 6, cy - slope, load[1]), (cx, cy, load[2])):
        for k in range(abs(count)):
            off = k - (abs(count) - 1) / 2
            if count > 0:
                s.line(x, y, x + off * 25, y + 14, INK, 1.2)
                weight(s, x + off * 25, y + 14)
            elif x == cx:
                side = -1 if k % 2 else 1
                balloon(s, cx + side * (36 + 0 * k), cy - 34 - 27 * (k // 2), 10, ORANGE, (cx, cy))
            else:
                balloon(s, x + off * 25, y - 38, 10, ORANGE, (x, y))
    if hatted:
        hat(s, cx - half + 6, cy + slope + 14)


def garden(t, num):
    s = Sheet(700, 300)
    s.add(person('abel', 80, 262), person('oliver', 625, 262, look=-1))
    s.line(20, 262, 680, 262, GREY, 1.5)
    for x in range(180, 551, 46):
        for turn in (-1, 0, 1):
            s.add(f'<ellipse cx="{x + turn * 9}" cy="{252 - (turn == 0) * 5}" rx="10" ry="13" fill="{GREEN}" fill-opacity=".7" stroke="{INK}" stroke-width="1"/>')
    s.line(190, 150, 510, 150, '#9a6b3c', 9)
    balloon(s, 350, 62, 34, PALE, (350, 150))
    for x, word in ((200, 'x'), (350, 'z'), (500, 'y')):
        s.path(f'M{x} 154v12a7 7 0 1 0 7 7', stroke=INK, width=2.5)
        s.text(x, 212, word, size=20, italic=True, bold=True)
    weight(s, 420, 34)
    s.text(444, 56, t['weight'], at='start', size=15)
    balloon(s, 420, 88, 11, ORANGE, (420, 116))
    s.text(444, 94, t['balloon'], at='start', size=15)
    return s


def trials(t, num):
    s = Sheet(700, 270)
    for cx, load, word in ((118, (1, 0, 0), t['tips']), (350, (1, 1, 0), t['sinks']), (582, STILL, t['still'])):
        tip, sink = times(BEAM, load)
        beam(s, cx, 120, load, slope=18 * tip)
        if sink:
            s.arrow(cx, 134, cx, 134 + 26 * sink ** .5, ORANGE, 3)
        s.text(cx, 222, f"({'; '.join(num(v) for v in load)})" if ';' in t['shift'] else f"({', '.join(num(v) for v in load)})", size=17)
        s.text(cx, 248, word, bold=True)
    return s


def staircase(t, num):
    s = Sheet(700, 180)
    done, places = stairs(BEAM)
    for x0, rows, fill in ((90, BEAM, {}), (370, done, {(i, j): PIVOT for i, j in enumerate(places)})):
        if fill:
            s.rect(x0 + 2 * 54 - 3, 24, 56, 92, PURPLE, PURPLE, 2, r=6, opacity=.12)
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                s.cell(x0 + j * 54, 30 + i * 42, 50, 38, num(int(v)), *fill.get((i, j), (SAND, 1)))
        for side, turn in ((x0 - 8, 6), (x0 + 3 * 54 + 4, -6)):
            s.path(f'M{side + turn} 22H{side}V118H{side + turn}', stroke=INK, width=2)
    s.arrow(280, 70, 340, 70, INK, 2.5)
    for j, letter in enumerate('xyz'):
        s.text(115 + j * 54, 146, letter, italic=True)
        s.text(395 + j * 54, 146, letter, italic=True)
    s.text(395 + 108, 168, t['free'], bold=True, size=15)
    s.rect(566, 40, 18, 18, PIVOT[0], opacity=PIVOT[1], r=3)
    s.text(592, 55, t['pivot'], at='start', size=14)
    return s


def closed(t, num):
    s = Sheet(700, 380)
    p = s.plane(290, 320, 115, (-1, 2), (0, 2), names=(t['tip'], t['sink']))
    spots = walk(BEAM, STILL)
    for k, colour in enumerate((BLUE, GREEN, ORANGE, ORANGE)):
        s.arrow(*p(*spots[k]), *p(*spots[k + 1]), colour, 4, head=14)
    s.dot(*p(0, 0), INK, 7)
    s.text(p(0, 0)[0] - 14, p(0, 0)[1] - 12, t['start'], at='end', bold=True, size=15)
    s.text(p(.68, 0)[0], p(0, .5)[1], t['left'], colour=BLUE, at='start', bold=True)
    s.text(p(.62, 0)[0], p(0, 1.5)[1], t['right'], colour=GREEN, at='start', bold=True)
    s.text(p(-.08, 0)[0], p(0, 1.45)[1], t['back'], colour=ORANGE, at='end', bold=True)
    s.text(p(-.08, 0)[0], p(0, .5)[1], t['back'], colour=ORANGE, at='end', bold=True)
    return s


def difference(t, num):
    s = Sheet(700, 270)
    rest = tuple(b - a for a, b in zip(FIRST, SECOND, strict=True))
    for cx, load, hatted, word in ((112, SECOND, True, t['alice']), (350, FIRST, True, t['oliver']), (588, rest, False, t['gone'])):
        beam(s, cx, 130, load, half=76, hatted=hatted)
        s.text(cx, 238, word, bold=True)
    s.text(231, 136, '−', size=34, bold=True)
    s.text(469, 136, '=', size=34, bold=True)
    return s


def shifted(t, num):
    s = Sheet(700, 480)
    p = s.plane(240, 322, 23, (-6, 12), (-6, 12), names=(t['x'], t['y']), step=2)
    s.line(*p(-6, 6), *p(6, -6), GREEN, 3)
    s.line(*p(-2, 12), *p(12, -2), BLUE, 3)
    for x in (-4, 0, 4):
        s.arrow(*p(x, -x), *p(x + 5, 5 - x), ORANGE, 3 if x == 0 else 1.5, '' if x == 0 else '5 5')
    s.arrow(*p(0, 0), *p(1, -1), INK, 3, head=9)
    s.dot(*p(0, 0), INK, 5)
    s.dot(*p(5, 5), BLUE, 6)
    s.text(p(5, 0)[0] + 12, p(0, 5)[1] - 6, t['shift'], at='start', bold=True)
    s.text(p(2.4, 0)[0], p(0, -1.9)[1], t['slide'], at='start', size=15)
    s.text(p(6, 0)[0] + 10, p(0, -5.6)[1], t['zero'], colour='#4c7434', at='start', bold=True)
    s.text(p(9, 0)[0] + 14, p(0, 1.6)[1], t['ten'], colour=BLUE, at='start', bold=True)
    return s


def flame(t, num):
    s = Sheet(700, 290)

    def atom(x, y, kind):
        colour, r = ATOMS[kind]
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{colour}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(x, y + 5, kind, colour=INK if kind == 'H' else '#fff', size=14 if kind != 'H' else 12, bold=True)

    def molecule(x, y, kind):
        shapes = {'gas': [(-19, -15, 'H'), (19, -15, 'H'), (-19, 15, 'H'), (19, 15, 'H'), (0, 0, 'C')], 'air': [(-12, 0, 'O'), (12, 0, 'O')],
                  'smoke': [(-25, 0, 'O'), (25, 0, 'O'), (0, 0, 'C')], 'water': [(-16, 12, 'H'), (16, 12, 'H'), (0, 0, 'O')]}
        for dx, dy, what in shapes[kind]:
            atom(x + dx, y + dy, what)

    a, b, c, d = BURN
    for x, count, kind in ((90, a, 'gas'), (240, b, 'air'), (460, c, 'smoke'), (610, d, 'water')):
        for k in range(count):
            molecule(x, 80 + (k - (count - 1) / 2) * 60, kind)
        s.text(x, 160, f'{count} {t[kind]}', bold=True, size=15)
    s.text(165, 87, '+', size=26, bold=True)
    s.text(537, 87, '+', size=26, bold=True)
    s.arrow(310, 80, 385, 80, ORANGE, 4, head=14)
    for x, counts in ((165, (a, 4 * a, 2 * b)), (535, (c, 2 * d, 2 * c + d))):
        for k, (kind, count) in enumerate(zip('CHO', counts, strict=True)):
            s.cell(x - 105 + 72 * k, 200, 66, 40, f'{kind}: {count}', SAND, 1)
    s.text(350, 228, '=', size=30, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


PICTURES = [garden, trials, staircase, closed, difference, shifted, flame, way]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
