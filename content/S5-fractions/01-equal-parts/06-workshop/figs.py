"""The pictures of the workshop of S5 Chapter 1. The cuts and the numbers come from sums.py."""
import sys
from pathlib import Path

from cakes import BRASS, DARK, INK, OAK, OAK_TOP, RUST, cake, cloth, corner, counter, shop, strip, tag
from cakes import _piece as piece
from sheet import Sheet, both
from sums import BLUE, CAKE, CAKES, ELEPHANTS, FOLDS, GAME, GRID, LETTERS, MICE, PIECE, TABLES, TAGS, WEIGHS, YELLOW, area, cut

sys.path.append(str(Path(__file__).parents[1]))
from doorway import button, elephant, from_above, mouse, who

TEXT = {
    'en': dict(half='Half a cake lies on the counter. Oliver and Alice stand on its two sides, and Professor Abel sits at his table with a cup of tea', play='The oblong cake from above with the letters A to H on its edge and a slanting cut from A to E',
               game='Two pieces of a strip lie on each other. They begin at the same place, and the yellow one is longer. Alice and Oliver stand beside them', strips='Six strips of the same length with folds, and beside each strip an empty tag', which='Four square cakes from above, A to D. Each one is cut once: along the slanting line between two corners, straight, in steps, and slanting a little',
               wiped='Two cakes on trays. One has eight places and five pieces, and its tag has no number above. The other has five places and three pieces, and its tag has no number below', tray='A long tray. At its left end lies one short piece of cake, and the rest is empty', tables='Three tables with a long cake on each. Two children stand at table A, three at table B, and five at table C',
               cover='Three cakes on squared paper, each half hidden under a cloth. Cake A shows 3 squares and has the tag 1/4, cake B shows 4 squares and has the tag 1/3, cake C shows 5 squares and has the tag 1/2', buttons='Three yellow and five blue buttons, and the tags A with 3/5, B with 3/8 and C with 5/8',
               animals='A drawing on the wall shows a pair of scales with one elephant against four mice. Beside it stand two elephants and four mice, and in front stand three plates', door='A cake in five pieces reaches from nail 0 to nail 1. Oliver holds up one more piece of the same size'),
    'vi': dict(half='Nửa chiếc bánh nằm trên quầy. Oliver và Alice đứng hai bên, ông Abel ngồi ở bàn với tách trà', play='Chiếc bánh chữ nhật nhìn từ trên xuống, quanh mép có các chữ từ A đến H, đường cắt chéo đi từ A đến E',
               game='Hai miếng của một dải giấy đặt chồng lên nhau, cùng bắt đầu ở một chỗ. Miếng vàng dài hơn. Alice và Oliver đứng hai bên', strips='Sáu dải giấy dài bằng nhau, có các nếp gấp. Cạnh mỗi dải có một tấm thẻ trống', which='Bốn chiếc bánh vuông nhìn từ trên xuống, từ A đến D. Mỗi chiếc bị cắt một lần: theo đường chéo, cắt thẳng, cắt bậc thang, và cắt hơi xiên',
               wiped='Hai chiếc bánh trên khay. Một chiếc có tám chỗ và còn năm miếng, thẻ thiếu số ở trên. Chiếc kia có năm chỗ và còn ba miếng, thẻ thiếu số ở dưới', tray='Một chiếc khay dài. Ở đầu bên trái có một miếng bánh ngắn, chỗ còn lại để trống', tables='Ba chiếc bàn, mỗi bàn có một chiếc bánh dài. Bàn A có hai bạn, bàn B có ba bạn, bàn C có năm bạn',
               cover='Ba chiếc bánh trên giấy kẻ ô, mỗi chiếc bị khăn che một phần. Bánh A hở ra 3 ô, có thẻ 1/4. Bánh B hở ra 4 ô, có thẻ 1/3. Bánh C hở ra 5 ô, có thẻ 1/2', buttons='Ba chiếc cúc vàng, năm chiếc cúc xanh dương, và các thẻ: A ghi 3/5, B ghi 3/8, C ghi 5/8',
               animals='Bức vẽ treo tường có chiếc cân hai đĩa, một con voi cân với bốn con chuột. Bên cạnh có hai con voi và bốn con chuột, phía trước có ba chiếc đĩa', door='Chiếc bánh gồm năm miếng nằm từ đinh 0 đến đinh 1. Oliver giơ lên một miếng nữa, cũng dài như thế'),
}
YELLOW_PAPER, WHITE_PAPER = '#f2c230', '#fffdf4'
COATS = ['#55753a', '#a8492e', '#7c5aa6', '#3f6f9f', '#8a3f5f']
HAIRS = ['#5a4632', '#c9a25a', '#26211f', '#b5622d', '#6b3f22']


def plate(s, x, y, rx, ry):
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{INK}" stroke-width="2.6"/><ellipse cx="{x}" cy="{y - 2}" rx="{rx * .68:.1f}" ry="{ry * .62:.1f}" fill="none" stroke="#9fb0b8" stroke-width="2"/>')


def draw(lang, t, num):
    # 1 half a cake and three who want it
    s = Sheet(700, 380)
    shop(s, ground=270, rail=True, lamp=True)
    corner(s, 604, 276, .86, sardine=False, look=-1)
    s.rect(0, 226, 520, 22, OAK_TOP, DARK, 2.4)
    s.rect(0, 248, 520, 92, OAK, DARK, 2)
    cake(s, 60, 226, 400, 2, here=1, k=1.05, icing='vanilla')
    s.add(who('oliver', 34, 374, 1.3, 1, 30), who('alice', 400, 372, 1.35, -1, 30))
    s.save('01', lang, t['half'])

    # 2 the play
    points, marks = CAKES['oblong']
    k = 2
    place = lambda p: (110 + p[0] * k, 52 + p[1] * k)
    s = Sheet(700, 344)
    s.rect(0, 0, 700, 344, OAK_TOP)
    a, b = cut('oblong', 'A', 'E')
    s.add(from_above([place(p) for p in a], 'vanilla', width=3.4), from_above([place(p) for p in b], 'rose', width=3.4))
    for c, (x, y) in zip(LETTERS, marks, strict=True):
        px, py = place((x, y))
        s.add(f'<circle cx="{px}" cy="{py}" r="9" fill="{RUST if c in "AE" else INK}"/>')
        dx, dy = (0 if y in (0, 120) else (-1 if x == 0 else 1)), (-1 if y == 0 else 1 if y == 120 else 0)
        s.text(px + dx * 32, py + dy * 28 + 12, c, size=34, bold=True)
    s.save('02', lang, t['play'])

    # 3 the game
    s = Sheet(700, 300)
    cloth(s)
    u, x0 = 30, 146
    long, short = (float(g) * u for g in GAME)
    s.rect(x0, 104, long, 92, YELLOW_PAPER, INK, 2.8)
    s.rect(x0, 122, short, 92, WHITE_PAPER, INK, 2.8)
    s.line(x0, 88, x0, 230, INK, 2, '6 6')
    s.add(who('alice', 72, 282, 1.55, 1, 10), who('oliver', 634, 282, 1.55, -1, 10))
    s.save('03', lang, t['game'])

    # 4 the six strips
    order = (12, 2, 8, 3, 6, 4)
    assert sorted(order) == sorted(FOLDS)
    s = Sheet(700, 548)
    cloth(s)
    for i, n in enumerate(order):
        strip(s, 30, 24 + 87 * i, 550, n, h=60)
        s.add(tag(640, 96 + 87 * i, '', '', .9))
    s.save('04', lang, t['strips'])

    # 5 which cakes are cut into halves
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, OAK_TOP)
    cuts = dict(A=[(0, 0), (12, 12)], B=[(4, 0), (4, 12)], C=[(8, 0), (8, 6), (4, 6), (4, 12)], D=[(0, 2), (12, 6)])
    halves = {}
    for i, (name, line) in enumerate(cuts.items()):
        x0, y0, q = 26 + 170 * i, 26, 11.5
        if name == 'A':
            one, two = line + [(0, 12)], line + [(12, 0)]
        elif name == 'D':
            one, two = line + [(12, 0), (0, 0)], line + [(12, 12), (0, 12)]
        else:
            one, two = line + [(0, 12), (0, 0)], line + [(12, 12), (12, 0)]
        assert area(one) + area(two) == 144
        halves[name] = area(one) == area(two)
        for part, kind in ((one, 'vanilla'), (two, 'rose')):
            s.add(from_above([(x0 + x * q, y0 + y * q) for x, y in part], kind, width=3))
        s.text(x0 + 6 * q, 218, name, size=32, bold=True)
    assert halves == dict(A=True, B=False, C=True, D=False)
    s.save('05', lang, t['which'])

    # 6 a number is missing
    s = Sheet(700, 330)
    shop(s, ground=900, rail=False, lamp=False)
    for i, ((top, n), icing) in enumerate(zip(TAGS, ('rose', 'chocolate'), strict=True)):
        y = 126 + 160 * i
        s.rect(0, y, 700, 14, OAK_TOP, DARK, 2.2)
        cake(s, 30, y, 540, n, here=top, k=1.25, icing=icing)
        s.add(tag(636, y, '?' if i == 0 else top, n if i == 0 else '?', 1.05, wiped=i == 0))
    s.save('06', lang, t['wiped'])

    # 7 one piece on a tray
    s = Sheet(700, 190)
    cloth(s)
    cake(s, 35, 138, 630, CAKE // PIECE, here=1, k=1.5, icing='lemon', gone='none')
    s.save('07', lang, t['tray'])

    # 8 three tables
    s = Sheet(700, 330)
    shop(s, ground=250, rail=False, lamp=True)
    for i, n in enumerate(TABLES):
        x = 118 + 232 * i
        for j in range(n):
            w = 43 if n == 5 else 60
            s.add(who(('alice' if (i + j) % 2 else 'oliver', dict(coat=COATS[(i + j) % 5], hair=HAIRS[(i * 2 + j) % 5])), x + (j - (n - 1) / 2) * w, 266 + (j % 2) * 4, 1.36, 1 if j < n / 2 else -1, -70))
        s.rect(x - 106, 214, 212, 16, OAK_TOP, DARK, 2.4)
        for d in (-92, 78):
            s.rect(x + d, 230, 14, 62, OAK, DARK, 2)
        cake(s, x - 96, 214, 192, 1, k=.72, icing='vanilla')
        s.rect(x - 24, 236, 48, 48, '#fffdf4', INK, 2.4, r=6)
        s.text(x, 272, 'ABC'[i], size=34, bold=True)
    s.save('08', lang, t['tables'])

    # 9 the cakes under the cloth
    q, x0 = 42, 70
    s = Sheet(700, 446)
    s.rect(0, 0, 700, 446, '#fffdf4')
    for i in range(16):
        s.line(x0 + (i - 1) * q, 0, x0 + (i - 1) * q, 446, '#b9cfe0', 1.8)
    for i in range(11):
        s.line(0, 13 + i * q, 700, 13 + i * q, '#b9cfe0', 1.8)
    for i, (name, (n, long)) in enumerate(GRID.items()):
        y = 13 + q * (1 + 3 * i)
        s.rect(x0, y, long * q, 2 * q, '#f3a9b8', '#452a16', 3)
        for j in range(1, long):
            s.line(x0 + j * q, y, x0 + j * q, y + 2 * q, '#8a5060', 1.8)
        s.line(x0, y + q, x0 + long * q, y + q, '#8a5060', 1.8)
        a = x0 + long * q
        s.path(f'M{a} {y - 12} H668 q10 {q / 2 + 6} 0 {q + 12} t0 {q + 12} H{a} q-9 {-q / 2 - 6} 0 {-q - 12} t0 {-q - 12} Z', fill='#4f7f6d', stroke=INK, width=2.8)
        s.add(tag(610, y + q + 42, 1, n, .92))
        s.text(36, y + q + 12, name, size=34, bold=True)
    s.save('09', lang, t['cover'])

    # 10 buttons and tags
    s = Sheet(700, 330)
    cloth(s)
    spots = ((84, 62, 1), (190, 78, 0), (296, 58, 0), (402, 74, 1), (508, 60, 0), (614, 78, 0), (244, 142, 1), (456, 146, 0))
    assert sum(c for *_, c in spots) == YELLOW and len(spots) == YELLOW + BLUE
    for x, y, c in spots:
        s.add(button(x, y, 33, '#f2c230' if c else '#3f78b5'))
    for i, (top, bottom) in enumerate(((YELLOW, BLUE), (YELLOW, YELLOW + BLUE), (BLUE, YELLOW + BLUE))):
        x = 150 + 210 * i
        s.add(tag(x + 22, 314, top, bottom, 1.25))
        s.text(x - 44, 270, 'ABC'[i], size=34, bold=True)
    s.save('10', lang, t['buttons'])

    # 11 elephants and mice once more
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#f1dfbf')
    s.rect(0, 212, 700, 168, OAK_TOP, DARK, 2.4)
    s.rect(4, 14, 338, 184, '#fffdf4', '#8a6238', 6)
    s.rect(126, 176, 88, 14, BRASS, DARK, 2.4, r=5)
    s.rect(164, 42, 12, 136, BRASS, DARK, 2.4)
    s.rect(62, 44, 216, 9, BRASS, DARK, 2.4, r=4)
    for x in (72, 268):
        s.path(f'M{x} 50 L{x - 58} 154 M{x} 50 L{x + 58} 154', stroke=DARK, width=2)
        s.path(f'M{x - 64} 154 H{x + 64} Q{x + 52} 174 {x} 174 Q{x - 52} 174 {x - 64} 154 Z', fill=BRASS, stroke=DARK, width=2.4)
    s.add(elephant(72, 154, .86))
    for i in range(WEIGHS):
        s.add(mouse(268 + (i - 1.5) * 29, 154, .58))
    for i in range(ELEPHANTS):
        s.add(elephant(446 + 140 * i, 112, 1.1))
    for i in range(MICE):
        s.add(mouse(412 + 76 * i, 211, 1.3))
    s.rect(372, 112, 300, 10, OAK, DARK, 2.2)
    for i in range(3):
        plate(s, 118 + 232 * i, 300, 98, 50)
    s.save('11', lang, t['animals'])

    # 12 the next door
    s = Sheet(700, 360)
    shop(s, ground=320, rail=False, lamp=True)
    s.add(who('oliver', 604, 314, 1.55, -1, 62, 'flat'))
    u = 380
    at = counter(s, 50, 250, u, last=2, labels={0, 1}, size=28)
    cake(s, at(0), 250, u, 5, k=1.1, icing='rose')
    s.add(piece(492, 492 + u / 5, 150, 1.1, 'rose'))
    s.save('12', lang, t['door'])


both(draw, TEXT)
