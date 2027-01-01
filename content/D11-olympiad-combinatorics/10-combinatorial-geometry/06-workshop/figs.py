"""The ten pictures of the workshop of D11 Chapter 10. Pins, bands, cuts and patches come from sums.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import cat, person
from sheet import GREY, INK, ORANGE, Sheet, both
from sums import BOARDS, CUTS, ELL, FIRST_PINS, FIVE, FOURS, KEEP, MOVED_PINS, SHOWN, SIX, SNAKE, SNAKE_LAMPS, TEETH, lattice, rooms
from wall import COPPER, IRON, LOOP, WALL, Wall, hull

TEXT = {
    'en': dict(
        touch=['five touched', 'four touched', 'three touched'], board='board {}', iron='iron', copper='copper', cut='a cut', none='no cut', patch='3 fields', fields=['3 inside', '2 inside', '1 inside', 'none inside'],
        puzzle=['puzzle 1', 'puzzle 2'], room='the room of puzzle 5', at='({}, {})', move=['neighbours: move one', 'not neighbours: inside'], lamps=['one lamp', 'three lamps', 'four lamps'],
        titles=['A cork board with squared paper, five pins and a rubber band lies on a table. Alice and Oliver stand beside it, and the cat sits on the rest of the squared paper',
                'Three boards with five numbered pins each. The rubber band touches five pins, four pins and three pins',
                'Five small boards, each with two iron pins drawn as squares and three copper pins drawn as circles',
                'A triangle on squared paper, three fields wide and two fields high. One crossing is inside and six are on the edge',
                'Left: six pins on squared paper. Right: a patch in the shape of an L',
                'The three boards again. One pin is taken away on each, and the band touches the other four. On the third board a dashed line runs through the two pins inside',
                'The five boards with a band round the iron pins and a band round the copper pins. On boards 1 and 3 a dashed cut runs between the bands. On boards 2 and 4 the bands cross, and on board 5 the iron band lies inside the copper band',
                'Four patches of four fields with three, two, one and no crossings inside, and a room with six corners and two teeth, with a lamp at the foot of each tooth',
                'Two patches with five pins. Left: two neighbouring pins at (3, 1) and (1, 3) with the crossing (2, 2) between them on the edge. Right: one pin has moved to (2, 2), and the crossing (1, 1) between (0, 0) and (2, 2) is inside',
                'Three rooms with twelve corners each. The one without dents has one lamp, the one like a snake three, and the boathouse four']),
    'vi': dict(
        touch=['chạm năm ghim', 'chạm bốn ghim', 'chạm ba ghim'], board='bảng {}', iron='sắt', copper='đồng', cut='có một nhát', none='không có', patch='3 ô', fields=['3 ở trong', '2 ở trong', '1 ở trong', '0 ở trong'],
        puzzle=['câu 1', 'câu 2'], room='căn phòng của câu 5', at='({}; {})', move=['cạnh nhau: dời một ghim', 'không cạnh nhau: ở trong'], lamps=['một đèn', 'ba đèn', 'bốn đèn'],
        titles=['Trên bàn có tấm bảng bần dán giấy kẻ ô, năm cái ghim và một sợi dây thun. Alice và Oliver đứng bên cạnh, còn con mèo ngồi lên chỗ giấy kẻ ô còn lại',
                'Ba tấm bảng, mỗi bảng có năm cái ghim đánh số. Dây thun chạm năm ghim, bốn ghim và ba ghim',
                'Năm tấm bảng nhỏ, mỗi bảng có hai ghim sắt vẽ hình vuông và ba ghim đồng vẽ hình tròn',
                'Một tam giác trên giấy kẻ ô, rộng ba ô và cao hai ô. Một giao điểm nằm bên trong, sáu giao điểm nằm ở mép',
                'Bên trái: sáu cái ghim trên giấy kẻ ô. Bên phải: một mảnh hình chữ L',
                'Lại ba tấm bảng ấy. Mỗi bảng đã nhổ đi một ghim, và dây thun chạm cả bốn ghim còn lại. Trên bảng thứ ba có một đường nét đứt đi qua hai ghim ở trong',
                'Năm tấm bảng, mỗi bảng có một sợi dây thun quanh ghim sắt và một sợi quanh ghim đồng. Ở bảng 1 và bảng 3 có nhát cưa nét đứt chạy giữa hai sợi dây. Ở bảng 2 và bảng 4 hai sợi dây cắt nhau, ở bảng 5 sợi quanh ghim sắt nằm trong sợi quanh ghim đồng',
                'Bốn mảnh rộng bốn ô với ba, hai, một và không giao điểm nào ở trong, và một căn phòng sáu góc có hai cái răng, mỗi chân răng có một ngọn đèn',
                'Hai mảnh vải có năm cái ghim. Bên trái: hai ghim cạnh nhau ở (3; 1) và (1; 3), giao điểm (2; 2) ở chính giữa nằm trên mép. Bên phải: một cái ghim đã dời về (2; 2), và giao điểm (1; 1) ở chính giữa (0; 0) và (2; 2) nằm bên trong',
                'Ba căn phòng, phòng nào cũng có mười hai góc. Phòng không có chỗ lõm có một ngọn đèn, phòng uốn như con rắn có ba, nhà thuyền có bốn']),
}
CLOTH, EDGE = '#cfe0ea', '#3d6f8c'


class Raised(Wall):
    """A wall with one more row of squares below and above, so that the names stay on the board."""

    def __call__(self, p):
        x, y = super().__call__(p)
        return x, y - self.u


def pins(w, places, r=6, gone=(), size=15, names=True):
    """Numbered pins. A pin that is taken away is a dashed ring."""
    for k, p in enumerate(places):
        x, y = w(p)
        if k in gone:
            w.s.ring(x, y, r, colour=GREY, width=2, dash='3 3')
        else:
            w.s.dot(x, y, INK, r)
        if names:
            low = p == min(places, key=lambda q: q[1]) or p[1] <= 1
            w.s.text(x + (0 if low else -13), y + (21 if low else -8), k + 1, INK, size=size, bold=True)


def band(w, places, colour=LOOP, width=3.5, fill='none', opacity=1):
    w.s.poly([w(p) for p in (hull(places) if len(places) > 2 else places)], fill=fill, stroke=colour, width=width, opacity=opacity)


def scene(t):
    s = Sheet(700, 330)
    s.rect(24, 268, 652, 14, '#d9b98c', GREY, 1.5, r=3)
    w = Wall(s, 78, 226, 34, cols=5, rows=5)
    band(w, FIVE[4], fill=CLOTH, opacity=.9)
    pins(w, FIVE[4], names=False)
    s.rect(342, 250, 120, 18, '#f6f3ea', GREY, 1.2, r=1)
    for k in range(1, 10):
        s.line(342 + 12 * k, 250, 342 + 12 * k, 268, '#c9c2b0', 1)
    s.add(cat(402, 250, 1))
    s.add(person('alice', 528, 268, 1.15, -1, 15))
    s.add(person('oliver', 624, 268, 1.15, -1, 0))
    s.line(64, 282, 64, 322, GREY, 8)
    s.line(636, 282, 636, 322, GREY, 8)
    return s


def trio(t, after=False):
    s = Sheet(700, 268 if not after else 238)
    for k, n in enumerate((5, 4, 3)):
        w = Raised(s, 38 + 232 * k, 210, 26, cols=6, rows=7)
        keep = [FIVE[n][i] for i in KEEP[n]] if after else FIVE[n]
        if after and n == 3:
            w.through(FIVE[3][3], FIVE[3][4], INK, 2, '7 5', box=(-.6, 6.6, -1.6, 6.6))
        band(w, keep, fill=CLOTH if after else 'none')
        pins(w, FIVE[n], gone=[i for i in range(5) if i not in KEEP[n]] if after else ())
        if not after:
            s.text(38 + 232 * k + 78, 258, t['touch'][k], size=16)
    return s


def boards(t, answers=False):
    s = Sheet(700, 392)
    for k, (iron, copper) in enumerate(BOARDS):
        x0, y0 = (34 + 228 * k, 146) if k < 3 else (34 + 228 * (k - 3), 344)
        w = Raised(s, x0, y0, 17.5, rows=7)
        if answers:
            band(w, [WALL[n] for n in copper], COPPER, 3, COPPER + '2e')
            band(w, [WALL[n] for n in iron], IRON, 4)
            if k + 1 in CUTS:
                w.through(*CUTS[k + 1], INK, 2.5, '8 5', box=(-.6, 9.6, -1.6, 6.6))
        w.nails(sorted(iron + copper), iron=iron, r=5.5, size=14, shift=dict(A=(-3, -11), B=(-6, 21), C=(5, -11), D=(-13, 1), E=(-13, -3), F=(0, 21), G=(13, 5)))
        words = t['board'].format(k + 1) + (': ' + t['cut' if k + 1 in CUTS else 'none'] if answers else '')
        s.text(x0 + 79, y0 + 33, words, size=16, bold=True)
    s.rect(512, 226, 12, 12, IRON, INK, 1)
    s.text(534, 238, t['iron'], at='start', size=16)
    s.dot(518, 262, COPPER, 6.5)
    s.text(534, 268, t['copper'], at='start', size=16)
    return s


def patch(w, p, r=5):
    """A patch with full dots for the crossings inside and rings for those on its edge."""
    w.s.poly([w(q) for q in p], fill=CLOTH, stroke=EDGE, width=2.5)
    inside, edge = lattice.nails(p)
    for q in inside:
        w.s.dot(*w(q), INK, r)
    for q in edge:
        w.s.dot(*w(q), '#ffffff', r)
        w.s.ring(*w(q), r, colour=INK, width=2, dash='')


def example(t):
    s = Sheet(700, 250)
    w = Wall(s, 246, 196, 52, cols=4, rows=3)
    patch(w, SHOWN, 7)
    s.text(510, 110, t['patch'], EDGE, 'start', 18, bold=True)
    return s


def puzzles(t):
    s = Sheet(700, 316)
    w = Wall(s, 76, 250, 34, cols=6, rows=6)
    for p in SIX:
        s.dot(*w(p), INK, 6.5)
    s.text(178, 304, t['puzzle'][0], size=16, bold=True)
    w = Wall(s, 420, 250, 34, cols=5, rows=5)
    s.poly([w(q) for q in ELL], fill=CLOTH, stroke=EDGE, width=2.5)
    s.text(505, 304, t['puzzle'][1], size=16, bold=True)
    return s


def lamp(s, x, y, r=7):
    for a, b in ((0, 1), (1, 0), (.7, .7), (.7, -.7)):
        s.line(x - 1.9 * r * a, y - 1.9 * r * b, x + 1.9 * r * a, y + 1.9 * r * b, ORANGE, 2)
    s.dot(x, y, '#ffd34d', r)
    s.ring(x, y, r, colour=INK, width=1.5, dash='')


def room(s, x0, y0, unit, corners, lamps, teeth=()):
    at = [(x0 + x * unit, y0 - y * unit) for x, y in corners]
    s.poly(at, fill='#fff1bd')
    for tooth in teeth:
        s.poly([at[k - 1] for k in tooth], fill='#ffcf66')
    s.poly(at, fill='none', stroke='#3b3935', width=4)
    for k in lamps:
        lamp(s, *at[k - 1])


def fours(t):
    s = Sheet(700, 372)
    for k, p in enumerate(FOURS):
        x0, y0 = 46 + 212 * (k % 2), 116 + 176 * (k // 2)
        patch(Wall(s, x0, y0, 32, cols=4, rows=2), p)
        s.text(x0 + 64, y0 + 47, t['fields'][k], size=16)
    room(s, 462, 292, 34, TEETH, (1, 4), ((1, 5, 6), (2, 3, 4)))
    s.text(564, 339, t['room'], size=16)
    return s


def moved(t):
    s = Sheet(700, 292)
    for k, (p, pair, mid) in enumerate(((FIRST_PINS, ((3, 1), (1, 3)), (2, 2)), (MOVED_PINS, ((0, 0), (2, 2)), (1, 1)))):
        def w(q, x0=100 + 330 * k):
            return x0 + 56 * q[0], 218 - 56 * q[1]
        s.rect(w((0, 0))[0] - 62, 14, 292, 242, '#f5f0e6', GREY, 1.2, r=4)
        for i in range(4):
            s.line(*w((i, -.4)), *w((i, 3.4)), '#dcd5c4', 1)
            s.line(*w((-.4, i)), *w((3.4, i)), '#dcd5c4', 1)
        s.poly([w(q) for q in p], fill=CLOTH, stroke=LOOP, width=3.5)
        s.line(*w(pair[0]), *w(pair[1]), INK, 2.5, '7 5')
        if k:
            s.ring(*w((3, 1)), 7, colour=GREY, width=2, dash='3 3')
            s.arrow(w((3, 1))[0] - 8, w((3, 1))[1] - 8, w((2, 2))[0] + 10, w((2, 2))[1] + 10, GREY, 2)
        for q in p:
            s.dot(*w(q), ORANGE if q in pair else INK, 7)
        s.dot(*w(mid), '#ffffff', 6)
        s.ring(*w(mid), 6, colour=INK, width=2.5, dash='')
        for q, (dx, dy) in {(0, 0): (-26, 6), (1, 0): (0, 24), (3, 1): (28, 5), (2, 2): (28, -6), (1, 3): (0, -14), (0, 1): (-26, 6), (1, 1): (-16, -11)}.items():
            if q in p or q == mid:
                s.text(w(q)[0] + dx, w(q)[1] + dy, t['at'].format(*q), INK, size=15, bold=q in pair)
        s.text(184 + 330 * k, 281, t['move'][k], size=16)
    return s


def three(t):
    s = Sheet(700, 222)
    x = 24
    for k, (corners, lamps) in enumerate(((rooms.ROUND, (1,)), (SNAKE, SNAKE_LAMPS), (rooms.COMB, rooms.COMB_LAMPS))):
        wide, low = max(p[0] for p in corners), min(p[0] for p in corners)
        room(s, x - 16 * low, 162, 16, corners, lamps)
        s.text(x + 8 * (wide - low), 208, t['lamps'][k], size=16, bold=True)
        x += 16 * (wide - low) + 46
    return s


def draw(lang, t, num):
    pictures = (scene(t), trio(t), boards(t), example(t), puzzles(t), trio(t, True), boards(t, True), fours(t), moved(t), three(t))
    for k, s in enumerate(pictures):
        s.save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
