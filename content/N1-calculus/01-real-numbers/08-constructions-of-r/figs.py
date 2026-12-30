import os
import sys
from math import gcd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import high, low

FENOTH = ('clara', dict(coat='#2c5f6e', hair='#4d3a2c', h=134))
ROPE, WOOD, WATER, GREEN = '#8a5a2b', '#e2c79c', '#a9cfdd', '#6c8a4a'
ROOT = 2 ** .5

TEXT = {
    'en': dict(
        mill='the rook', heap='the heap', rest='the rest', first='first of the rest: 1', none='no first one', tip='all tipped together', bound='nobody passes', heaps='heaps',
        above='from above', below='from below', times=('10 times', '100 times', '1000 times'), left='left shed', right='right shed', frac='fractions', other='the gate', ring='two rings, one bolt', ferry='ferry', gate='gate',
        steps=[('A pepper mill', 'what moves like a rook'), ('A heap', 'all fractions before'), ('Tip together', 'the twelfth rule holds'),
               ('A row', 'terms near each other'), ('A bundle', 'rows with one goal'), ('One rope', 'the fractions fit')],
        titles=['Professor Abel and Fenoth at a chess board on which a pepper mill stands for the white rook',
                'Two cuts of the fractions, one at 1 and one at the square root of 2',
                'Four heaps of growing length, all of them tipped together, and a place that nobody passes',
                'Four lines, each a tenth of the line above drawn ten times as large, with a row from below at the left ends and a row from above at the right ends',
                'Two ropes with lines between equal fractions and a dashed line between the two marks for the gate',
                'The ferry at the gate, with a bolt through both rings, a lamp, Fenoth, Alice, Oliver and the cat',
                'The steps of the tale in six boxes']),
    'vi': dict(
        mill='quân xe', heap='đống', rest='phần còn lại', first='phần còn lại bắt đầu từ 1', none='không có phân số đầu tiên', tip='đổ chung một đống', bound='không ai vượt qua', heaps='các đống',
        above='từ phía trên', below='từ phía dưới', times=('10 lần', '100 lần', '1000 lần'), left='xưởng trái', right='xưởng phải', frac='phân số', other='cánh cổng', ring='hai vòng, một then', ferry='con đò', gate='cánh cổng',
        steps=[('Cối xay tiêu', 'đi như xe thì là xe'), ('Một đống', 'mọi phân số đứng trước'), ('Đổ chung một đống', 'được quy tắc mười hai'),
               ('Một dãy', 'các số hạng gần nhau'), ('Một bó', 'những dãy chung đích'), ('Một sợi dây', 'phân số khớp phân số')],
        titles=['Giáo sư Abel và bà Fenoth bên bàn cờ, cái cối xay tiêu đứng thay quân xe trắng',
                'Hai lát cắt của các phân số, một ở 1 và một ở căn bậc hai của 2',
                'Bốn đống dài dần, tất cả đổ vào một đống, và một điểm không ai vượt qua',
                'Bốn đường thẳng, đường sau là một phần mười của đường trước phóng to mười lần, đầu trái là dãy từ phía dưới, đầu phải là dãy từ phía trên',
                'Hai sợi dây, các phân số bằng nhau được nối với nhau, hai vạch của cánh cổng nối bằng nét đứt',
                'Con đò ở cánh cổng, then sắt đi qua hai vòng, một ngọn đèn, bà Fenoth, Alice, Oliver và chú mèo',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def piece(s, x, y, kind, dark):
    """A chess piece whose foot stands at (x, y)."""
    fill = '#4a4a55' if dark else '#fbf6ea'
    s.rect(x - 13, y - 7, 26, 7, fill, INK, 1.5, r=2)
    s.path(f'M{x - 9} {y - 7}L{x - 5} {y - 28}H{x + 5}L{x + 9} {y - 7}Z', fill, INK, 1.5)
    if kind == 'pawn':
        s.path(f'M{x - 8} {y - 33}a8 8 0 1 0 16 0a8 8 0 1 0 -16 0Z', fill, INK, 1.5)
    if kind == 'bishop':
        s.path(f'M{x} {y - 52}Q{x + 12} {y - 38} {x + 6} {y - 28}H{x - 6}Q{x - 12} {y - 38} {x} {y - 52}Z', fill, INK, 1.5)
        s.line(x + 1, y - 40, x + 6, y - 45, INK if not dark else 'white', 1.5)
    if kind == 'king':
        s.path(f'M{x - 10} {y - 46}L{x - 6} {y - 28}H{x + 6}L{x + 10} {y - 46}Z', fill, INK, 1.5)
        s.line(x, y - 60, x, y - 46, INK, 3)
        s.line(x - 5, y - 55, x + 5, y - 55, INK, 3)


def mill(s, x, y, k=1.0):
    s.add(f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round">'
          f'<path d="M-15 0H15L12 -14Q5 -24 11 -36H-11Q-5 -24 -12 -14Z" fill="#a8693a"/><path d="M-12 -36H12V-42H-12Z" fill="#c9c4b6"/>'
          f'<path d="M-11 -42Q-14 -58 0 -60Q14 -58 11 -42Z" fill="#a8693a"/><circle cx="0" cy="-65" r="5" fill="#c9c4b6"/></g>')


def chess(t, num):
    s = Sheet(700, 300)
    s.rect(140, 196, 420, 14, ROPE, INK, 1.5, r=3)
    for x in (166, 520):
        s.rect(x, 210, 12, 72, ROPE, INK, 1.5)
    s.line(20, 282, 680, 282, INK, 2)
    s.add(kit.person('abel', 84, 282, 1.3, 1, -20), kit.person(FENOTH, 622, 282, 1.3, -1, -8))
    for i in range(8):
        s.rect(174 + i * 44, 184, 44, 12, '#f4e8d0' if i % 2 else '#7a5a3c', INK, 1)
    for i, (kind, dark) in {0: ('king', True), 2: ('bishop', True), 3: ('pawn', True)}.items():
        piece(s, 196 + i * 44, 184, kind, dark) if i != 3 else None
    mill(s, 196 + 7 * 44, 184, 1.05)
    s.path(f'M{196 + 7 * 44 - 18} 112Q{196 + 4.6 * 44:.0f} 66 {196 + 2 * 44 + 12} 112', 'none', ORANGE, 3)
    s.arrow(196 + 2 * 44 + 18, 104, 196 + 2 * 44 + 6, 122, ORANGE, 3)
    s.text(196 + 4.6 * 44, 70, t['mill'], '#a8492e', bold=True, size=18)
    return s


def cuts(t, num):
    s = Sheet(700, 292)

    def at(v):
        return 90 + v * 220
    for y, place, ring in ((76, 1, False), (206, ROOT, True)):
        s.line(30, y, 670, y, PALE, 3)
        s.rect(30, y - 14, at(place) - 30, 28, BLUE, opacity=.28)
        for q in range(1, 17):
            for p in range(-q, 3 * q):
                if at(p / q) > 34 and at(p / q) < 666 and gcd(p, q) == 1:
                    s.dot(at(p / q), y, BLUE if p / q < place else GREY, max(1.3, 5 - .5 * q))
        s.text((30 + at(place)) / 2, y - 26, t['heap'], '#1f4f7a', bold=True)
        s.text((at(place) + 670) / 2 + 30, y - 26, t['rest'], bold=True)
        if ring:
            s.add(f'<circle cx="{at(place):.1f}" cy="{y}" r="7" fill="white" stroke="{ORANGE}" stroke-width="2.5"/>')
            s.text(at(place) - 12, y + 34, f"√2: {t['none']}", '#a8492e', bold=True)
        else:
            s.dot(at(place), y, INK, 7)
            s.text(at(place), y + 34, t['first'], bold=True)
        s.text(at(0), y + 34, '0')
        s.text(at(2), y + 34, '2')
    return s


def union(t, num):
    s = Sheet(700, 300)

    def at(v):
        return 60 + v * 330
    for i, v in enumerate((.5, .8, 1.05, 1.18)):
        y = 24 + i * 34
        s.rect(24, y, at(v) - 24, 22, BLUE, '#1f4f7a', 1.2, r=3, opacity=.35 + .1 * i)
    s.text(at(.5) + 14, 41, t['heaps'], '#1f4f7a', at='start', bold=True)
    s.text(at(.3), 178, '. . .', bold=True, size=20)
    y = 200
    s.arrow(at(.3) + 40, 162, at(.3) + 40, 192, ORANGE, 3)
    s.rect(24, y, at(1.3) - 24, 32, ORANGE, '#a8492e', 1.5, r=3, opacity=.6)
    s.text(at(.55), y + 22, t['tip'], bold=True)
    s.line(at(1.3), 14, at(1.3), 262, '#a8492e', 2, '5 4')
    s.line(at(1.6), 14, at(1.6), 262, GREY, 2, '5 4')
    s.line(20, 262, 680, 262, INK, 2.5)
    s.dot(at(1.3), 262, '#a8492e', 6)
    s.dot(at(1.6), 262, GREY, 6)
    s.text(at(1.3), 286, 'sup', '#a8492e', bold=True)
    s.text(at(1.6), 286, t['bound'], bold=True)
    return s


def rows(t, num):
    s = Sheet(700, 346)
    left, right = 130, 540
    for k in range(4):
        y = 64 + k * 82
        lo, hi = low(k), high(k)
        root = left + (ROOT - float(lo)) * 10 ** k * (right - left)
        s.line(left - 40, y, right + 40, y, PALE, 3)
        for i in range(11):
            s.line(left + i * (right - left) / 10, y - 5, left + i * (right - left) / 10, y + 5, GREY, 1.5)
        if k < 3:
            a = left + float((low(k + 1) - lo) * 10 ** k) * (right - left)
            s.poly([(a, y + 6), (a + (right - left) / 10, y + 6), (right, y + 74), (left, y + 74)], PALE, 'none', 0, opacity=.7)
        s.line(root, y - 13, root, y + 13, GREEN, 3)
        s.dot(left, y, BLUE, 7)
        s.dot(right, y, ORANGE, 7)
        s.text(left - 12, y - 12, num(float(lo), k), '#1f4f7a', at='end', bold=True)
        s.text(right + 12, y - 12, num(float(hi), k), '#a8492e', at='start', bold=True)
        if k:
            s.text(right + 60, y + 14, t['times'][k - 1], GREY, at='start', size=14)
    s.text(left - 14, 16, t['below'], '#1f4f7a', at='middle', bold=True)
    s.text(right + 14, 16, t['above'], '#a8492e', at='middle', bold=True)
    s.text(left + (ROOT - 1) * (right - left), 38, '√2', '#48662a', bold=True, size=18)
    return s


def match(t, num):
    s = Sheet(700, 236)

    def at(v):
        return 172 + v * 226
    for y, words, c in ((60, t['left'], ROPE), (176, t['right'], '#b98a55')):
        s.line(at(-.1), y, at(2.15), y, c, 7)
        s.text(24, y + 5, words, at='start', bold=True)
    for v, w in ((0, '0'), (.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1'), (1.25, '5/4'), (1.5, '3/2'), (1.75, '7/4'), (2, '2')):
        s.line(at(v), 66, at(v), 170, BLUE, 2)
        for y in (60, 176):
            s.line(at(v), y - 8, at(v), y + 8, INK, 2.5)
        s.text(at(v), 40, w)
        s.text(at(v), 206, w)
    s.line(at(ROOT), 66, at(ROOT), 170, ORANGE, 3, '6 4')
    for y in (60, 176):
        s.dot(at(ROOT), y, ORANGE, 6)
    s.text(at(ROOT), 18, t['other'], '#a8492e', bold=True)
    s.text(at(ROOT), 230, t['other'], '#a8492e', bold=True)
    return s


def landing(t, num):
    s = Sheet(700, 330)
    s.rect(0, 246, 700, 84, WATER)
    s.path('M470 330V226Q560 214 700 220V330Z', '#c9b98a', ROPE, 2)
    for x in (510, 640):
        s.rect(x, 96, 12, 128, ROPE, INK, 1.5)
    for y in (112, 146, 180):
        s.rect(522, y, 118, 9, WOOD, INK, 1.2)
    s.text(581, 80, t['gate'], bold=True)
    s.path('M70 226H474L452 268H98Z', ROPE, INK, 2)
    s.line(92, 226, 92, 100, INK, 4)
    s.line(92, 104, 122, 104, INK, 3)
    s.path('M112 112H132L136 140H108Z', '#ffe9a8', INK, 2)
    s.add(kit.person(FENOTH, 408, 226, .98, 1, -28), kit.person('alice', 306, 226, 1), kit.person('oliver', 236, 226, .96), kit.cat(170, 226, .8))
    for x, c in ((478, BLUE), (500, ORANGE)):
        s.add(f'<ellipse cx="{x}" cy="172" rx="9" ry="17" fill="none" stroke="{c}" stroke-width="6"/>')
    s.line(448, 172, 526, 172, INK, 7)
    s.dot(450, 172, INK, 7)
    s.text(300, 316, t['ferry'], bold=True)
    s.text(440, 56, t['ring'], '#a8492e', at='middle', bold=True)
    s.arrow(464, 66, 488, 146, ORANGE, 2.5)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [chess, cuts, union, rows, match, landing, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
