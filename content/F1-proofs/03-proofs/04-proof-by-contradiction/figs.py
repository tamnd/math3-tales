"""The six pictures of F1 3.4: the square of the four beams, the near misses, truth on honest steps, the two roads, the roots of 2 and 4, what lies on what."""
import runpy
from math import cos, pi, sin, sqrt
from pathlib import Path

from kit import person
from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import TRIES

B = runpy.run_path(str(Path(__file__).resolve().parent.parent/'bridge.py'))
Stack, PLANK, EDGE, STONE, DARK = (B[k] for k in ('Stack', 'PLANK', 'EDGE', 'STONE', 'DARK'))
RED = '#c62828'

TEXT = {
    'en': dict(
        one='1 m', half='½', area='area 4 · ½ = 2', beam='beam', small='too short', large='too long', true='true', bang='impossible!', guest='the guest', out='false!',
        rock='rock', steps='honest steps', walk=['p, q not both even', 'p² = 2q²', 'p is even', 'q² = 2k²', 'q is even'], clash='both even AND, not both even!',
        for2='The square is 2', for4='The square is 4', left=['p² = 2q²', 'p is even: p = 2k', 'q² = 2k²', 'q is even'], right=['p² = 4q²', 'p is even: p = 2k', 'q² = k²', 'q is even?'], nothing='nothing here',
        stack=[('No fraction has the square 2', 'the theorem'), ('Impossible', 'both even, and not both even'), ('The guest', 'p/q with the square 2'), ('Lowest terms', 'one can cancel'), ('Even square', 'proved in 3.3'), ('Contradiction', 'the rule')],
        titles=['Four square frames with side 1 around one point. The four beams form a square that stands on its corner and has area 2',
                'A piece of the number line between 1.399 and 1.418 with the square root of 2 and four fractions near it',
                'On the left true things carry true things. On the right the guest stands beside the rock, and the top is impossible',
                'From the fraction p over q one road says not both even, the other goes in four steps to both even, and they crash',
                'Two columns of four planks. In the column for 4 there is nothing under the last plank',
                'The theorem lies on the impossible thing and on the rule. Below are the guest, lowest terms and the theorem of 3.3']),
    'vi': dict(
        one='1 m', half='½', area='diện tích 4 · ½ = 2', beam='dầm', small='thiếu', large='thừa', true='đúng', bang='vô lý!', guest='vị khách', out='sai!',
        rock='đá', steps='bước đúng luật', walk=['p, q không cùng chẵn', 'p² = 2q²', 'p chẵn', 'q² = 2k²', 'q chẵn'], clash='cùng chẵn VÀ, không cùng chẵn!',
        for2='Bình phương bằng 2', for4='Bình phương bằng 4', left=['p² = 2q²', 'p chẵn: p = 2k', 'q² = 2k²', 'q chẵn'], right=['p² = 4q²', 'p chẵn: p = 2k', 'q² = k²', 'q chẵn?'], nothing='chỗ này trống',
        stack=[('Không phân số nào có bình phương 2', 'định lý'), ('Vô lý', 'cùng chẵn, mà không cùng chẵn'), ('Vị khách', 'p/q có bình phương 2'), ('Phân số tối giản', 'rút gọn được'), ('Bình phương chẵn', 'đã chứng minh ở 3.3'), ('Phản chứng', 'quy tắc')],
        titles=['Bốn khung vuông cạnh 1 quanh một điểm. Bốn thanh dầm quây thành một hình vuông đứng trên góc, diện tích 2',
                'Một đoạn trục số từ 1,399 đến 1,418 với căn bậc hai của 2 và bốn phân số ở gần',
                'Bên trái, những điều đúng đỡ những điều đúng. Bên phải, vị khách đứng cạnh đá, và trên đỉnh là điều vô lý',
                'Từ phân số p trên q, một đường nói không cùng chẵn, đường kia đi bốn bước đến cùng chẵn, và chúng đâm vào nhau',
                'Hai cột, mỗi cột bốn tấm ván. Ở cột cho số 4, dưới tấm cuối không có gì',
                'Định lý nằm trên điều vô lý và trên quy tắc. Bên dưới là vị khách, phân số tối giản và định lý ở 3.3']),
}


def frames(s, t, num):
    c, x, y = 110, 200, 134
    pts = [(x, y-c), (x+c, y), (x, y+c), (x-c, y)]
    s.poly(pts, BLUE, 'none', 0, opacity=.22)
    for i in (-1, 0):
        for j in (-1, 0):
            s.rect(x+i*c, y+j*c, c, c, 'none', EDGE, 5)
    s.poly(pts, 'none', ORANGE, 7)
    for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        s.text(x+a*32, y+b*32+8, t['half'], bold=True, size=22)
    s.size(x-c, y+c+18, x, y+c+18)
    s.text(x-c/2, y+c+40, t['one'], size=15)
    s.text(350, 126, t['area'], at='start', bold=True, size=19)
    s.line(352, 160, 402, 160, ORANGE, 7)
    s.text(414, 166, t['beam'], at='start')
    s.add(person('oliver', 610, 250, 1.25, -1, -20))


def near(s, t, num):
    lo, hi = 1.3985, 1.4185

    def at(v):
        return 30+640*(v-lo)/(hi-lo)
    y = 128
    s.line(20, y, 680, y, INK, 2.4)
    r = at(sqrt(2))
    s.rect(20, y-44, r-20, 88, BLUE, opacity=.1)
    s.rect(r, y-44, 680-r, 88, ORANGE, opacity=.12)
    s.text(110, y-56, t['small'], bold=True, colour='#2a6fbb')
    s.text(610, y-56, t['large'], bold=True, colour='#b85c05')
    s.line(r, y-70, r, y, RED, 2)
    s.text(r, y-82, f'√2 = {num(1.41421, 5)}...', bold=True, colour=RED)
    for p, q in TRIES:
        v = p/q
        x = at(v)
        s.line(x, y, x, y+15, INK, 1.8)
    for (p, q), dx, dy in zip(TRIES, (0, 0, -14, 26), (36, 36, 36, 36), strict=True):
        s.text(at(p/q)+dx, y+dy, f'{p}/{q}', bold=True)
    s.arrow(150, y+66, r-16, y+66, '#2a6fbb', 3)
    s.arrow(600, y+66, r+16, y+66, '#b85c05', 3)


def honest(s, t, num):
    for x, bad in ((20, False), (360, True)):
        s.rect(x, 8, 320, 244, SAND, r=9)
        if bad:
            s.rect(x+20, 196, 170, 40, STONE, DARK, 2)
            s.text(x+105, 222, t['rock'], bold=True)
            s.add(f'<rect x="{x+204}" y="196" width="100" height="40" rx="5" fill="#fff" stroke="{RED}" stroke-width="3" stroke-dasharray="6 4"/>')
            s.text(x+254, 222, t['guest'], bold=True, size=15)
        else:
            s.rect(x+20, 196, 284, 40, STONE, DARK, 2)
            s.text(x+162, 222, t['rock'], bold=True)
        for px in ((x+90, x+234) if not bad else (x+105, x+254)):
            s.line(px, 196, px, 160, EDGE, 7)
        s.rect(x+50, 120, 224, 40, PLANK, EDGE, 2, r=5)
        s.text(x+162, 146, t['steps'], bold=True)
        s.line(x+162, 120, x+162, 84, EDGE, 7)
        s.rect(x+72, 40, 180, 44, '#dfe9f5' if not bad else '#fbe3e0', BLUE if not bad else RED, 3, r=5)
        s.text(x+162, 68, t['true'] if not bad else t['bang'], bold=True, size=18)
        if not bad:
            s.arrow(x+298, 186, x+298, 52, BLUE, 4, head=13)


def roads(s, t, num):
    s.rect(14, 92, 84, 84, '#fff', INK, 2.5, r=8)
    s.text(56, 126, 'p', bold=True, italic=True, size=22)
    s.line(36, 134, 76, 134, INK, 2.4)
    s.text(56, 160, 'q', bold=True, italic=True, size=22)
    w = t['walk']
    s.rect(200, 24, 250, 42, '#dfe9f5', BLUE, 2.5, r=6)
    s.text(325, 51, w[0], bold=True)
    s.path('M100 112 C140 90 150 46 194 45', stroke=BLUE, width=5)
    s.path('M452 45 C520 48 560 60 580 88', stroke=BLUE, width=5)
    for i, words in enumerate(w[1:]):
        x = 134+108*i
        s.rect(x, 186, 98, 40, PLANK, EDGE, 2, r=5)
        s.text(x+49, 212, words, bold=True, size=15)
        if i:
            s.line(x-10, 206, x, 206, EDGE, 6)
    s.path('M100 156 C116 170 112 204 134 206', stroke=EDGE, width=5)
    s.path('M556 206 C586 204 588 190 590 176', stroke=EDGE, width=5)
    s.poly([(596+(98 if i % 2 else 84)*cos(pi*i/12), 132+(48 if i % 2 else 38)*sin(pi*i/12)) for i in range(24)], '#fff', RED, 3)
    words = t['clash'].split(', ')
    s.text(596, 128, words[0], bold=True, size=14)
    s.text(596, 148, words[1], bold=True, size=14)


def roots(s, t, num):
    for x, words, lines, four in ((20, t['for2'], t['left'], False), (360, t['for4'], t['right'], True)):
        s.rect(x, 8, 320, 316, SAND, r=9)
        s.text(x+160, 36, words, bold=True)
        for i, line in enumerate(lines):
            y = 262-68*i
            last = four and i == 3
            if i and not last:
                s.line(x+160, y+40, x+160, y+68, EDGE, 7)
            if last:
                s.add(f'<g transform="rotate(-6 {x+160} {y+20})"><rect x="{x+60}" y="{y}" width="200" height="40" rx="5" fill="#fff" stroke="{RED}" stroke-width="3" stroke-dasharray="7 5"/>'
                      f'<text x="{x+160}" y="{y+26}" text-anchor="middle" font-size="17" font-weight="600" fill="{INK}">{line}</text></g>')
                s.text(x+160, y+62, t['nothing'], colour=RED, size=14)
            else:
                s.rect(x+60, y, 200, 40, PLANK, EDGE, 2, r=5)
                s.text(x+160, y+26, line, bold=True, size=17)


def lies(s, t, num):
    p, w = Stack(s), t['stack']
    p.put('claim', 350, 12, 330, *w[0], kind='top')
    p.put('bang', 270, 112, 330, *w[1], kind='hot')
    p.put('guest', 110, 214, 190, *w[2], kind='gone')
    p.put('low', 310, 214, 180, *w[3], kind='rock')
    p.put('even', 505, 214, 180, *w[4], kind='rock')
    p.put('rule', 610, 112, 150, *w[5], kind='rock')
    p.on('claim', 'bang')
    p.on('bang', 'guest', colour=RED)
    p.on('bang', 'low')
    s.path('M420 168 L480 214', stroke=EDGE, width=6)
    s.path('M490 68 L590 112', stroke=EDGE, width=6)
    p.draw()
    s.dot(200, 218, '#fff', 15)
    s.line(192, 210, 208, 226, RED, 4)
    s.line(208, 210, 192, 226, RED, 4)


PICTURES = [(frames, 296), (near, 210), (honest, 262), (roads, 240), (roots, 334), (lies, 284)]


def draw(lang, t, num):
    for n, (picture, high) in enumerate(PICTURES):
        s = Sheet(700, high)
        picture(s, t, num)
        s.save(f'{n+1:02d}', lang, t['titles'][n])


both(draw, TEXT)
