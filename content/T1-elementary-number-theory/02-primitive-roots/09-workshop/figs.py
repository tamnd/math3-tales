"""The four pictures of the workshop of T1 Chapter 2: dancer 2 on seventeen stones, eight dealt cards, three threads, and the stones with a clear sound."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SQUARES, deal, thread

Dial = runpy.run_path(str(Path(__file__).parent.parent / 'dial.py'))['Dial']

TEXT = {
    'en': dict(all='all 16 stones?', half='just half?', less='fewer?', go='Dancer 2, two steps', start='start', deal='deal {}', step='step {}', caught=['12 notches', '4 notches', '3 notches'], twice='each stone times itself', equals='is',
               clear='clear', dull='dull',
               t1='A dial with seventeen stones. Dancer 2 has gone from 1 to 2 and from 2 to 4, and a question mark stands beside the dial',
               t2='Four rows of eight cards: ace to 8 in order, A5263748, A3572468, and again in order', t3='Three plates with twelve notches and a thread with the steps 5, 3 and 8',
               t4='The dial of thirteen. The stones 1, 3, 4, 9, 10 and 12 are blue and sound clear, the others are white and sound dull'),
    'vi': dict(all='đủ 16 phiến?', half='đúng một nửa?', less='ít hơn nữa?', go='Vũ công số 2, hai bước đầu', start='lúc đầu', deal='lần {}', step='bước {}', caught=['12 khía', '4 khía', '3 khía'], twice='mỗi phiến nhân với chính nó', equals='là',
               clear='kêu trong', dull='kêu đục',
               t1='Mặt số mười bảy phiến. Vũ công số 2 đã đi từ 1 sang 2 và từ 2 sang 4, bên cạnh có một dấu hỏi',
               t2='Bốn hàng, mỗi hàng tám lá bài: từ át đến 8 theo thứ tự, A5263748, A3572468, rồi lại theo thứ tự', t3='Ba chiếc đĩa có mười hai khía và một sợi chỉ, với các bước 5, 3 và 8',
               t4='Mặt số mười ba. Các phiến 1, 3, 4, 9, 10 và 12 màu xanh, kêu trong, các phiến khác màu trắng, kêu đục'),
}


def first(t, num):
    s = Sheet(700, 350)
    d = Dial(s, 220, 186, 136, 17, 17)
    d.stones({1: ORANGE, 2: BLUE, 4: BLUE})
    d.step(1, 2, BLUE, 3)
    (a, b), (m, n), (x, y) = d.at(2, 116), d.at(3, 74), d.at(4, 116)  # a curve that keeps away from stone 3
    s.path(f'M{a:.1f} {b:.1f}Q{m:.1f} {n:.1f} {x:.1f} {y:.1f}', stroke=BLUE, width=3)
    s.arrow(x - (x - m) * .2, y - (y - n) * .2, x, y, BLUE, 3)
    s.text(420, 70, t['go'], BLUE, at='start', size=16, bold=True)
    for k, words in enumerate((t['all'], t['half'], t['less'])):
        s.rect(420, 100 + 60 * k, 200, 44, SAND, INK, 1.5, 10)
        s.text(520, 128 + 60 * k, words, size=16)
    return s


def second(t, num):
    s = Sheet(700, 392)
    row = [*'A2345678']
    for r in range(4):
        y = 14 + 94 * r
        s.text(20, y + 40, t['start'] if r == 0 else t['deal'].format(r), at='start', size=16, bold=True)
        for k, c in enumerate(row):
            x = 140 + 68 * k
            low = c in '5678'
            s.rect(x, y, 48, 64, '#fff', ORANGE if low else BLUE, 2.5, 7)
            s.text(x + 24, y + 42, c, '#a8520a' if low else BLUE, size=25, bold=True)
        if r < 3:
            new = deal(row)
            for k, c in enumerate(row):
                s.line(164 + 68 * k, y + 66, 164 + 68 * new.index(c), y + 92, ORANGE if c in '5678' else BLUE, 1.8)
            row = new
    return s


def third(t, num):
    s = Sheet(700, 296)
    for x, step, words in zip((120, 350, 580), (5, 3, 8), t['caught'], strict=True):
        d = Dial(s, x, 130, 88, 12, 14)
        ring = thread(step)
        s.add(f'<circle cx="{x}" cy="130" r="112" fill="{SAND}" stroke="{GREY}" stroke-width="1.5"/>')
        d.stones({k: ORANGE if k == 0 else BLUE for k in ring}, sleeper=False, face=14)
        d.way([*ring, 0], BLUE, 2)
        s.text(x, 266, t['step'].format(step), size=16, bold=True)
        s.text(x, 287, words, size=15)
    return s


def fourth(t, num):
    s = Sheet(700, 330)
    d = Dial(s, 200, 178, 128, 13, 18)
    d.stones({k: BLUE for k in SQUARES})
    s.text(390, 60, t['twice'], at='start', size=16, bold=True)
    for a in range(1, 13):
        x, y = 390 + 105 * ((a - 1) // 4), 96 + 28 * ((a - 1) % 4)
        s.text(x, y, f'{a} · {a} {t["equals"]} {a * a % 13}', at='start', size=16)
    for x, colour, words in ((400, BLUE, t['clear']), (400, '#fff', t['dull'])):
        y = 244 if colour == BLUE else 280
        s.add(f'<circle cx="{x}" cy="{y}" r="11" fill="{colour}" stroke="{BLUE if colour == BLUE else GREY}" stroke-width="1.8"/>')
        s.text(x + 20, y + 5, words, at='start', size=15)
    s.add(person('oliver', 560, 316, .85, look=-1), person('alice', 640, 316, .85, look=-1))
    return s


def draw(lang, t, num):
    for i, picture in enumerate((first, second, third, fourth), 1):
        picture(t, num).save(f'{i:02d}', lang, t[f't{i}'])


if __name__ == '__main__':
    both(draw, TEXT)
