"""The five pictures of the workshop of F1 Chapter 3: the matchstick bridge, two rooms of glasses, the fold, the deck without two corners, the last plank."""
import runpy
from itertools import combinations
from pathlib import Path

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both

B = runpy.run_path(str(Path(__file__).resolve().parent.parent/'bridge.py'))
cliff, grass, ponver, PLANK, EDGE, STONE, DARK = (B[k] for k in ('cliff', 'grass', 'ponver', 'PLANK', 'EDGE', 'STONE', 'DARK'))

# The same layout as in play.js: middle, top, width, and the legs to the pieces below.
PIECES = {1: (400, 356, 140, {}), 2: (240, 356, 140, {}), 3: (80, 356, 140, {}), 4: (560, 356, 140, {}),
          5: (235, 274, 150, {1: (298, 345), 2: (215, 215)}), 6: (400, 274, 150, {1: (415, 415), 2: (337, 298)}), 7: (560, 274, 150, {1: (497, 458), 4: (575, 575)}),
          8: (230, 208, 330, {3: (82, 82), 5: (235, 235), 6: (372, 372)}), 9: (335, 142, 130, {8: (350, 350)}), 10: (205, 76, 230, {8: (140, 140), 9: (292, 292)}),
          11: (370, 10, 480, {7: (560, 560), 9: (372, 372), 10: (200, 200)})}

TEXT = {
    'en': dict(
        flags=['even, odd', 'arithmetic', 'no third sort', 'lowest terms', 'odd · odd is odd', 'never both', 'not both even', 'n² even, so n even', 'p is even', 'q is even', '√2 is not a fraction'],
        rooms=['0 or 2 upside down', '1 or 3 upside down'], start='start', goal='goal', wall='no move goes across', fold='the fold', before='before', after='after',
        plank='THIS BRIDGE HOLDS', box='ALL THE SPOONS', boxes=['BOOKS', 'LAMPS'],
        titles=['The matchstick bridge: eleven numbered pieces with flags, four pebbles below and seven matches above, and the posts that show what lies on what',
                'Two rooms with four positions of three glasses each. In a room each position is joined with every other one. A wall stands between the rooms',
                'A right triangle with sides 70, 70 and 99 is folded. A small triangle with sides 29, 29 and 41 stays uncovered',
                'A deck with eight rows of eight squares. Two opposite corners are missing, and a plank covers two squares',
                'Oliver lays the last plank between the bridge and the rock. Behind him stand Alice, Professor Abel and Ponver, the cat is at the front end of the plank, and before them is a house with open windows and boxes on the grass']),
    'vi': dict(
        flags=['chẵn, lẻ', 'số học', 'chỉ hai loại', 'tối giản', 'lẻ nhân lẻ ra lẻ', 'lẻ thì không chẵn', 'không cùng chẵn', 'n² chẵn thì n chẵn', 'p chẵn', 'q chẵn', '√2 không phải là phân số'],
        rooms=['0 hoặc 2 chiếc úp', '1 hoặc 3 chiếc úp'], start='lúc đầu', goal='lúc cuối', wall='không lượt nào đi qua', fold='nếp gấp', before='trước', after='sau',
        plank='CẦU NÀY VỮNG', box='TẤT CẢ THÌA', boxes=['SÁCH', 'ĐÈN'],
        titles=['Cây cầu bằng que diêm: mười một mảnh có đánh số và cắm cờ, bên dưới bốn viên sỏi, bên trên bảy que diêm, và những chân đỡ cho biết mảnh nào nằm trên mảnh nào',
                'Hai phòng, mỗi phòng có bốn cách đặt ba chiếc cốc. Trong một phòng, cách nào cũng nối với mọi cách khác. Giữa hai phòng là bức tường',
                'Một tam giác vuông có ba cạnh 70, 70 và 99 được gấp lại. Một tam giác nhỏ có ba cạnh 29, 29 và 41 không bị che',
                'Mặt sàn có tám hàng, mỗi hàng tám ô. Hai ô góc đối diện bị mất, và một tấm ván che hai ô',
                'Oliver đặt tấm ván cuối cùng giữa cây cầu và bờ đá. Phía sau cậu là Alice, giáo sư Abel và bác Ponver, con mèo ở đầu trước của tấm ván, phía trước là ngôi nhà mở toang cửa sổ và những chiếc hộp trên cỏ']),
}


def matches(s, t, num):
    def high(k):
        return 56 if k < 5 else 54 if k < 8 else 36
    for k, (_x, y, _w, legs) in PIECES.items():
        for j, (a, b) in legs.items():
            s.line(a+30, y+high(k), b+30, PIECES[j][1], EDGE, 6)
    for k, (x, y, w, _) in PIECES.items():
        fill, stroke = (STONE, DARK) if k < 5 else (PLANK, EDGE)
        s.rect(x+30-w/2, y, w, high(k), fill, stroke, 2.5, r=26 if k < 5 else 5)
        if k < 8:
            s.text(x+30, y+23, str(k), bold=True, size=20)
            s.text(x+30, y+44, t['flags'][k-1], bold=True, size=16)
        else:
            s.text(x+30, y+25, f'{k}: {t["flags"][k-1]}', bold=True, size=18)


def glass(s, x, y, down):
    """A tumbler with its middle at (x, y): the open rim is wider than the thick foot."""
    d = -1 if down else 1
    s.poly([(x-11, y-13*d), (x+11, y-13*d), (x+7, y+13*d), (x-7, y+13*d)], '#f0a36b' if down else '#e4eef7', INK, 2)
    s.line(x-7, y+12*d, x+7, y+12*d, INK, 5)


def rooms(s, t, num):
    places = [(100, 105), (250, 105), (100, 235), (250, 235)]
    kinds = [['uuu', 'ddu', 'dud', 'udd'], ['duu', 'udu', 'uud', 'ddd']]
    for side, names in enumerate(kinds):
        dx = 350*side
        s.rect(15+dx, 50, 320, 245, '#f7f3ea', DARK, 2, r=12)
        s.text(175+dx, 36, t['rooms'][side], bold=True, size=18)
        for (x1, y1), (x2, y2) in combinations(places, 2):
            s.line(x1+dx, y1, x2+dx, y2, BLUE, 3)
        for (x, y), name in zip(places, names, strict=True):
            hot = name in ('uuu', 'ddd')
            s.rect(x+dx-52, y-25, 104, 50, '#fff', ORANGE if hot else GREY, 4 if hot else 2, r=8)
            for i, g in enumerate(name):
                glass(s, x+dx-32+32*i, y, g == 'd')
            if hot:
                s.text(x+dx, y-32 if name == 'uuu' else y+44, t['start'] if name == 'uuu' else t['goal'], bold=True, size=16, colour=ORANGE)
    s.line(350, 14, 350, 300, INK, 7)
    s.text(350, 326, t['wall'], bold=True)


def fold(s, t, num):
    k = 3.1

    def at(x0, x, y):
        return x0+k*x, 190-k*y
    left, right = 24, 368
    a, b, c, d, e = (at(left, *p) for p in ((0, 0), (99, 0), (49.5, 49.5), (70, 0), (70, 29)))
    s.poly([a, b, c], PLANK, EDGE, 3)
    s.line(*a, *e, ORANGE, 3, '8 6')
    s.path(f'M{c[0]+12:.1f} {c[1]+4:.1f} Q{e[0]+46:.1f} {e[1]-14:.1f} {d[0]+7:.1f} {d[1]-12:.1f}', stroke=BLUE, width=3)
    s.poly([(d[0]+3, d[1]-3), (d[0]+3, d[1]-17), (d[0]+15, d[1]-10)], BLUE, BLUE, 1)
    s.text(at(left, 25, 25)[0]-18, at(left, 25, 25)[1]-6, num(70, 0), bold=True, size=18)
    s.text(at(left, 80, 20)[0]+16, at(left, 80, 20)[1]-14, num(70, 0), bold=True, size=18)
    s.text((a[0]+b[0])/2, 214, num(99, 0), bold=True, size=18)
    s.text(at(left, 45, 0)[0], 178, t['fold'], size=15, colour=ORANGE, bold=True)
    s.text((a[0]+b[0])/2, 246, t['before'], italic=True)
    a, b, d, e = (at(right, *p) for p in ((0, 0), (99, 0), (70, 0), (70, 29)))
    s.poly([a, d, e], '#cdb486', EDGE, 3)
    s.poly([d, b, e], '#fbe0cc', ORANGE, 4)
    s.poly([(d[0], d[1]), (d[0]+13, d[1]), (d[0]+13, d[1]-13), (d[0], d[1]-13)], 'none', INK, 1.5)
    s.text((a[0]+d[0])/2, 214, num(70, 0), bold=True, size=18)
    s.text((d[0]+b[0])/2, 214, num(29, 0), bold=True, size=18)
    s.text(d[0]-17, (d[1]+e[1])/2+14, num(29, 0), bold=True, size=18)
    s.text((e[0]+b[0])/2+18, (e[1]+b[1])/2-8, num(41, 0), bold=True, size=18)
    s.text((a[0]+b[0])/2, 246, t['after'], italic=True)


def deck(s, t, num):
    x, y, c = 214, 14, 34
    for i in range(8):
        for j in range(8):
            if (i, j) in ((0, 0), (7, 7)):
                s.rect(x+c*j, y+c*i, c, c, '#fff', GREY, 1.5)
                s.line(x+c*j+9, y+c*i+9, x+c*j+c-9, y+c*i+c-9, GREY, 2)
                s.line(x+c*j+c-9, y+c*i+9, x+c*j+9, y+c*i+c-9, GREY, 2)
            else:
                s.rect(x+c*j, y+c*i, c, c, '#f3e7cf', EDGE, 1.5)
    s.rect(x+3*c+4, y+4*c+5, 2*c-8, c-10, '#dfe9f5', BLUE, 3, r=4)


def last(s, t, num):
    ground = 208
    cliff(s, 330, ground, 370, 112, -1)
    grass(s, 346, 700, ground-2)
    s.rect(0, ground, 214, 12, PLANK, EDGE, 2)
    for x in (30, 100, 170):
        s.rect(x-6, ground+12, 12, 100, PLANK, EDGE, 2)
    s.add(ponver(36, ground, .92, 1, -40)+person('abel', 98, ground, .92, 1, -74)+person('alice', 150, ground, .82, 1, -50))
    s.add(cat(346, ground-27, .6, look=1))
    s.add(person('oliver', 196, ground, .82, 1, -30))
    s.add(f'<g transform="rotate(-5 206 {ground})"><rect x="206" y="{ground-16}" width="162" height="22" rx="4" fill="#dfe9f5" stroke="{BLUE}" stroke-width="3"/>'
          f'<text x="287" y="{ground}" text-anchor="middle" font-size="14" font-weight="bold" fill="{INK}">{t["plank"]}</text></g>')
    s.rect(500, 84, 180, ground-84, '#f1e3cd', EDGE, 2.5)
    s.poly([(484, 86), (590, 24), (696, 86)], '#b5654a', '#7d4030', 2.5)
    for x in (516, 636):
        s.rect(x, 108, 28, 40, '#3a3f4a', EDGE, 2)
        s.poly([(x, 108), (x-13, 102), (x-13, 142), (x, 148)], '#9fbfd8', EDGE, 2)
        s.poly([(x+28, 108), (x+41, 102), (x+41, 142), (x+28, 148)], '#9fbfd8', EDGE, 2)
    s.rect(572, 130, 38, ground-130, '#3a3f4a', EDGE, 2)
    for x, w, h, words in ((447, 142, 42, t['box']), (556, 66, 30, t['boxes'][0]), (636, 66, 30, t['boxes'][1])):
        s.rect(x-w/2, ground-h, w, h, '#dcb98a', EDGE, 2.5)
        s.line(x-w/2, ground-h+9, x+w/2, ground-h+9, EDGE, 1.5)
        s.text(x, ground-h/2+10, words, bold=True, size=14)


PICTURES = [(matches, 422), (rooms, 340), (fold, 256), (deck, 300), (last, 320)]


def draw(lang, t, num):
    for n, (picture, high) in enumerate(PICTURES):
        s = Sheet(700, high)
        picture(s, t, num)
        s.save(f'{n+1:02d}', lang, t['titles'][n])


both(draw, TEXT)
