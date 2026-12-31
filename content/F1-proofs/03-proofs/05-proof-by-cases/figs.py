"""The six pictures of F1 3.5: the fork, the two ways to lay bundles, the last digits, the quiet zero, a square of 25 tiles, what lies on what."""
import runpy
from pathlib import Path

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LAST

B = runpy.run_path(str(Path(__file__).resolve().parent.parent/'bridge.py'))
Stack, grass, PLANK, EDGE = (B[k] for k in ('Stack', 'grass', 'PLANK', 'EDGE'))
RED, ROAD = '#c62828', '#e6d3ad'

TEXT = {
    'en': dict(
        even='EVEN', odd='ODD', door='n(n + 1) is even', rows4='4 rows of 5: 10 bundles', rows5='5 rows of 6: 15 bundles', last='last digit of n', lastsq='last digit of n²',
        neg='n negative', pos='n positive', arrive='n² is positive', zero='and I?', one='1 tile', plat='3 bundles = 6 tiles', sum='25 = 4 · 3 · 2 + 1 = 8 · 3 + 1',
        stack=[('n(n + 1) is even', 'for each integer n'), ('Even road', 'n = 2k'), ('No third sort', 'each integer is even or odd'), ('Odd road', 'n = 2k + 1'), ('Even and odd', 'definitions of 3.2'), ('Division by 2', 'on trust, Chapter 8')],
        titles=['A road divides at a sign with the arms even and odd. The two roads meet again at one door. Oliver sits on a chair and the cat beside him',
                'Four rows of five planks with bundles that stand across two rows, and five rows of six planks with bundles inside the rows',
                'Arrows from the ten digits to the last digits of their squares. Nothing arrives at 2, 3, 7 and 8',
                'A road for negative numbers and a road for positive numbers go to one door. Between them stands zero without a road',
                'A square of five by five tiles around a middle tile, divided into four platforms of two by three, each with three bundles',
                'The theorem lies on the even road, on the odd road, and on the plank that there is no third sort']),
    'vi': dict(
        even='CHẴN', odd='LẺ', door='n(n + 1) chẵn', rows4='4 hàng, mỗi hàng 5: 10 bó', rows5='5 hàng, mỗi hàng 6: 15 bó', last='chữ số tận cùng của n', lastsq='chữ số tận cùng của n²',
        neg='n âm', pos='n dương', arrive='n² dương', zero='còn tôi?', one='1 tấm', plat='3 bó = 6 tấm', sum='25 = 4 · 3 · 2 + 1 = 8 · 3 + 1',
        stack=[('n(n + 1) chẵn', 'với mỗi số nguyên n'), ('Đường chẵn', 'n = 2k'), ('Không có loại thứ ba', 'số nguyên nào cũng chẵn hoặc lẻ'), ('Đường lẻ', 'n = 2k + 1'), ('Chẵn và lẻ', 'định nghĩa ở 3.2'), ('Chia cho 2', 'tạm tin, Chương 8')],
        titles=['Đường chia đôi ở tấm biển có hai cánh chẵn và lẻ. Hai con đường gặp lại nhau ở một cửa. Oliver ngồi ghế, bên cạnh là con mèo',
                'Bốn hàng năm tấm với các bó vắt qua hai hàng, và năm hàng sáu tấm với các bó nằm trong hàng',
                'Mũi tên từ mười chữ số đến chữ số tận cùng của bình phương. Không có gì đến 2, 3, 7 và 8',
                'Đường cho số âm và đường cho số dương cùng đến một cửa. Ở giữa là số 0, không có đường',
                'Hình vuông năm nhân năm tấm lát quanh một tấm ở giữa, chia thành bốn đoạn hai nhân ba, mỗi đoạn ba bó',
                'Định lý nằm trên đường chẵn, trên đường lẻ, và trên tấm ván nói không có loại thứ ba']),
}


def way(s, d):
    s.path(d, stroke=EDGE, width=26)
    s.path(d, stroke=ROAD, width=21)


def door(s, x, y, words):
    s.rect(x-34, y-86, 68, 86, '#7b4a2b', EDGE, 3, r=8)
    s.dot(x+20, y-42, ORANGE, 5)
    s.text(x, y-100, words, bold=True, size=17)


def fork(s, t, num):
    way(s, 'M20 170 L250 170 C330 170 340 70 430 70 C520 70 530 162 600 166')
    way(s, 'M250 170 C330 170 340 262 430 262 C520 262 530 172 600 168')
    door(s, 622, 200, t['door'])
    s.line(352, 222, 352, 126, EDGE, 9)
    for y, turn, words in ((150, -20, t['even']), (184, 20, t['odd'])):
        s.add(f'<g transform="translate(352 {y}) rotate({turn})">')
        s.poly([(-8, -15), (88, -15), (103, 0), (88, 15), (-8, 15)], PLANK, EDGE, 2.5)
        s.text(42, 6, words, bold=True, size=17)
        s.add('</g>')
    s.add(person('oliver', 130, 252, 1.05, 1, -30))
    for a in ((106, 214, 152, 214), (110, 214, 146, 258), (146, 214, 110, 258), (106, 214, 100, 170)):
        s.line(*a, colour='#6a6f7a', width=4)
    s.add(cat(206, 254, .8, 1))
    s.dot(486, 81, INK, 5.5)
    s.dot(474, 76, RED, 10)
    s.line(465, 72, 483, 80, INK, 2)
    for x, y in ((476, 70), (469, 79), (479, 83)):
        s.dot(x, y, INK, 2.2)
    s.text(440, 44, 'n = 2k', bold=True, italic=True)
    s.text(440, 296, 'n = 2k + 1', bold=True, italic=True)


def lay(s, t, num):
    u = 40
    for x0, rows, cols, words in ((50, 4, 5, t['rows4']), (400, 5, 6, t['rows5'])):
        y0 = 50 if rows == 5 else 70
        for i in range(rows):
            for j in range(cols):
                s.rect(x0+j*u, y0+i*u, u, u, PLANK, '#d3bb8c', 1)
        if rows == 4:
            bundles = [(j, i, 1, 2) for i in (0, 2) for j in range(5)]
        else:
            bundles = [(j, i, 2, 1) for i in range(5) for j in (0, 2, 4)]
        for j, i, w, h in bundles:
            s.rect(x0+j*u+4, y0+i*u+4, w*u-8, h*u-8, 'none', BLUE if rows == 4 else ORANGE, 3.5, r=7)
        s.text(x0+cols*u/2, 278, words, bold=True)
        s.text(x0+cols*u/2, y0-14, 'n = 4' if rows == 4 else 'n = 5', bold=True, italic=True)


def digits(s, t, num):
    s.text(350, 26, t['last'], bold=True)
    s.text(350, 262, t['lastsq'], bold=True)
    x = [62+64*i for i in range(10)]
    hit = {d for *_, d in LAST}
    for b, _, d in LAST:
        s.arrow(x[b], 76, x[d], 198, BLUE if b <= 5 else ORANGE, 3)
    for b in range(10):
        s.dot(x[b], 58, PLANK, 18)
        s.ring(x[b], 58, 18, None, EDGE, 2, '')
        s.text(x[b], 64, str(b), bold=True, size=18)
        if b in hit:
            s.dot(x[b], 218, '#dfe9f5', 18)
            s.ring(x[b], 218, 18, None, '#2a6fbb', 2.5, '')
            s.text(x[b], 224, str(b), bold=True, size=18)
        else:
            s.add(f'<circle cx="{x[b]}" cy="218" r="18" fill="#fff" stroke="{GREY}" stroke-width="2" stroke-dasharray="5 4"/>')
            s.text(x[b], 224, str(b), colour=GREY, size=18)


def quiet(s, t, num):
    way(s, 'M40 206 C150 206 180 140 324 122')
    way(s, 'M660 206 C550 206 520 140 376 122')
    door(s, 350, 148, t['arrive'])
    s.text(110, 162, t['neg'], bold=True, size=17)
    s.text(590, 162, t['pos'], bold=True, size=17)
    for i, v in enumerate((-3, -2, -1)):
        s.dot(60+64*i, 246, PLANK, 20)
        s.ring(60+64*i, 246, 20, None, EDGE, 2, '')
        s.text(60+64*i, 252, f'−{-v}', bold=True, size=17)
    for i, v in enumerate((1, 2, 3)):
        s.dot(512+64*i, 246, PLANK, 20)
        s.ring(512+64*i, 246, 20, None, EDGE, 2, '')
        s.text(512+64*i, 252, str(v), bold=True, size=17)
    s.dot(350, 246, '#fff', 26)
    s.ring(350, 246, 26, None, RED, 3.5, '')
    s.text(350, 254, '0', bold=True, size=24)
    s.text(350, 204, t['zero'], bold=True, italic=True, colour=RED, size=18)
    grass(s, 20, 680, 284)


def eight(s, t, num):
    u, x0, y0 = 46, 60, 16
    parts = [(0, 0, 3, 2, '#dfe9f5'), (3, 0, 2, 3, '#f7e3cd'), (2, 3, 3, 2, '#dfe9f5'), (0, 2, 2, 3, '#f7e3cd')]
    for j, i, w, h, fill in parts:
        s.rect(x0+j*u, y0+i*u, w*u, h*u, fill, INK, 3)
        for a in range(3):
            if w == 3:
                s.rect(x0+(j+a)*u+6, y0+i*u+6, u-12, 2*u-12, 'none', BLUE, 3, r=6)
            else:
                s.rect(x0+j*u+6, y0+(i+a)*u+6, 2*u-12, u-12, 'none', ORANGE, 3, r=6)
    s.rect(x0+2*u, y0+2*u, u, u, INK, INK, 3)
    s.text(x0+2.5*u, y0+2.5*u+7, '1', bold=True, size=20, colour='#fff')
    s.rect(370, 40, 3*22, 2*22, '#dfe9f5', INK, 2.5)
    s.text(452, 68, t['plat'], at='start', bold=True, size=17)
    s.rect(392, 112, 22, 22, INK, INK, 2)
    s.text(452, 129, t['one'], at='start', bold=True, size=17)
    s.rect(350, 172, 320, 50, SAND, r=8)
    s.text(510, 203, t['sum'], bold=True, size=18)


def lies(s, t, num):
    p, w = Stack(s), t['stack']
    p.put('claim', 350, 12, 620, *w[0], kind='top')
    p.put('even', 120, 116, 180, *w[1])
    p.put('odd', 330, 116, 180, *w[3])
    p.put('all', 560, 116, 250, *w[2], kind='hot')
    p.put('def', 225, 222, 390, *w[4], kind='rock')
    p.put('div', 560, 222, 250, *w[5], kind='rock')
    p.on('claim', 'even', 'odd', 'all')
    p.on('even', 'def')
    p.on('odd', 'def')
    p.on('all', 'div')
    p.draw()


PICTURES = [(fork, 306), (lay, 292), (digits, 276), (quiet, 294), (eight, 262), (lies, 290)]


def draw(lang, t, num):
    for n, (picture, high) in enumerate(PICTURES):
        s = Sheet(700, high)
        picture(s, t, num)
        s.save(f'{n+1:02d}', lang, t['titles'][n])


both(draw, TEXT)
