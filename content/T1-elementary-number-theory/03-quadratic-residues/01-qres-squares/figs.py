"""The pictures of T1 3.1: the cave, the gates of the hall of 13, the mirror on the dial, seven halls, the hall of 15 and the products."""
import runpy
from pathlib import Path

from kit import person
from sheet import BLUE, GREY, INK, PALE, SAND, Sheet, both
from sums import ECHO, HALL, OPEN, ROUND, TWICE, UNITS15, gates

CAVE = runpy.run_path(str(Path(__file__).resolve().parent.parent/'cave.py'))
gunn, goat, gate, spot, chip, cavern, legend = (CAVE[k] for k in ('gunn', 'goat', 'gate', 'spot', 'chip', 'cavern', 'legend'))

TEXT = {
    'en': {
        'titles': ['Alice calls 5 and gate 12 opens', 'Twelve gates and their callers', 'The callers x and 13 minus x on the dial', 'The gates of seven halls',
                   'Eight callers in the hall of 15', 'All numbers of the hall of 13 are doubled', 'The powers of 2 modulo 13', 'The steps of the tale'],
        'call': '5', 'left': '25 = 13 + 12', 'echo': '12', 'hall': 'the hall of 13', 'callers': 'callers', 'nobody': 'nobody',
        'open': 'open', 'shut': 'shut', 'echoes': 'the echo of the pair', 'size': 'hall', 'four': 'four callers', 'gate': 'gate', 'before': 'before', 'times': 'times 2',
        'after': 'after', 'six': 'six open numbers', 'other': 'six shut numbers', 'toshut': 'six shut places', 'toopen': 'six open places',
        'even': 'even step: open', 'odd': 'odd step: shut', 'round': 'each arrow: times 2', 'step': 'step',
        'road': [('Call and echo', 'the remainder of a square'), ('Two callers', 'x and 13 − x'), ('Never more', '13 is a prime'),
                 ('One half', 'six of twelve gates'), ('Not for 15', 'four callers, one gate'), ('Products', 'shut times shut is open')],
    },
    'vi': {
        'titles': ['Alice gọi 5 và cổng 12 mở', 'Mười hai cánh cổng và những người gọi', 'Hai người gọi x và 13 trừ x trên mặt đồng hồ', 'Cổng của bảy gian',
                   'Tám người gọi trong gian 15', 'Nhân đôi mọi số của gian 13', 'Các lũy thừa của 2 modulo 13', 'Các bước của câu chuyện'],
        'call': '5', 'left': '25 = 13 + 12', 'echo': '12', 'hall': 'gian 13', 'callers': 'người gọi', 'nobody': 'không ai',
        'open': 'mở', 'shut': 'đóng', 'echoes': 'tiếng vọng của cả đôi', 'size': 'gian', 'four': 'bốn người gọi', 'gate': 'cổng', 'before': 'trước', 'times': 'nhân 2',
        'after': 'sau', 'six': 'sáu số mở', 'other': 'sáu số đóng', 'toshut': 'sáu chỗ đóng', 'toopen': 'sáu chỗ mở',
        'even': 'bước chẵn: mở', 'odd': 'bước lẻ: đóng', 'round': 'mỗi mũi tên: nhân 2', 'step': 'bước',
        'road': [('Gọi và vọng', 'số dư của một bình phương'), ('Hai người gọi', 'x và 13 − x'), ('Không thêm ai', '13 là số nguyên tố'),
                 ('Một nửa', 'sáu trong mười hai cổng'), ('Gian 15 thì khác', 'bốn người gọi một cổng'), ('Tích', 'đóng nhân đóng ra mở')],
    },
}


def bubble(s, x, y, words, w=54):
    s.rect(x-w/2, y-20, w, 32, '#fff', INK, 1.6, 12)
    s.text(x, y+3, words, bold=True, size=18)


def cave(t, num):
    s = Sheet(700, 300)
    cavern(s, 210, 22, 470, 254)
    s.line(20, 276, 690, 276, INK, 2)
    s.text(300, 76, t['hall'], bold=True)
    for i, n in enumerate((10, 11, 12)):
        gate(s, 420+i*82, 206, n, n == 12, 50, 68)
    s.add(gunn(70, 276, .95, 1, 20), person('alice', 168, 276, 1.05, 1, -20), goat(300, 276, .95, -1))
    bubble(s, 206, 128, t['call'])
    s.arrow(236, 124, 350, 124, BLUE, 2.5)
    s.text(415, 129, t['left'], size=17)
    s.arrow(482, 124, 566, 124, BLUE, 2.5)
    bubble(s, 602, 128, t['echo'])
    s.arrow(605, 144, 608, 176, BLUE, 2.5)
    return s


def row(t, num):
    s = Sheet(700, 270)
    for i in range(12):
        n, x, y = i+1, 32+(i % 6)*112, 36+(i//6)*130
        gate(s, x, y, n, n in OPEN, 44, 54)
        who = [str(k) for k in ECHO if ECHO[k] == n]
        for j, k in enumerate(who):
            s.rect(x+4+j*30-8, y+66, 28, 24, PALE, BLUE, 1.5, 5)
            s.text(x+10+j*30, y+84, k, size=16)
        if not who:
            s.text(x+22, y+84, t['nobody'], size=15)
    return s


def mirror(t, num):
    s = Sheet(700, 340)
    cx, cy, r = 250, 184, 128
    s.ring(cx, cy, r, colour=GREY, dash=None)
    for x in range(1, 7):
        a, b = spot(cx, cy, r, x, HALL), spot(cx, cy, r, 13-x, HALL)
        s.line(*a, *b, BLUE, 2)
        s.rect(cx-15, a[1]-12, 30, 24, '#fff', BLUE, 1.6, 6)
        s.text(cx, a[1]+6, ECHO[x], BLUE, bold=True)
    for x in range(HALL):
        px, py = spot(cx, cy, r if x else r+20, x, HALL)
        s.add(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="15" fill="{SAND}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(px, py+5.5, x)
    s.rect(446, 108, 30, 24, '#fff', BLUE, 1.6, 6)
    s.text(488, 126, t['echoes'], at='start')
    s.text(446, 166, '5 + 8 = 13', at='start')
    s.text(446, 194, '5² = 25 = 13 + 12', at='start')
    s.text(446, 222, '8² = 64 = 4 · 13 + 12', at='start')
    return s


def seven(t, num):
    s = Sheet(700, 300)
    for i, p in enumerate((3, 5, 7, 11, 13, 17, 19)):
        y = 26+i*34
        s.text(70, y+6, f"{t['size']} {p}", at='end', bold=True)
        for k in range(1, p):
            chip(s, 100+(k-1)*31, y, k, k in gates(p), 13, 14)
    legend(s, 104, 278, t['open'], t['shut'], 120)
    return s


def fifteen(t, num):
    s = Sheet(700, 300)
    for g, x in ((1, 160), (4, 500)):
        gate(s, x-27, 120, g, True, 54, 66)
        for j, c in enumerate(k for k in UNITS15 if k*k % 15 == g):
            px = x-84+j*56
            s.rect(px-17, 18, 34, 26, PALE, BLUE, 1.5, 5)
            s.text(px, 37, c)
            s.arrow(px, 48, x+(px-x)*.25, 98, BLUE, 1.8)
    s.text(330, 37, t['callers'], size=15)
    for i, n in enumerate((2, 7, 8, 11, 13, 14)):
        gate(s, 70+i*102, 232, n, False, 44, 54)
    return s


def doubled(t, num):
    s = Sheet(700, 330)
    for x, group, good in ((60, OPEN, True), (420, [a for a in TWICE if a not in OPEN], False)):
        s.text(x+110, 26, t['six' if good else 'other'], bold=True)
        s.text(x+110, 316, t['toshut' if good else 'toopen'], bold=True)
        for i, a in enumerate(group):
            y = 58+i*42
            chip(s, x+30, y, a, good)
            s.arrow(x+52, y, x+166, y, INK, 1.8)
            s.text(x+108, y-6, '× 2', size=15)
            chip(s, x+190, y, TWICE[a], not good)
    return s


def rounds(t, num):
    s = Sheet(700, 340)
    cx, cy, r = 230, 170, 120
    pts = [spot(cx, cy, r, k, 12) for k in range(12)]
    for k in range(12):
        (a, b), (c, d) = pts[k], pts[(k+1) % 12]
        s.arrow(a+(c-a)*.29, b+(d-b)*.29, a+(c-a)*.71, b+(d-b)*.71, INK, 1.8)
    for k, v in enumerate(ROUND):
        chip(s, *pts[k], v, k % 2 == 0, 17)
        x, y = spot(cx, cy, r+30, k, 12)
        s.text(x, y+5, k, GREY, size=14)
    s.text(cx, cy+5, t['round'], size=15)
    chip(s, 450, 120, '', True, 10)
    s.text(470, 126, t['even'], at='start')
    chip(s, 450, 160, '', False, 10)
    s.text(470, 166, t['odd'], at='start')
    s.text(440, 200, t['step']+' 0, 1, 2, ..., 11', GREY, at='start', size=15)
    return s


def draw(lang, t, num):
    for i, f in enumerate((cave, row, mirror, seven, fifteen, doubled, rounds)):
        f(t, num).save(f'{i+1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][7])


both(draw, TEXT)
