"""The seven pictures of F1 3.2: two piles, three numbers in pairs, the sum, the two banks, one letter for two piles, the tray, what lies on what."""
import runpy
from pathlib import Path

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both

B = runpy.run_path(str(Path(__file__).resolve().parent.parent/'bridge.py'))
Stack, cliff, grass, ponver, PLANK, EDGE = (B[k] for k in ('Stack', 'cliff', 'grass', 'ponver', 'PLANK', 'EDGE'))

TEXT = {
    'en': dict(
        three='3 pairs + 1', four='4 pairs + 1', zero='no pair, no spare', eight='k = 3, j = 4:   3 + 4 + 1 = 8 pairs', given='GIVEN', wanted='WANTED', integer='m + n = 2 · (an integer)',
        middle='2k + 1 + 2j + 1 = 2(k + j + 1)', one='The proof says:', in7='In the 7: k = 3', in9='In the 9: k = 4', out='left out',
        stack=[('m + n is even', 'the claim'), ('m + n = 2(k + j + 1)', None), ('m = 2k + 1', 'm is odd'), ('n = 2j + 1', 'n is odd'), ('"odd"', 'definition'), ('Arithmetic', 'of school'), ('"even"', 'definition')],
        titles=['Oliver with three pairs of planks and a spare one, Alice with four pairs and a spare one',
                'Six squares in three pairs, seven squares in three pairs and one alone, and an empty frame for zero',
                'Three pairs, four pairs, and in the middle a pair that is made of the two spares',
                'Two cliffs. On the left it is written what is given, on the right what is wanted, and a short plank joins them',
                'Three pairs and a spare, and four pairs and a spare. The fourth pair stands in a dashed frame',
                'Five rows of seven biscuits. The first four rows are paired upright, the last row side by side, one biscuit is alone',
                'The claim lies on the sum and on the definition of even. The sum lies on the two equations and on arithmetic, and these lie on the definition of odd']),
    'vi': dict(
        three='3 đôi + 1', four='4 đôi + 1', zero='không đôi, không lẻ', eight='k = 3, j = 4:   3 + 4 + 1 = 8 đôi', given='ĐÃ CHO', wanted='CẦN CÓ', integer='m + n = 2 · (số nguyên)',
        middle='2k + 1 + 2j + 1 = 2(k + j + 1)', one='Chứng minh viết:', in7='Trong số 7: k = 3', in9='Trong số 9: k = 4', out='bị bỏ sót',
        stack=[('m + n là số chẵn', 'điều cần chứng minh'), ('m + n = 2(k + j + 1)', None), ('m = 2k + 1', 'm là số lẻ'), ('n = 2j + 1', 'n là số lẻ'), ('"số lẻ"', 'định nghĩa'), ('Số học', 'ở trường'), ('"số chẵn"', 'định nghĩa')],
        titles=['Oliver có ba đôi ván và một tấm thừa, Alice có bốn đôi và một tấm thừa',
                'Sáu ô thành ba đôi, bảy ô thành ba đôi và một ô lẻ, và một khung trống cho số 0',
                'Ba đôi, bốn đôi, và ở giữa là đôi ghép từ hai tấm thừa',
                'Hai bờ vực. Bên trái ghi điều đã cho, bên phải ghi điều cần có, một tấm ván ngắn nối hai bên',
                'Ba đôi và một tấm thừa, bốn đôi và một tấm thừa. Đôi thứ tư nằm trong khung nét đứt',
                'Năm hàng, mỗi hàng bảy cái bánh. Bốn hàng đầu ghép dọc, hàng cuối ghép ngang, còn một cái lẻ',
                'Điều cần chứng minh nằm trên tổng và trên định nghĩa số chẵn. Tổng nằm trên hai đẳng thức và số học, hai đẳng thức nằm trên định nghĩa số lẻ']),
}
W, H = 24, 62


def plank(s, x, y, hot=False):
    s.rect(x, y, W-3, H, '#f6cfa8' if hot else PLANK, ORANGE if hot else EDGE, 2.5 if hot else 1.6, r=3)


def pile(s, x, y, n, spare=True, gap=14):
    """n pairs side by side, then the spare. Returns the right end."""
    for i in range(n):
        plank(s, x+i*(2*W+gap), y)
        plank(s, x+i*(2*W+gap)+W, y)
    x += n*(2*W+gap)
    if spare:
        plank(s, x, y, True)
        x += W
    return x


def two(s, t, num):
    grass(s, 10, 690, 152)
    s.add(person('oliver', 40, 150, 1, 1))
    end = pile(s, 82, 88, 3, gap=8)
    s.text((82+end)/2, 186, f'7 = {t["three"]}', bold=True)
    end = pile(s, 356, 88, 4, gap=8)
    s.text((356+end)/2, 186, f'9 = {t["four"]}', bold=True)
    s.add(person('alice', 652, 150, 1, -1))


def three(s, t, num):
    for x, n, words in ((60, 6, '6 = 2 · 3'), (265, 7, '7 = 2 · 3 + 1'), (470, 0, '0 = 2 · 0')):
        s.rect(x, 20, 170, 140, SAND, r=8)
        end = n//2
        for i in range(end):
            s.rect(x+16+38*i, 36, 28, 28, BLUE, opacity=.5, r=4)
            s.rect(x+16+38*i, 68, 28, 28, BLUE, opacity=.5, r=4)
            s.line(x+30+38*i, 50, x+30+38*i, 82, INK, 2)
        if n % 2:
            s.rect(x+16+38*end, 36, 28, 28, ORANGE, opacity=.7, r=4)
        s.text(x+85, 134, words if n else t['zero'], bold=bool(n), size=16)
        if not n:
            s.text(x+85, 80, words, bold=True)


def total(s, t, num):
    y = 60
    pile(s, 20, y, 3, False, gap=8)
    s.text(100, 40, '2k', bold=True)
    pile(s, 440, y, 4, False, gap=8)
    s.text(550, 40, '2j', bold=True)
    s.rect(290, y-14, 74, H+28, '#fff', ORANGE, 3, r=8)
    plank(s, 304, y, True)
    plank(s, 304+W, y, True)
    s.text(327, 36, '1 + 1', bold=True)
    s.arrow(212, y+H/2, 282, y+H/2, ORANGE)
    s.arrow(432, y+H/2, 372, y+H/2, ORANGE)
    s.text(350, 176, t['eight'], bold=True, size=19)


def banks(s, t, num):
    cliff(s, 10, 120, 210, 150)
    cliff(s, 480, 120, 210, 150, -1)
    grass(s, 10, 218, 119)
    grass(s, 482, 690, 119)
    s.text(106, 152, t['given'], bold=True)
    s.text(106, 182, 'm = 2k + 1', size=18)
    s.text(106, 210, 'n = 2j + 1', size=18)
    s.text(594, 152, t['wanted'], bold=True)
    s.text(590, 186, t['integer'], size=15)
    s.rect(196, 96, 308, 26, PLANK, EDGE, 2, r=3)
    s.text(350, 115, t['middle'], bold=True, size=16)
    s.add(ponver(60, 118, .7, 1, -20))
    s.add(person('alice', 640, 118, .75, -1))


def letter(s, t, num):
    s.text(20, 34, t['one'], at='start', bold=True)
    s.text(180, 34, 'm = 2k + 1,   n = 2k + 1', at='start', size=18)
    s.rect(20, 52, 300, 150, SAND, r=8)
    s.rect(340, 52, 340, 150, SAND, r=8)
    pile(s, 46, 70, 3)
    s.text(170, 172, t['in7'], bold=True)
    pile(s, 362, 70, 3, False)
    x = 362+3*(2*W+14)
    plank(s, x, 70)
    plank(s, x+W, 70)
    s.add(f'<rect x="{x-7}" y="62" width="{2*W+11}" height="{H+16}" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-dasharray="7 5"/>')
    plank(s, x+2*W+14, 70, True)
    s.text(450, 172, t['in9'], bold=True)
    s.text(x+W, 172, t['out'], colour=ORANGE, bold=True, size=15)


def tray(s, t, num):
    x, y, c = 150, 26, 50
    s.rect(x-18, y-14, 7*c+36, 5*c+28, '#f4efe4', GREY, 2, r=14)
    for j in range(7):
        for i in (0, 2):
            s.rect(x+j*c+5, y+i*c+5, c-10, 2*c-10, BLUE, r=18, opacity=.25)
    for j in (0, 2, 4):
        s.rect(x+j*c+5, y+4*c+5, 2*c-10, c-10, BLUE, r=18, opacity=.25)
    for i in range(5):
        for j in range(7):
            last = i == 4 and j == 6
            cx, cy = x+(j+.5)*c, y+(i+.5)*c
            s.add(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{"#f0a35e" if last else "#dcb27a"}" stroke="{ORANGE if last else EDGE}" stroke-width="{4 if last else 1.6}"/>')
            for a, b in ((-5, -4), (5, -2), (-1, 6)):
                s.add(f'<circle cx="{cx+a}" cy="{cy+b}" r="1.7" fill="{EDGE}"/>')
    s.text(x-34, y+2.5*c+6, '5', bold=True, size=20)
    s.text(x+3.5*c, y+5*c+42, '7', bold=True, size=20)
    s.add(cat(590, y+5*c+12, .9, look=-1))
    s.text(590, 120, '35 = 2 · 17 + 1', bold=True, size=18)


def lies(s, t, num):
    p, w = Stack(s), t['stack']
    p.put('claim', 350, 14, 280, *w[0], kind='top')
    p.put('sum', 300, 112, 300, *w[1], size=18)
    p.put('m', 120, 194, 170, *w[2])
    p.put('n', 330, 194, 170, *w[3])
    p.put('odd', 225, 292, 270, *w[4], kind='rock')
    p.put('ar', 460, 292, 130, *w[5], kind='rock')
    p.put('even', 618, 292, 140, *w[6], kind='rock')
    p.on('claim', 'sum')
    p.on('sum', 'm', 'n')
    p.on('m', 'odd')
    p.on('n', 'odd')
    s.path('M432 152 L460 292', stroke=EDGE, width=6)
    s.path('M470 70 L618 292', stroke=EDGE, width=6)
    p.draw()


PICTURES = [(two, 204), (three, 176), (total, 194), (banks, 286), (letter, 216), (tray, 336), (lies, 362)]


def draw(lang, t, num):
    for n, (picture, high) in enumerate(PICTURES):
        s = Sheet(700, high)
        picture(s, t, num)
        s.save(f'{n+1:02d}', lang, t['titles'][n])


both(draw, TEXT)
