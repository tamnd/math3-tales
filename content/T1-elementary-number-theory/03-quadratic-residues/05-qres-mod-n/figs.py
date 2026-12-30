"""The pictures of T1 3.5: four goats at gate 15, the table of 77 numbers, one shut side, the lift, the powers of 2, the square and the four callers."""
import runpy
from math import gcd
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import callers

CAVE = runpy.run_path(str(Path(__file__).resolve().parent.parent/'cave.py'))
gunn, goat, gate, chip = (CAVE[k] for k in ('gunn', 'goat', 'gate', 'chip'))

TEXT = {
    'en': {
        'titles': ['Four goats in front of gate 15 and two bowls of salt', 'The numbers from 0 to 76 by their remainders by 7 and by 11', 'The two sides of gate 5 in the hall of 77',
                   'The five candidates above the caller 2', 'The callers of gate 1 in five halls', 'The square with the side 2x + 3', 'The four callers of gate 15 and their differences', 'The steps of the tale'],
        'hall': 'the hall of 77', 'by': 'by', 'and': 'and', 'side': 'hall of', 'shut': 'shut', 'open': 'open', 'down': 'hall of 5', 'up': 'hall of 25', 'sq': 'square',
        'gone': '9 small squares, take away 5', 'left': 'What is left is 4(x² + 3x + 1).', 'pair': 'a pair: the sum is 77', 'diff': 'difference', 'share': 'shares',
        'road': [('Two sides', 'right in both halls at once'), ('One shut side', 'nobody comes'), ('Lifting', 'one of five is right'),
                 ('The prime 2', 'four callers from 8 on'), ('A whole square', 'every equation of degree two'), ('Four callers', 'they give the factors')],
    },
    'vi': {
        'titles': ['Bốn con dê trước cổng 15 và hai bát muối', 'Các số từ 0 đến 76 xếp theo số dư khi chia cho 7 và cho 11', 'Hai bên của cổng 5 trong gian 77',
                   'Năm ứng viên phía trên người gọi 2', 'Những người gọi được cổng 1 trong năm gian', 'Hình vuông cạnh 2x + 3', 'Bốn người gọi được cổng 15 và các hiệu', 'Các bước của câu chuyện'],
        'hall': 'gian 77', 'by': 'chia cho', 'and': 'và', 'side': 'gian', 'shut': 'đóng', 'open': 'mở', 'down': 'gian 5', 'up': 'gian 25', 'sq': 'bình phương',
        'gone': '9 ô vuông nhỏ, bớt đi 5', 'left': 'Phần còn lại là 4(x² + 3x + 1).', 'pair': 'một đôi: tổng là 77', 'diff': 'hiệu', 'share': 'ước chung',
        'road': [('Hai bên', 'đúng ở cả hai gian'), ('Một bên đóng', 'không ai đến'), ('Nâng nghiệm', 'năm ứng viên, một đúng'),
                 ('Số nguyên tố 2', 'từ gian 8 có bốn người'), ('Đưa về bình phương', 'mọi phương trình bậc hai'), ('Bốn người gọi', 'để lộ các thừa số')],
    },
}


def morning(t):
    s = Sheet(700, 270)
    s.line(14, 246, 686, 246, INK, 2)
    s.text(76, 40, t['hall'], bold=True)
    gate(s, 40, 124, 15, True, 78, 118)
    for x, k, n, c in ((206, .92, 13, '#cbb497'), (306, .92, 64, '#f4efe3'), (420, .92, 20, '#8f8172'), (510, .92, 57, '#e0c9a6')):
        s.add(goat(x, 246, k, -1, c))
        s.add(f'<circle cx="{x-20*k:.0f}" cy="{246-24*k:.0f}" r="13" fill="#f3d27a" stroke="{INK}" stroke-width="1.4"/>')
        s.text(x-20*k, 251-24*k, n, size=14, bold=True)
    for x in (156, 256):
        s.path(f'M{x-15} 230 H{x+15} Q{x+12} 246 {x} 246 Q{x-12} 246 {x-15} 230 Z', '#6d8fa8', INK, 1.4)
        s.path(f'M{x-12} 230 Q{x} 218 {x+12} 230 Z', '#fff', INK, 1.2)
    s.add(gunn(580, 246, 1, -1, 40), person('oliver', 646, 246, 1.05, -1, -10))
    return s


def table(t):
    s = Sheet(700, 292)
    w, h, x0, y0 = 49, 29, 140, 58
    s.text(x0+w*5.5, 22, f"{t['by']} 11", bold=True)
    s.text(12, y0+h*3.5+5, f"{t['by']} 7", at='start', bold=True)
    for c in range(11):
        s.text(x0+w*(c+.5), 48, c, BLUE if c in (2, 9) else GREY, bold=c in (2, 9))
    for r in range(7):
        s.text(x0-20, y0+h*(r+.5)+5, r, BLUE if r in (1, 6) else GREY, bold=r in (1, 6))
    for n in range(77):
        r, c = n % 7, n % 11
        both_ = (r in (1, 6))+(c in (2, 9))
        s.rect(x0+w*c, y0+h*r, w, h, ('#fff', '#d5e2f1', BLUE)[both_], GREY, 1)
        s.text(x0+w*(c+.5), y0+h*(r+.5)+5.5, n, '#fff' if both_ == 2 else INK, bold=both_ == 2, size=15)
    return s


def sides(t):
    s = Sheet(700, 190)
    for x, n, ok in ((70, 7, False), (270, 11, True), (520, 77, False)):
        s.text(x+30, 24, f"{t['side']} {n}", bold=True)
        gate(s, x, 62, 5, ok, 60, 80)
        s.text(x+30, 176, t['open' if ok else 'shut'])
    s.text(200, 108, t['and'], size=20)
    s.arrow(372, 102, 474, 102, INK, 2.5)
    return s


def lift(t):
    s = Sheet(700, 270)
    s.text(20, 66, t['up'], at='start', bold=True)
    s.text(20, 100, t['sq'], at='start', size=14)
    s.text(20, 226, t['down'], at='start', bold=True)
    xs = [190+i*110 for i in range(5)]
    for i, x in enumerate(xs):
        v, hot = 2+5*i, i == 1
        s.line(xs[2], 201, x, 116, BLUE if hot else GREY, 3 if hot else 1.5, '' if hot else '5 4')
        chip(s, x, 60, v, hot, 20)
        s.text(x, 104, v*v % 25, BLUE if hot else INK, bold=hot)
    for i, x in enumerate(xs):
        chip(s, x, 221, i, i == 2, 20)
        s.text(x, 262, i*i % 5, BLUE if i == 2 else INK, bold=i == 2)
    s.text(20, 262, t['sq'], at='start', size=14)
    return s


def powers(t):
    s = Sheet(700, 226)
    for i, n in enumerate((2, 4, 8, 16, 32)):
        y, w = 14+i*42, 560/n
        s.text(20, y+21, f"{t['side']} {n}", at='start', bold=True)
        for k in range(n):
            hot = k in callers(1, n)
            s.rect(116+k*w, y, w, 30, BLUE if hot else PALE if k % 2 else '#fff', GREY, 1)
            if hot:
                s.text(116+(k+.5)*w, y+20.5, k, '#fff', bold=True, size=14)
    return s


def square(t):
    s = Sheet(700, 268)
    x0, y0, a, b = 60, 44, 126, 72
    for x, y, w, h, words, fill in ((x0, y0, a, a, '4x²', '#d5e2f1'), (x0+a, y0, b, a, '6x', SAND), (x0, y0+a, a, b, '6x', SAND)):
        s.rect(x, y, w, h, fill, INK, 1.8)
        s.text(x+w/2, y+h/2+7, words, bold=True, size=20)
    for i in range(9):
        x, y = x0+a+(i % 3)*24, y0+a+(i//3)*24
        s.rect(x, y, 24, 24, '#fff' if i > 4 else ORANGE, INK, 1.2)
        if i < 5:
            s.line(x+5, y+5, x+19, y+19, '#fff', 2.5)
            s.line(x+19, y+5, x+5, y+19, '#fff', 2.5)
    for v, w in ((x0+a/2, '2x'), (x0+a+b/2, '3')):
        s.text(v, y0-14, w)
    s.text(x0-24, y0+a/2+5, '2x')
    s.text(x0-24, y0+a+b/2+5, '3')
    s.text(300, 96, '(2x + 3)² = 4x² + 12x + 9', at='start', bold=True)
    s.arrow(296, 202, 264, 202, INK, 2)
    s.text(304, 207, t['gone'], at='start')
    s.text(300, 140, t['left'], at='start')
    return s


def four(t):
    s = Sheet(700, 300)
    at = {57: (200, 52), 64: (500, 52), 13: (200, 246), 20: (500, 246)}
    for a, b in ((57, 20), (13, 64)):
        s.line(*at[a], *at[b], GREY, 2, '7 6')
    s.rect(256, 132, 188, 34, '#fff')
    s.text(350, 154, t['pair'], GREY)
    for a, b in ((57, 64), (13, 20), (13, 57), (20, 64)):
        s.line(*at[a], *at[b], ORANGE, 3)
        d, g = abs(a-b), gcd(a-b, 77)
        words = f"{t['diff']} {d}", f"{t['share']} {g}"
        if d == 7:
            s.text(350, at[a][1]+(-14 if a == 57 else 26), ', '.join(words))
        else:
            x, side = at[a][0]+(-16 if a == 13 else 16), 'end' if a == 13 else 'start'
            s.text(x, 144, words[0], at=side)
            s.text(x, 166, words[1], at=side)
    for n, (x, y) in at.items():
        chip(s, x, y, n, True, 24, 19)
    return s


def draw(lang, t, num):
    for i, f in enumerate((morning, table, sides, lift, powers, square, four)):
        f(t).save(f'{i+1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
