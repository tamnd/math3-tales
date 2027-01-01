"""The six pictures of D11 10.2, drawn from the boards in sums.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import COPPER_RIM, CORNER_CUTS, FIRST_CUTS, FOUR_CUTS, HALF, INSIDE, ODD, RING
from wall import COPPER, IRON, Wall

TEXT = {
    'en': dict(
        buy='he buys these', no='not this one', iron='iron', copper='copper',
        two=['two cuts round each iron nail', 'one lane for both'], lane='lane', cut='cut', first='first', same='no change',
        odd=['iron nail at a corner', 'only copper at the corners'],
        steps=[('A hidden board', 'two iron, three copper'), ('One cut each', 'broke at F'), ('Two cuts each', 'four, but too many'), ('A lane', 'two are enough'), ('Four changes', 'one is not enough'), ('More nails', 'n cuts for n iron nails')],
        titles=['A man with a long saw beside his cart, and three small boards: one with iron nails, one with copper nails, and one with both',
                'The board with iron at B and D. One cut beside B and one beside D take these corners away',
                'Two boards with iron at F and G inside the copper nails A, C and D. On the left two cuts run above both iron nails and two below, on the right two cuts with a lane between them',
                'The tight string round the five nails with the numbers 1 to 4 at the changes of kind. One cut crosses it at 1 and 2',
                'Two boards with three cuts each. On the left B is cut off and a lane holds D and G. On the right A and C are cut off and a lane holds F and D',
                'Six boxes joined by arrows: a hidden board, one cut each, two cuts each, a lane, four changes, more nails']),
    'vi': dict(
        buy='ông mua những tấm này', no='không mua tấm này', iron='sắt', copper='đồng',
        two=['hai nhát quanh mỗi đinh sắt', 'một dải cho cả hai'], lane='dải', cut='nhát cưa', first='nhát đầu', same='không đổi loại',
        odd=['có đinh sắt ở góc', 'góc nào cũng là đinh đồng'],
        steps=[('Tấm ván chưa thấy', 'hai sắt, ba đồng'), ('Mỗi đinh một nhát', 'hỏng ở F'), ('Mỗi đinh hai nhát', 'bốn nhát, quá nhiều'), ('Cái dải', 'hai nhát là đủ'), ('Bốn chỗ đổi loại', 'một nhát không đủ'), ('Nhiều đinh hơn', 'n đinh sắt, n nhát')],
        titles=['Người đàn ông có cái cưa dài đứng cạnh chiếc xe, và ba tấm ván nhỏ: một tấm đinh sắt, một tấm đinh đồng, một tấm có cả hai',
                'Tấm ván có đinh sắt ở B và D. Một nhát cưa cạnh B và một nhát cạnh D cắt rời hai góc ấy',
                'Hai tấm ván có đinh sắt ở F và G, nằm giữa các đinh đồng A, C và D. Bên trái có hai nhát cưa phía trên hai đinh sắt và hai nhát phía dưới, bên phải hai nhát với một dải ở giữa',
                'Vòng dây căng quanh năm cây đinh, các số từ 1 đến 4 ghi ở chỗ đổi loại. Một nhát cưa cắt vòng dây ở 1 và 2',
                'Hai tấm ván, mỗi tấm ba nhát cưa. Bên trái, B bị cắt rời và một dải chứa D và G. Bên phải, A và C bị cắt rời và một dải chứa F và D',
                'Sáu ô nối bằng mũi tên: tấm ván chưa thấy, mỗi đinh một nhát, mỗi đinh hai nhát, cái dải, bốn chỗ đổi loại, nhiều đinh hơn']),
}
MAN = ('bernard', dict(coat='#5b4a6b', hair='#6b4a2f'))


def board(s, x0, y0, unit, both_kinds, shift=None, r=6, size=17):
    """A board of sums.py: the iron nails are squares, the copper nails are circles."""
    iron, copper = both_kinds
    w = Wall(s, x0, y0, unit, places=iron | copper)
    return w, lambda: w.nails(sorted(iron | copper), iron=''.join(iron), shift=shift, r=r, size=size)


def strip(s, w, p, q, wide=HALF):
    """Two cuts on the two sides of the line p q, and the lane between them."""
    a = w.through(p, q, shift=wide, colour='none')
    b = w.through(p, q, shift=-wide, colour='none')
    s.poly([w(a[0]), w(a[1]), w(b[1]), w(b[0])], fill=ORANGE, opacity=.18)
    for e in (a, b):
        s.line(*w(e[0]), *w(e[1]), INK, 3, '10 5')
    return a, b


def kinds(s, t, x, y):
    s.rect(x - 6, y - 6, 12, 12, IRON, INK, 1)
    s.text(x + 14, y + 5, t['iron'], at='start', size=15)
    s.dot(x + 84, y, COPPER, 6)
    s.text(x + 98, y + 5, t['copper'], at='start', size=15)


def scene(t, num):
    s = Sheet(700, 300)
    # the cart and the man
    s.rect(70, 196, 150, 16, SAND, GREY, 1.5, r=3)
    s.line(70, 204, 34, 170, GREY, 5)
    for x in (105, 185):
        s.ring(x, 234, 22, colour=INK, width=4, dash='')
        s.dot(x, 234, INK, 4)
    s.add(person(MAN, 268, 258, 1.25, -1, -18))
    # the saw lies on the cart and is longer than the cart
    teeth = ''.join('l7 9l7 -9' for _ in range(18))
    s.path(f'M8 176L8 190{teeth}L262 190L262 158z', '#d5d9dc', INK, 1.5)
    s.rect(262, 160, 26, 26, '#b98a55', INK, 1.5, r=6)
    for x, y, iron, copper in ((346, 62, [(0, 0), (2, 1), (4, .3)], []), (520, 62, [], [(0, 1), (1.7, 0), (4, .8)]), (433, 206, [(1, 1), (3.4, .1)], [(0, 0), (2.2, .1), (4, 1)])):
        s.rect(x, y, 150, 62, SAND, GREY, 1.5, r=3)
        for px, py in iron:
            s.rect(x + 20 + 27 * px - 6, y + 42 - 24 * py - 6, 12, 12, IRON, INK, 1)
        for px, py in copper:
            s.dot(x + 20 + 27 * px, y + 42 - 24 * py, COPPER, 6)
    s.text(508, 44, t['buy'], size=16, bold=True)
    s.text(508, 190, t['no'], size=16, bold=True)
    s.text(421, 146, t['iron'], size=15)
    s.text(595, 146, t['copper'], size=15)
    return s


def corners(t, num):
    s = Sheet(700, 380)
    w, nails = board(s, 50, 322, 46, RING, shift=dict(A=(0, -16), B=(0, 24), C=(6, -14), D=(20, -4)))
    w.loop('ABCDE', width=2.5)
    for c in CORNER_CUTS:
        w.through(*c, dash='10 5')
    nails()
    kinds(s, t, 536, 60)
    s.line(530, 96, 570, 96, INK, 3, '10 5')
    s.text(580, 101, t['cut'], at='start', size=15)
    return s


def lanes(t, num):
    s = Sheet(700, 300)
    for k in (0, 1):
        x = 34 + 350 * k
        w, nails = board(s, x, 226, 31, INSIDE, shift=dict(A=(0, 22), C=(0, 22), D=(17, 6), F=(0, -18 - 10 * (k == 0)), G=(0, -18 - 10 * (k == 0))))
        if k:
            strip(s, w, 'F', 'G')
            s.text(*w((1, 2.84)), t['lane'], size=15)
        else:
            for c in FOUR_CUTS:
                w.through(*c, dash='10 5')
        nails()
        s.text(x + 140, 284, t['two'][k], size=16)
    return s


def ring(t, num):
    s = Sheet(700, 380)
    w, nails = board(s, 50, 322, 46, RING, shift=dict(A=(-2, -16), B=(0, 24), C=(6, -14), D=(4, -14)))
    w.loop('ABCDE', fill='#fff', opacity=1, width=3.5)
    w.through(*CORNER_CUTS[0], dash='10 5')
    p = RING[0] | RING[1]
    for k, (a, b) in enumerate(('AB', 'BC', 'CD', 'DE')):
        f = (.17, .9, .5, .5)[k]
        m = (p[a][0] + f * (p[b][0] - p[a][0]), p[a][1] + f * (p[b][1] - p[a][1]))
        s.dot(*w(m), BLUE, 12, k + 1)
    s.text(*w((1.35, 3)), t['same'], GREY, 'start', 15)
    nails()
    kinds(s, t, 536, 60)
    return s


def odd(t, num):
    s = Sheet(700, 300)
    w, nails = board(s, 34, 226, 31, ODD, shift=dict(A=(0, -14), B=(18, 6), C=(0, -14), D=(28, 6), E=(0, -14), F=(0, -14), G=(28, 6)))
    strip(s, w, 'D', 'G')
    w.through(*FIRST_CUTS[0])
    nails()
    s.text(174, 284, t['odd'][0], size=16)
    w, nails = board(s, 384, 226, 31, COPPER_RIM, shift=dict(A=(0, 20), C=(0, 20), D=(-26, -4), F=(-24, -8), G=(17, 5), H=(18, 5), J=(-1, -12)))
    strip(s, w, 'F', 'D')
    w.through(*FIRST_CUTS[1])
    nails()
    s.text(524, 284, t['odd'][1], size=16)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((scene, corners, lanes, ring, odd, road)):
        picture(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
