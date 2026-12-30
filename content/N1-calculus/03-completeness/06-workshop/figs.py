"""The pictures of the workshop of N1 Chapter 3: the fork at bell 5 and at bell 10, ten cards, the strip, four centimetres in pieces."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CARDS, fold, marks, runs

BRASS, PAPER, GREEN = '#c79a3b', '#f4ecd6', '#4d7c5a'
TEXT = {
    'en': dict(titles=['A fork of ten centimetres on the late marks of lock one, from bell 5 and from bell 10', 'Ten cards, each with the length of its longest rising and falling run',
                       'A strip of thirty centimetres and three rounds of folding', 'Four centimetres filled with pieces of 3, 0.75 and 0.1875'],
               start='from bell {}', no='The fork does not fit.', yes='The fork fits.', up='longest rising', down='longest falling', first='guess', second='round {}', goal='one third'),
    'vi': dict(titles=['Nĩa mười xentimét áp vào các vạch về sau của âu thứ nhất, từ hồi 5 và từ hồi 10', 'Mười lá bài, mỗi lá ghi độ dài dãy tăng và dãy giảm dài nhất kết thúc ở đó',
                       'Dải giấy ba mươi xentimét và ba lượt gấp', 'Bốn xentimét được lấp bằng các khúc 3; 0,75 và 0,1875'],
               start='từ hồi {}', no='Nĩa không vừa.', yes='Nĩa vừa.', up='dài nhất, tăng', down='dài nhất, giảm', first='đoán', second='lượt {}', goal='một phần ba'),
}


def fork(s, lang, t, num):
    row = marks('one', 1000)
    for j, n in enumerate((5, 10)):
        x0, low, high = 34 + 340 * j, 206, 116
        y = lambda v: low - (v - row[n]) * (low - high) / .1
        s.rect(x0 + 26, high, 270, low - high, BRASS, opacity=.18)
        for h in (low, high):
            s.line(x0, h, x0 + 296, h, BRASS, 5)
        s.line(x0, low, x0, high, BRASS, 5)
        s.line(x0 - 22, (low + high) / 2, x0, (low + high) / 2, BRASS, 9)
        s.text(x0 + 10, (low + high) / 2 + 6, '10 cm', at='start', size=17)
        for k in range(20):
            v = row[n + k]
            s.dot(x0 + 78 + 11 * k, y(v), ORANGE if v - row[n] >= .1 else BLUE, 4.5)
        for k in (0, 5, 10, 15):
            s.text(x0 + 78 + 11 * k, 230, n + k, GREY, size=16)
        s.text(x0 + 148, 30, t['start'].format(n), bold=True, size=18)
        s.text(x0 + 148, 262, t['no' if n == 5 else 'yes'], bold=True, size=18)


def cards(s, lang, t, num):
    for i, (c, (up, down)) in enumerate(zip(CARDS, runs(CARDS), strict=True)):
        x, chosen = 126 + 55 * i, c in (1, 2, 6, 8)
        y = 40 - (10 if chosen else 0)
        s.rect(x, y, 48, 70, '#fff', BLUE if chosen else INK, 3.5 if chosen else 1.5, 6)
        s.text(x + 24, y + 45, c, BLUE if chosen else INK, bold=True, size=27)
        s.text(x + 24, 146, up, GREEN, bold=True, size=20)
        s.text(x + 24, 178, down, '#a85000', bold=True, size=20)
    s.text(114, 146, t['up'], GREEN, at='end', size=15)
    s.text(114, 178, t['down'], '#a85000', at='end', size=15)


def strip(s, lang, t, num):
    x, m = (lambda v: 100 + 19 * float(v)), 14
    s.line(x(10), 34, x(10), 262, GREEN, 2, '6 5')
    s.text(x(10), 24, t['goal'], GREEN, bold=True, size=17)
    for i in range(4):
        y = 48 + 56 * i
        s.rect(x(0), y, 570, 26, PAPER, INK, 1.5)
        s.text(88, y + 19, t['first'] if i == 0 else t['second'].format(i), at='end', size=17)
        if i:
            crease, new = fold(m)
            s.line(x(crease), y, x(crease), y + 26, GREY, 2, '4 4')
            s.text(x(crease) + 8, y + 19, num(float(crease), {1: 0, 2: 1, 3: 3}[i]), GREY, at='start', size=16)
            m = new
        s.line(x(m), y - 4, x(m), y + 30, ORANGE, 4)
        s.text(x(m) + 10, y + 19, num(float(m), {0: 0, 1: 0, 2: 2, 3: 4}[i]), '#a85000', at='start', bold=True, size=17)


def pieces(s, lang, t, num):
    x, at = (lambda v: 50 + 150 * v), 0
    for k, colour in enumerate((BLUE, ORANGE, GREEN, INK, GREY)):
        long = 3 / 4 ** k
        s.rect(x(at), 40, 150 * long, 42, colour, '#fff', 1, opacity=.8)
        if k < 3:
            s.text(x(at + long / 2), 30, num(long, (0, 2, 4)[k]), colour, bold=True, size=17)
        at += long
    s.line(x(0), 100, x(4), 100, INK, 2)
    for v in range(5):
        s.line(x(v), 94, x(v), 106, INK, 2)
        s.text(x(v), 126, f'{v} cm' if v == 4 else v, size=16)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((fork, 280), (cards, 198), (strip, 270), (pieces, 142))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
