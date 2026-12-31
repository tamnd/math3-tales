"""The six pictures of F1 3.6: plank 40, the square of 1681 tiles, four rooms, the values below 41 times 41, the suspects, what lies on what."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import AT_DOOR, value

B = runpy.run_path(str(Path(__file__).resolve().parent.parent/'bridge.py'))
Stack, cliff, PLANK, EDGE, STONE, DARK = (B[k] for k in ('Stack', 'cliff', 'PLANK', 'EDGE', 'STONE', 'DARK'))
RED = '#c62828'

TEXT = {
    'en': dict(
        banner=['FORTY GOOD PLANKS', 'AND THE REST AS GOOD'], square=['40 rows of 40', 'one more column of 40', 'one more row of 41', '41 · 41 = 1681'], odd='odd', even='not odd', prime='prime', comp='not prime',
        room=['keeps the promise', 'breaks it', 'was promised nothing', 'was promised nothing'], line='41 · 41 = 1681', plank='number n of the plank', val='n² + n + 41', no='no prime divisor below 41',
        sus=['−3', '0', '½', '3 and 4'], says=['5 + (−3) > 5 ?', '2 · 0 > 0 ?', '½ · ½ ≥ ½ ?', '5 = 3 + 4 ?'], good='good for 1, 2, 3',
        stack=[('Not all are prime', 'the big claim is refuted'), ('0 to 39: all prime', 'the smaller claim'), ('Plank 40', '1681 = 41 · 41'), ('No prime up to 37', 'divides n² + n + 41'), ('Below 41 · 41', 'one factor is below 41')],
        titles=['Four planks with the numbers 37 to 40. The one with 40 hangs open, and Oliver hangs on a rope below it with his banner',
                'A square of 40 by 40 with one more column of 40 and one more row of 41 makes a square of 41 by 41',
                'Four rooms: 7 is odd and prime, 9 is odd and not prime, 2 and 4 are not odd. Only the room with 9 is red',
                'The values of n squared plus n plus 41 rise and reach the line 1681 exactly at n equal to 40',
                'A number line with minus 3, zero, one half, and 3 and 4. Each has a claim that it brings down',
                'The refutation lies on plank 40. Beside it the smaller claim lies on two reasons']),
    'vi': dict(
        banner=['BỐN MƯƠI TẤM VÁN TỐT', 'CÁC TẤM SAU CŨNG TỐT'], square=['40 hàng, mỗi hàng 40', 'thêm một cột 40', 'thêm một hàng 41', '41 · 41 = 1681'], odd='lẻ', even='không lẻ', prime='nguyên tố', comp='không nguyên tố',
        room=['giữ lời hứa', 'làm vỡ lời hứa', 'không được hứa gì', 'không được hứa gì'], line='41 · 41 = 1681', plank='số n của tấm ván', val='n² + n + 41', no='không có ước nguyên tố dưới 41',
        sus=['−3', '0', '½', '3 và 4'], says=['5 + (−3) > 5 ?', '2 · 0 > 0 ?', '½ · ½ ≥ ½ ?', '5 = 3 + 4 ?'], good='ổn với 1, 2, 3',
        stack=[('Có số không nguyên tố', 'câu lớn đã bị bác bỏ'), ('0 đến 39: đều nguyên tố', 'câu nhỏ hơn'), ('Tấm số 40', '1681 = 41 · 41'), ('Số nguyên tố đến 37', 'không là ước của số nào'), ('Dưới 41 · 41', 'một thừa số dưới 41')],
        titles=['Bốn tấm ván số 37 đến 40. Tấm 40 mở ra, và Oliver treo trên dây ở bên dưới cùng tấm biểu ngữ',
                'Hình vuông 40 nhân 40 thêm một cột 40 và một hàng 41 thành hình vuông 41 nhân 41',
                'Bốn căn phòng: 7 lẻ và nguyên tố, 9 lẻ và không nguyên tố, 2 và 4 không lẻ. Chỉ phòng có số 9 màu đỏ',
                'Các giá trị n bình cộng n cộng 41 tăng dần và chạm vạch 1681 đúng ở n bằng 40',
                'Trục số với âm 3, số 0, một nửa, và 3 với 4. Mỗi chỗ có một câu bị nó làm đổ',
                'Câu bác bỏ nằm trên tấm 40. Bên cạnh, câu nhỏ hơn nằm trên hai lý do']),
}


def fall(s, t, num):
    for i, n in enumerate((37, 38, 39)):
        x = 14+134*i
        s.rect(x, 74, 126, 44, PLANK, EDGE, 2.5, r=5)
        s.text(x+63, 94, f'n = {n}', bold=True)
        s.text(x+63, 111, str(value(n)), size=14)
    s.line(12, 126, 416, 126, EDGE, 8)
    s.add(f'<g transform="rotate(68 420 78)"><rect x="420" y="74" width="126" height="44" rx="5" fill="{PLANK}" stroke="{RED}" stroke-width="3"/></g>')
    s.text(476, 118, 'n = 40', bold=True, at='start', colour=RED)
    s.text(476, 138, '1681', at='start', colour=RED, size=15)
    s.line(300, 24, 300, 74, EDGE, 8)
    s.path('M300 28 C420 14 560 24 594 60 L594 214', stroke='#8a6a3d', width=4)
    s.add(person('oliver', 594, 318, 1.05, -1, 35))
    s.rect(362, 216, 196, 58, '#fff', ORANGE, 3, r=4)
    size = 13.5
    s.text(460, 241, t['banner'][0], bold=True, size=size)
    s.text(460, 262, t['banner'][1], bold=True, size=size)
    s.path('M10 332 C120 320 200 342 330 332 C460 322 560 342 690 332', stroke=BLUE, width=4)


def square(s, t, num):
    u, x0, y0 = 6, 40, 14
    s.rect(x0, y0, 40*u, 40*u, '#dfe9f5')
    for i in range(1, 40):
        s.line(x0+i*u, y0, x0+i*u, y0+40*u, '#c3d3e6', .6)
        s.line(x0, y0+i*u, x0+40*u, y0+i*u, '#c3d3e6', .6)
    s.rect(x0, y0, 40*u, 40*u, 'none', '#2a6fbb', 2.5)
    s.rect(x0+40*u+3, y0, u+3, 40*u, ORANGE, INK, 1)
    s.rect(x0, y0+40*u+3, 41*u+6, u+3, '#7d9a5e', INK, 1)
    s.text(x0+20*u, y0+20*u+8, '40 · 40', bold=True, size=24)
    for i, (words, colour) in enumerate(zip(t['square'][:3], ('#dfe9f5', ORANGE, '#7d9a5e'), strict=True)):
        s.rect(370, 40+46*i, 26, 26, colour, INK, 1.5)
        s.text(410, 60+46*i, words, at='start', bold=True, size=17)
    s.rect(370, 190, 300, 50, SAND, r=8)
    s.text(520, 222, t['square'][3], bold=True, size=20)


def rooms(s, t, num):
    n = dict((k, (a, b)) for k, a, b in AT_DOOR)
    for col, words in ((0, t['prime']), (1, t['comp'])):
        s.text(280+240*col, 26, words, bold=True, size=17)
    for row, words in ((0, t['odd']), (1, t['even'])):
        s.text(136, 100+112*row, words, at='end', bold=True, size=17)
    for k, col, row, words in ((7, 0, 0, t['room'][0]), (9, 1, 0, t['room'][1]), (2, 0, 1, t['room'][2]), (4, 1, 1, t['room'][3])):
        x, y, bad = 166+240*col, 40+112*row, n[k] == (True, False)
        s.rect(x, y, 228, 102, '#fbe3e0' if bad else '#eef4ea' if k == 7 else '#f3f2ee', RED if bad else DARK, 4 if bad else 2, r=8)
        s.text(x+114, y+50, str(k), bold=True, size=34)
        s.text(x+114, y+84, words, bold=bad, size=16)


def rise(s, t, num):
    def at(n, v):
        return 90+13.6*n, 268-v*.125
    s.rect(90, at(0, 1681)[1], 580, 268-at(0, 1681)[1], '#eef4ea')
    s.arrow(90, 268, 684, 268, INK, 2)
    s.arrow(90, 268, 90, 16, INK, 2)
    for n in range(0, 41, 10):
        x, y = at(n, 0)
        s.line(x, y-4, x, y+4, INK, 2)
        s.text(x, y+22, str(n))
    s.text(380, 314, t['plank'], bold=True)
    s.text(104, 28, t['val'], at='start', bold=True)
    y = at(0, 1681)[1]
    s.line(90, y, 670, y, RED, 2.5, '8 5')
    s.text(300, y-10, t['line'], bold=True, colour=RED)
    for n in range(42):
        s.dot(*at(n, value(n)), RED if n > 39 else BLUE, 6 if n > 39 else 4)
    s.text(230, 130, t['no'], bold=True, colour='#4d6b30')
    x, y = at(40, 1681)
    s.line(x, y+8, x, 264, RED, 1.5, '4 4')


def suspects(s, t, num):
    def at(v):
        return 270+76*v
    s.arrow(14, 168, 690, 168, INK, 2.5)
    for v in range(-3, 6):
        if at(v) < 680:
            s.line(at(v), 161, at(v), 175, INK, 2)
    for v in (1, 2, 5):
        s.text(at(v), 196, str(v), colour=GREY)
    for v, words, claim, up in ((-3, t['sus'][0], t['says'][0], 1), (0, t['sus'][1], t['says'][1], 0), (.5, t['sus'][2], t['says'][2], 1), (3.5, t['sus'][3], t['says'][3], 0)):
        x = at(v)
        cx = max(100, x)
        if up:
            s.line(x, 160, x, 88, RED, 2.5)
            s.rect(cx-84, 48, 168, 40, '#fbe3e0', RED, 2, r=6)
            s.text(cx, 74, claim, bold=True)
        else:
            s.line(x, 208, x, 240, RED, 2.5)
            s.rect(cx-84, 240, 168, 40, '#fbe3e0', RED, 2, r=6)
            s.text(cx, 266, claim, bold=True)
        for w in ((3, 4) if v == 3.5 else (v,)):
            s.dot(at(w), 168, RED, 7)
            if w in (3, 4):
                s.text(at(w), 196, str(w), bold=True)
        if v != 3.5:
            s.text(x+(8 if v == .5 else 0), 200 if v != .5 else 150, words, bold=True, at='start' if v == .5 else 'middle', size=17)
    s.path(f'M{at(3)} 206 L{at(3.5)} 222 L{at(4)} 206', stroke=RED, width=2.5)


def lies(s, t, num):
    p, w = Stack(s), t['stack']
    p.put('big', 130, 40, 230, *w[0], kind='top')
    p.put('forty', 130, 168, 200, *w[2], kind='hot')
    p.put('small', 480, 40, 400, *w[1], kind='top')
    p.put('none', 372, 168, 200, *w[3])
    p.put('below', 588, 168, 200, *w[4])
    p.on('big', 'forty')
    p.on('small', 'none', 'below')
    p.draw()
    s.line(258, 14, 258, 250, GREY, 2, '7 6')


PICTURES = [(fall, 346), (square, 280), (rooms, 262), (rise, 326), (suspects, 292), (lies, 240)]


def draw(lang, t, num):
    for n, (picture, high) in enumerate(PICTURES):
        s = Sheet(700, high)
        picture(s, t, num)
        s.save(f'{n+1:02d}', lang, t['titles'][n])


both(draw, TEXT)
