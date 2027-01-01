"""The pictures of S4 10.3: a tall jug, a fat jug, five glasses and the litre of Edmund.

Each jug is drawn with its width in centimetres, and the milk has the height that belongs to its millilitres (see JUGS and level in shop.py).
"""
# ruff: noqa: E501
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK
from sheet import Sheet, both
from shop import CM, IRON, JUGS, WATER, counter, inside, jug, level

GLASS, TALL, FAT, LITRE = 200, 400, 600, 1000
assert TALL // GLASS == 2 and FAT // GLASS == 3 and TALL + FAT == LITRE == 5 * GLASS
assert 2 * level('fat', FAT) < level('tall', TALL) and all(level(k, v) < JUGS[k][1] for k, v in (('tall', TALL), ('fat', FAT), ('litre', LITRE)))   # higher, more than twice as high, and less milk
assert round(level('tall', GLASS)) == 7 and round(level('fat', GLASS)) == 2               # one glass in each jug, in centimetres

TEXT = {
    'en': dict(first='Two jugs of milk stand on a counter. In the tall thin one the milk stands high, in the low fat one it stands low. Professor Abel looks at them, Edmund and Oliver stand at the right',
               count='Both jugs are empty. Two full glasses stand beside the tall one, and three beside the fat one',
               one='One glass of milk is in the tall jug and stands high, one glass of milk is in the fat jug and only covers its bottom', ml='200 mL',
               litre='A measure with a line at 1 L. The milk of three glasses is in it, three empty glasses stand at the left and two full ones at the right', l='1 L',
               end='Edmund bends over the measure of 1 L, which is full to the line. Professor Abel holds a glass of water, and Oliver looks at him',
               home='A small spoon, a glass, a carton and a bucket. Under them lie four cards: 10 L, 5 mL, 1 L, 200 mL', cards=['10 L', '5 mL', '1 L', '200 mL']),
    'vi': dict(first='Trên quầy có hai bình sữa. Ở bình cao và gầy, sữa dâng cao, ở bình lùn và béo, sữa thấp. Giáo sư Abel nhìn hai bình, ông Edmund và Oliver đứng bên phải',
               count='Hai bình đều hết sữa. Cạnh bình cao có hai cốc đầy, cạnh bình lùn có ba cốc đầy',
               one='Một cốc sữa trong bình cao thì dâng cao, một cốc sữa trong bình lùn chỉ vừa che kín đáy', ml='200 mL',
               litre='Chiếc ca có vạch 1 L, bên trong có ba cốc sữa. Bên trái là ba cốc rỗng, bên phải là hai cốc đầy', l='1 L',
               end='Ông Edmund cúi xuống chiếc ca 1 L đầy tới vạch. Giáo sư Abel cầm một cốc nước, Oliver nhìn ông',
               home='Một chiếc thìa nhỏ, một cái cốc, một hộp sữa và một cái xô. Bên dưới có bốn tấm thẻ: 10 L, 5 mL, 1 L, 200 mL', cards=['10 L', '5 mL', '1 L', '200 mL']),
}


def first(lang, t, num):
    s = Sheet(700, 400)
    inside(s, 330)
    s.add(kit.person('abel', 110, 420, 2.1, 1), kit.person('edmund', 540, 420, 2.1, -1), kit.person('oliver', 640, 450, 2.05, -1))
    counter(s, 330)
    s.add(jug('tall', 265, 330, TALL, .95, handle=-1), jug('fat', 405, 330, FAT, .95))
    s.save('01', lang, t['first'])


def count(lang, t, num):
    s = Sheet(700, 330)
    inside(s, 400, shelves=False)
    counter(s, 270)
    s.add(jug('tall', 66, 270, 0, .8), jug('fat', 396, 270, 0, .8, handle=-1))
    for x in (160, 245, 502, 580, 658):
        s.add(jug('glass', x, 270, GLASS, .8))
    s.line(293, 30, 293, 262, '#b9a27a', 2.4, '8 8')
    s.save('02', lang, t['count'])


def one(lang, t, num):
    s = Sheet(700, 350)
    inside(s, 420, shelves=False)
    counter(s, 290)
    k = 1.05
    for kind, x, hand in (('tall', 130, -1), ('fat', 540, 1)):
        s.add(jug(kind, x, 290, GLASS, k, handle=hand))
        y = 290 - level(kind, GLASS) * CM * k
        half = JUGS[kind][0] / 2 * CM * k
        side = 1 if hand < 0 else -1
        s.line(x + side * (half + 6), y, x + side * (half + 44), y, '#2a6fbb', 3, '7 6')
        s.arrow(x + side * (half + 26), 288, x + side * (half + 26), y + 3, '#2a6fbb', 3)
    s.add(jug('glass', 318, 290, 0, k))
    s.text(318, 290 - 7 * CM * k - 16, t['ml'], size=28, bold=True)
    s.save('03', lang, t['one'])


def mark(s, x, y, k, words, size=30):
    """The line of the litre with its text at the right side of the measure at (x, y)."""
    top = y - level('litre', LITRE) * CM * k
    half = JUGS['litre'][0] / 2 * CM * k
    s.line(x + half - 34 * k, top, x + half, top, '#c8452f', 4)
    s.text(x + half + 12, top + size * .36, words, size=size, bold=True, at='start')


def litre(lang, t, num):
    s = Sheet(700, 350)
    inside(s, 420, shelves=False)
    counter(s, 290)
    for i in range(3):
        s.add(jug('glass', 52 + 86 * i, 290, 0, .8))
    s.add(jug('litre', 375, 290, 3 * GLASS, 1.1, layers=True))
    mark(s, 375, 290, 1.1, t['l'])
    for i in range(2):
        s.add(jug('glass', 560 + 86 * i, 290, GLASS, .8))
    s.save('04', lang, t['litre'])


def end(lang, t, num):
    s = Sheet(700, 400)
    inside(s, 330)
    s.add(kit.person('abel', 165, 420, 2.1, -1, 12), kit.person('oliver', 290, 450, 2.05, -1), kit.person('edmund', 620, 424, 2.1, -1, 8))
    counter(s, 330)
    s.add(jug('litre', 430, 330, LITRE, .85))
    mark(s, 430, 330, .85, t['l'], 26)
    s.add(jug('glass', 50, 212, 180, .6, liquid=WATER))
    s.save('05', lang, t['end'])


def home(lang, t, num):
    s = Sheet(700, 380)
    inside(s, 460, shelves=False)
    counter(s, 240)
    s.path('M34 226 Q66 214 98 222 L146 206 L148 212 L100 230 Q70 244 34 226 Z', fill='#cfd7da', stroke=DARK, width=2.4)
    s.add(jug('glass', 225, 240, GLASS, .8))
    s.path('M338 240 V112 L356 78 H412 L430 112 V240 Z', fill='#fffdf7', stroke=DARK, width=2.6)
    s.path('M338 112 H430 M338 150 H430 V200 H338 Z', fill='#8fc1d4', stroke=DARK, width=2.2)
    s.path('M510 88 Q590 20 672 88', stroke=IRON, width=5)
    s.path('M506 88 H676 L654 240 H528 Z', fill='#c96f5a', stroke=DARK, width=2.8)
    s.add(f'<ellipse cx="591" cy="88" rx="85" ry="15" fill="#9fcfe4" stroke="{DARK}" stroke-width="2.8"/>')
    for x, words in zip((90, 262, 434, 606), t['cards'], strict=True):
        s.rect(x - 66, 292, 132, 62, CREAM, DARK, 2.4, r=7)
        s.text(x, 334, words, INK, size=32, bold=True)
    s.save('06', lang, t['home'])


for picture in (first, count, one, litre, end, home):
    both(picture, TEXT)
