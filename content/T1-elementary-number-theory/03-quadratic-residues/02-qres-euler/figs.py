"""The pictures of T1 3.2: the rain, the round of ten steps, the bench with five seats, the squarings, the signs, gate 12 and the hall of 15."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CHAIN, HALF11, symbol

CAVE = runpy.run_path(str(Path(__file__).resolve().parent.parent/'cave.py'))
gunn, goat, gate, chip = (CAVE[k] for k in ('gunn', 'goat', 'gate', 'chip'))

TEXT = {
    'en': {
        'titles': ['Goats in front of gate 5, and a cloud', 'Powers of 3 and 2 modulo 11, halfway and at the end', 'Five seats, and the five open gates sit on them',
                   'Five squarings in the hall of 101', 'The signs of the hall of 11', 'Gate 12 made of 2, 2 and 3', 'Halfway stops for 2 in two halls', 'The steps of the tale'],
        'hall': 'the hall of 101', 'paper': '10 a day', 'ask': '?', 'pow': 'powers of', 'half': 'halfway', 'end': 'the end', 'step': 'step',
        'bench': 'five seats: x⁵ ≡ 1', 'none': 'no seat left: these stop at −1', 'call': 'call', 'take': 'taken: 2 + 16 + 32 = 50', 'left': 'left out', 'prod': '25 · 31 · 52 ≡ 1',
        'num': 'number', 'sign': 'sign', 'g12': 'gate 12', 'one': '2 and 2 make 1', 'three': '3 opens: 1', 'or': 'or', 'open': 'gate 12 opens', 'mod': 'hall of',
        'ok': 'possible: 1 or −1', 'bad': 'strange: 15 is no prime', 'stop': 'stops at', 'start': 'start',
        'road': [('Fermat', 'after p − 1 steps: 1'), ('Half of the round', 'only 1 or −1'), ('The full bench', 'shut gates get −1'),
                 ('Squaring', 'few calls, large powers'), ('The symbol', '1, −1 or 0, and products'), ('A wrong stop', 'the size is no prime')],
    },
    'vi': {
        'titles': ['Đàn dê trước cổng 5 và một đám mây', 'Lũy thừa của 3 và 2 modulo 11, giữa đường và cuối đường', 'Năm chỗ ngồi, năm cổng mở ngồi kín',
                   'Năm lần bình phương trong gian 101', 'Các tấm biển của gian 11', 'Cổng 12 gồm 2, 2 và 3', 'Chỗ dừng giữa đường của 2 trong hai gian', 'Các bước của câu chuyện'],
        'hall': 'gian 101', 'paper': '10 lần/ngày', 'ask': '?', 'pow': 'lũy thừa của', 'half': 'giữa đường', 'end': 'cuối đường', 'step': 'bước',
        'bench': 'năm chỗ: x⁵ ≡ 1', 'none': 'hết chỗ: các số này dừng ở −1', 'call': 'gọi', 'take': 'lấy: 2 + 16 + 32 = 50', 'left': 'bỏ', 'prod': '25 · 31 · 52 ≡ 1',
        'num': 'số', 'sign': 'ký hiệu', 'g12': 'cổng 12', 'one': '2 và 2 cho 1', 'three': '3 mở được: 1', 'or': 'hoặc', 'open': 'cổng 12 mở', 'mod': 'gian',
        'ok': 'chỉ được là 1 hoặc −1', 'bad': 'lạ, vì 15 là hợp số', 'stop': 'dừng ở', 'start': 'xuất phát',
        'road': [('Fermat', 'sau p − 1 bước: 1'), ('Nửa vòng', 'chỉ có 1 hoặc −1'), ('Ghế hết chỗ', 'cổng đóng thì được −1'),
                 ('Bình phương', 'ít lần gọi, lũy thừa lớn'), ('Ký hiệu', '1, −1 hoặc 0, và tích'), ('Chỗ dừng lạ', 'cỡ không nguyên tố')],
    },
}


def rain(t):
    s = Sheet(700, 290)
    s.line(20, 266, 680, 266, INK, 2)
    for x, y, r in ((470, 52, 26), (500, 38, 32), (540, 44, 34), (578, 54, 26)):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a9b0b8"/>')
    s.rect(470, 50, 110, 30, '#a9b0b8', r=14)
    s.text(110, 40, t['hall'], bold=True)
    gate(s, 60, 140, 5, False, 86, 124)
    s.text(103, 70, t['ask'], ORANGE, bold=True, size=30)
    s.add(goat(200, 266, 1.1, -1), goat(290, 266, .95, -1, '#cbb497'), goat(372, 266, 1.0, -1, '#8f8172'))
    s.add(gunn(486, 266, .95, -1, 25), person('alice', 566, 266, 1.0, -1, -20), person('oliver', 632, 266, 1.0, -1))
    s.rect(352, 122, 96, 32, '#fffdf7', INK, 1.4, 3)
    s.text(400, 143, t['paper'], size=15)
    return s


def halfway(t):
    s = Sheet(700, 300)
    for j, a in enumerate((3, 2)):
        y = 74+j*116
        s.text(24, y-22, f"{t['pow']} {a}", at='start', bold=True)
        for k in range(11):
            x, v = 24+k*61, pow(a, k, 11)
            mark = k in (5, 10)
            s.cell(x, y-10, 42, 36, v, BLUE if mark else SAND, 1, '#fff' if mark else INK, mark)
            if k < 10:
                s.arrow(x+44, y+8, x+59, y+8, INK, 1.6, 6)
            s.text(x+21, y+46, k, GREY, size=14)
        s.text(24+5*61+21, y+66, t['half'], size=15, bold=True)
        s.text(24+10*61+42, y+66, t['end'], at='end', size=15, bold=True)
        s.text(24, y+66, t['step'], GREY, at='start', size=14)
    return s


def bench(t):
    s = Sheet(700, 250)
    s.text(200, 34, t['bench'], bold=True)
    for i, a in enumerate(a for a in HALF11 if HALF11[a] == 1):
        x = 60+i*70
        chip(s, x, 104, a, True, 20, 18)
        s.path(f'M{x-16} 156 C{x-16} 122 {x+16} 122 {x+16} 156 Z', BLUE, BLUE, 1, .25)
        if i:
            s.line(x-35, 158, x-35, 170, INK, 1.4)
    s.rect(20, 156, 360, 14, '#b08a5b', INK, 1.5, 3)
    for x in (40, 360):
        s.line(x, 170, x, 206, INK, 6)
    s.line(10, 206, 690, 206, INK, 2)
    for i, a in enumerate(a for a in HALF11 if HALF11[a] == 10):
        x = 430+i*58
        chip(s, x, 120, a, False, 20, 18)
        s.path(f'M{x-13} 204 C{x-13} 128 {x+13} 128 {x+13} 204 Z', '#fff', INK, 1.4, 1)
    s.text(546, 234, t['none'], size=15)
    return s


def squarings(t):
    s = Sheet(700, 220)
    for i, (e, y, used) in enumerate(CHAIN):
        x = 14+i*116
        s.cell(x, 60, 74, 48, y, BLUE if used else SAND, 1, '#fff' if used else INK, used)
        s.text(x+37, 44, '5'+''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(c)] for c in str(e)) if e > 1 else '5')
        if i < 5:
            s.arrow(x+78, 84, x+112, 84, INK, 2)
            s.text(x+95, 128, t['call'], size=14)
    s.rect(64, 160, 26, 22, BLUE, INK, 1.2)
    s.text(100, 177, t['take'], at='start')
    s.rect(330, 160, 26, 22, SAND, INK, 1.2)
    s.text(366, 177, t['left'], at='start')
    s.text(560, 177, t['prod'], bold=True)
    return s


def signs(t):
    s = Sheet(700, 190)
    s.rect(14, 60, 52, 66, '#cfc8bd', INK, 1.5)
    s.text(40, 52, 0, bold=True, size=17)
    s.text(40, 156, 0, bold=True, size=18)
    for a in range(1, 11):
        x, good = 78+(a-1)*61, symbol(a, 11) == 1
        gate(s, x+4, 60, a, good, 46, 58)
        s.text(x+27, 156, '1' if good else '−1', BLUE if good else INK, bold=True, size=18)
    return s


def twelve(t):
    s = Sheet(700, 230)
    s.cell(40, 80, 110, 56, '12', PALE, 1, INK, True)
    s.text(95, 64, t['g12'], bold=True)
    for i, (v, sign) in enumerate(((2, '−1'), (2, '−1'), (3, '1'))):
        y = 28+i*66
        s.arrow(154, 108, 232, y+20, INK, 1.8)
        s.cell(238, y, 46, 40, v, SAND, 1, INK, True)
        s.text(300, y+26, sign, BLUE if sign == '1' else INK, at='start', bold=True, size=18)
    s.path('M340 34 H352 V128 H340', stroke=INK)
    s.text(364, 87, t['one'], at='start')
    s.text(364, 186, t['three'], at='start')
    s.arrow(492, 82, 552, 104, INK, 1.8)
    s.arrow(492, 180, 552, 146, INK, 1.8)
    s.text(616, 118, '1 · 1 = 1', bold=True)
    s.text(616, 142, t['open'], size=15)
    return s


def stops(t):
    s = Sheet(700, 270)
    for j, (n, h) in enumerate(((11, 5), (15, 7))):
        y = 46+j*122
        s.text(20, y+22, f"{t['mod']} {n}", at='start', bold=True)
        for k in range(h+1):
            x, v = 130+k*50, pow(2, k, n)
            last = k == h
            s.cell(x, y, 34, 34, v, (BLUE if j == 0 else ORANGE) if last else SAND, 1, '#fff' if last else INK, last)
            if not last:
                s.arrow(x+36, y+17, x+48, y+17, INK, 1.5, 6)
        x = 130+h*50+50
        s.text(x, y+14, f"{t['stop']} "+('10 = −1' if j == 0 else '8'), at='start', bold=True)
        s.text(x, y+36, t['ok'] if j == 0 else t['bad'], at='start', size=15)
    s.text(147, 106, t['start'], GREY, size=14)
    s.text(397, 106, t['half'], GREY, size=14)
    s.text(147, 228, t['start'], GREY, size=14)
    s.text(497, 228, t['half'], GREY, size=14)
    return s


def draw(lang, t, num):
    for i, f in enumerate((rain, halfway, bench, squarings, signs, twelve, stops)):
        f(t).save(f'{i+1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
