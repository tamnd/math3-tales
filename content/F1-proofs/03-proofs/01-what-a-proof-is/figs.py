"""The seven pictures of F1 3.1: three beginnings, the deck with two holes, the five planks, what falls, the corollary, the ways across and the road."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import falls

B = runpy.run_path(str(Path(__file__).resolve().parent.parent/'bridge.py'))
Stack, cliff, grass, ponver, PLANK, EDGE, STONE, DARK = (B[k] for k in ('Stack', 'cliff', 'grass', 'ponver', 'PLANK', 'EDGE', 'STONE', 'DARK'))

TEXT = {
    'en': dict(
        air='lies on nothing', circle='lie on each other', rock='lie on rock', holds='THIS BRIDGE HOLDS',
        m3='3 m', m4='4 m', open='open', square=('what "square"', 'means'), brackets=('the bracket', 'law'), swap=('ba = ab',), twice=('what "twice" means',),
        gone='ba = ab is gone', direct='Direct', other='From the other side', contra='Contradiction', cases='Cases', nq='not Q', np='not P', bang='impossible!',
        road=[('Rock', 'axioms, definitions'), ('Given', 'any a and any b'), ('Rules of logic', 'from line to line'), ('Planks 1 to 4', 'on rock and on the line before'), ('Plank 5', 'the claim, at the end')],
        titles=['Left: a plank tips into the gorge. Middle: two planks lean on each other and fall. Right: two planks lie on rock, and Ponver stands beside them',
                'A square of 7 by 7 places. A square of 9 and a square of 16 are filled, and two rectangles of 12 are open',
                'Five planks in a stack. Each lies on the one below, and on a piece of rock at its side. Plank 4 has two pieces of rock',
                'The same stack without the axiom ba = ab: planks 4 and 5 are drawn as falling, planks 1 to 3 stay',
                'A square of side 21, cut into a square of 400, two strips of 20 and one panel',
                'Four small pictures: from P to Q, from not Q to not P, P and not Q lead to something impossible, and a road with two branches to Q',
                'Rock, what is given and the rules carry planks 1 to 4, and these carry plank 5']),
    'vi': dict(
        air='không nằm trên gì', circle='tựa vào nhau', rock='nằm trên đá', holds='CẦU NÀY VỮNG',
        m3='3 m', m4='4 m', open='hở', square=('nghĩa của', '"bình phương"'), brackets=('tính chất', 'phân phối'), swap=('ba = ab',), twice=('nghĩa của "hai lần"',),
        gone='ba = ab đã bị rút', direct='Trực tiếp', other='Từ bờ bên kia', contra='Phản chứng', cases='Theo trường hợp', nq='không Q', np='không P', bang='vô lý!',
        road=[('Đá', 'tiên đề, định nghĩa'), ('Điều đã cho', 'a và b bất kỳ'), ('Quy tắc của logic', 'từ hàng này sang hàng sau'), ('Tấm 1 đến tấm 4', 'tựa vào đá và vào hàng đứng trước'), ('Tấm 5', 'điều cần chứng minh')],
        titles=['Bên trái: một tấm ván chúi xuống vực. Ở giữa: hai tấm ván tựa vào nhau cùng rơi. Bên phải: hai tấm ván nằm trên đá, bác Ponver đứng cạnh',
                'Hình vuông 7 nhân 7 ô. Một hình vuông 9 ô và một hình vuông 16 ô đã lát kín, hai hình chữ nhật 12 ô còn hở',
                'Năm tấm ván xếp chồng. Mỗi tấm nằm trên tấm dưới và trên một tảng đá ở bên cạnh. Tấm 4 cần hai tảng đá',
                'Chồng ván ấy khi thiếu tiên đề ba = ab: tấm 4 và tấm 5 rơi, tấm 1 đến tấm 3 ở lại',
                'Hình vuông cạnh 21 cắt thành một hình vuông 400 ô, hai dải 20 ô và một ô lẻ',
                'Bốn hình nhỏ: từ P đến Q, từ không Q đến không P, P và không Q dẫn đến điều vô lý, và một con đường có hai nhánh cùng đến Q',
                'Đá, điều đã cho và các quy tắc đỡ tấm 1 đến tấm 4, và bốn tấm ấy đỡ tấm 5']),
}


def tilted(s, x, y, w, turn, words=''):
    s.add(f'<g transform="rotate({turn} {x} {y})"><rect x="{x-w/2}" y="{y-9}" width="{w}" height="18" rx="3" fill="{PLANK}" stroke="{EDGE}" stroke-width="2"/></g>')


def edge(s, t, num):
    for x, words in ((120, t['air']), (350, t['circle']), (580, t['rock'])):
        s.text(x, 286, words, bold=True)
    cliff(s, 10, 120, 80, 140)
    grass(s, 10, 88, 119)
    s.add(person('oliver', 48, 118, .8, 1, -10))
    tilted(s, 136, 168, 108, 38)
    s.path('M150 96 q26 12 30 40', stroke=GREY, width=2, extra='stroke-dasharray="5 6"')
    cliff(s, 238, 120, 58, 140)
    grass(s, 238, 294, 119)
    s.add(person('alice', 264, 118, .8, 1, -10))
    tilted(s, 340, 182, 100, -62)
    tilted(s, 388, 182, 100, 62)
    for x in (322, 406):
        s.path(f'M{x} 100 v18', stroke=GREY, width=2, extra='stroke-dasharray="5 6"')
    s.poly([(470, 150), (560, 150), (560, 200), (690, 200), (690, 260), (470, 260)], STONE, DARK, 2)
    grass(s, 470, 556, 149)
    s.add(ponver(506, 148, .82, 1, -20))
    for x in (580, 668):
        s.rect(x-9, 168, 18, 32, EDGE)
    s.rect(556, 150, 134, 18, PLANK, EDGE, 2, r=3)
    s.rect(574, 128, 104, 18, PLANK, EDGE, 2, r=3)
    s.rect(596, 146, 12, 4, EDGE)
    s.rect(646, 146, 12, 4, EDGE)


def deck(s, t, num):
    x, y, c = 210, 40, 38
    s.rect(x, y, 7*c, 7*c, '#fff', INK, 2)
    for i in range(7):
        for j in range(7):
            here = (i < 3 and j < 3, i >= 3 and j >= 3)
            if any(here):
                s.rect(x+j*c+1.5, y+i*c+1.5, c-3, c-3, BLUE if here[0] else ORANGE, r=3, opacity=.35)
            else:
                s.rect(x+j*c+3, y+i*c+3, c-6, c-6, '#fff', GREY, 1.2, r=3)
    s.size(x, y-12, x+3*c, y-12)
    s.text(x+1.5*c, y-20, t['m3'], size=15)
    s.size(x+3*c, y-12, x+7*c, y-12)
    s.text(x+5*c, y-20, t['m4'], size=15)
    s.size(x-14, y, x-14, y+3*c)
    s.text(x-26, y+1.5*c+5, t['m3'], at='end', size=15)
    s.size(x-14, y+3*c, x-14, y+7*c)
    s.text(x-26, y+5*c+5, t['m4'], at='end', size=15)
    for cx, cy, words in ((1.5, 1.5, '9'), (5, 5, '16'), (5, 1.5, f'12 {t["open"]}'), (1.5, 5, f'12 {t["open"]}')):
        w = 34 if len(words) < 3 else 78
        s.rect(x+cx*c-w/2, y+cy*c-15, w, 30, '#fff', r=6)
        s.text(x+cx*c, y+cy*c+6, words, bold=True, size=18)


ROWS = {1: '(a + b)² = (a + b)(a + b)', 2: '= a(a + b) + b(a + b)', 3: '= aa + ab + ba + bb', 4: '= a² + ab + ab + b²', 5: '= a² + 2ab + b²'}


def stack(s, t, gone=None):
    down = falls(gone) if gone else []
    p = Stack(s)
    left, right = 110, 590
    for k in ROWS:
        y = 412-72*k
        if k in down:
            continue
        p.put(k, 350, y, 250, f'{k}.  {ROWS[k]}', kind='top' if k == 5 else 'wood')
    base = 400
    s.poly([(20, base), (680, base), (680, base+46), (20, base+46)], STONE, DARK, 2)
    # (left edge, width, middle of the pillar): the two high pieces of rock pass beside the two low ones
    pillars = [(508, 132, 574, 1, 'square'), (60, 132, 126, 2, 'brackets'), (508, 182, 666, 4, 'swap'), (10, 182, 34, 5, 'twice')]
    for _left, _wide, foot, k, name in pillars:
        lost = name == gone
        s.line(foot, 412-72*k+34, foot, base, '#bdb6aa', 26 if not lost else 2, '' if not lost else '5 7')
    # the pieces of rock reach up to their plank
    for x, w, _foot, k, name in pillars:
        y, lost = 412-72*k, name == gone
        if lost:
            s.add(f'<rect x="{x}" y="{y+4}" width="{w}" height="32" fill="#fff" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 5"/>')
            s.text(x+w/2, y+26, t['gone'], size=15)
            continue
        two = len(t[name]) == 2
        s.rect(x, y-4 if two else y+4, w, 48 if two else 32, STONE, DARK, 2)
        for i, words in enumerate(t[name]):
            s.text(x+w/2, y+(16+19*i if two else 26), words, size=15)

    def arm(x, k):
        y = 412-72*k+20
        if k not in down:
            s.line(192 if x < 350 else 508, y, 225 if x < 350 else 475, y, EDGE, 6)
    for x, k in ((right, 1), (left, 2), (right, 4), (left, 5)):
        if k not in down:
            arm(x, k)
    # plank 3 uses the brackets again
    if 3 not in down:
        s.line(172, 412-146, 225, 412-216+26, EDGE, 6)
    # plank 4 uses the meaning of "square" again; without plank 4 this post ends in the air
    high = 214 if 4 in down else 156
    s.path(f'M508 344 H491 V{high}'+('' if 4 in down else ' H475'), stroke=EDGE, width=6)
    for k in ROWS:
        if k > 1 and k not in down:
            s.line(350, 412-72*k+40, 350, 412-72*(k-1), EDGE, 6)
    p.draw()
    s.text(350, base+30, t['road'][0][0], bold=True)
    for k in down:
        y, turn = (150, 9) if k == 4 else (70, -7)
        s.add(f'<g transform="rotate({turn} 350 {y})"><rect x="225" y="{y-20}" width="250" height="40" rx="5" fill="#fff" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="7 5"/>'
              f'<text x="350" y="{y+6}" text-anchor="middle" font-size="16" font-weight="600" fill="{INK}">{k}.  {ROWS[k]}</text></g>')
        s.arrow(492, y-16, 492, y+22, ORANGE, 2.5)


def whole(s, t, num):
    stack(s, t)


def pulled(s, t, num):
    stack(s, t, 'swap')


def corollary(s, t, num):
    x, y, c = 90, 40, 12
    a = 20*c
    s.rect(x, y, a, a, BLUE, INK, 1.5, opacity=.25)
    s.rect(x+a, y, 26, a, ORANGE, INK, 1.5, opacity=.35)
    s.rect(x, y+a, a, 26, ORANGE, INK, 1.5, opacity=.35)
    s.rect(x+a, y+a, 26, 26, '#fff', INK, 1.5)
    s.text(x+a/2, y+a/2+7, '20 · 20 = 400', bold=True, size=20)
    s.text(x+a/2, y+a+19, '20 · 1 = 20', size=15)
    s.add(f'<text transform="translate({x+a+19} {y+a/2}) rotate(-90)" text-anchor="middle" font-size="15" fill="{INK}">20 · 1 = 20</text>')
    s.text(x+a+13, y+a+19, '1', bold=True)
    s.size(x, y-12, x+a, y-12)
    s.text(x+a/2, y-20, '20', size=15)
    s.size(x+a, y-12, x+a+26, y-12)
    s.text(x+a+13, y-20, '1', size=15)
    for i, words in enumerate(('(20 + 1)²', '= 20² + 2 · 20 + 1', '= 400 + 40 + 1', '= 441')):
        s.text(430, 120+34*i, words, at='start', size=20, bold=i == 3)


def ways(s, t, num):
    def bank(x, y, words, w=54):
        s.rect(x, y, w, 40, STONE, DARK, 2)
        s.text(x+w/2, y+26, words, bold=True)
    for x, y, name in ((20, 20, 'direct'), (360, 20, 'other'), (20, 170, 'contra'), (360, 170, 'cases')):
        s.rect(x, y, 320, 134, SAND, r=9)
        s.text(x+16, y+28, t[name], at='start', bold=True)
    bank(40, 74, 'P')
    bank(266, 74, 'Q')
    s.arrow(100, 94, 260, 94, BLUE, 6, head=16)
    bank(374, 74, t['np'], 78)
    bank(588, 74, t['nq'], 78)
    s.arrow(582, 94, 458, 94, ORANGE, 6, head=16)
    bank(34, 212, 'P')
    bank(34, 256, t['nq'], 78)
    s.arrow(94, 232, 186, 244, BLUE, 5, head=14)
    s.arrow(118, 276, 186, 258, ORANGE, 5, head=14)
    pts = []
    from math import cos, pi, sin
    for i in range(24):
        r = 62 if i % 2 else 48
        pts.append((256+r*1.15*cos(pi*i/12), 250+r*.72*sin(pi*i/12)))
    s.poly(pts, '#fff', ORANGE, 2.5)
    s.text(256, 256, t['bang'], bold=True)
    bank(376, 230, 'P', 48)
    bank(612, 230, 'Q', 48)
    s.path('M428 250 C470 250 470 218 520 218 S570 250 604 250', stroke=BLUE, width=6)
    s.path('M428 250 C470 250 470 282 520 282 S570 250 604 250', stroke=BLUE, width=6)


def road(s, t, num):
    p = Stack(s)
    r = t['road']
    p.put('a', 130, 210, 210, *r[0], kind='rock', h=62)
    p.put('b', 350, 210, 200, *r[1], kind='rock', h=62)
    p.put('c', 570, 210, 210, *r[2], kind='rock', h=62)
    p.put('d', 350, 112, 420, *r[3], h=62)
    p.put('e', 350, 14, 260, *r[4], kind='top', h=62)
    p.on('d', 'a', x=200)
    p.on('d', 'b')
    p.on('d', 'c', x=500)
    p.on('e', 'd')
    p.draw()


PICTURES = [(edge, 300), (deck, 320), (whole, 460), (pulled, 460), (corollary, 320), (ways, 318), (road, 288)]


def draw(lang, t, num):
    for n, (picture, high) in enumerate(PICTURES):
        s = Sheet(700, high)
        picture(s, t, num)
        s.save(f'{n+1:02d}', lang, t['titles'][n])


both(draw, TEXT)
