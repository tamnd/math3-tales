"""The pictures of S3 3.4: eggs on the Hundred Tray for the steps of two, of five and of ten, from close by and from a ladder.

STEPS gives the numbers with an egg, and STRAY is the egg on a wrong number. Each picture draws its eggs from these sets.
"""
import sys
from pathlib import Path

import kit
from market import CREAM, DARK, INK, LIGHT, RUST, cloth, egg, guest, hand, hundred, label, squares
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from store import big_hand, ladder, store  # noqa: E402

STEPS = {n: set(range(n, 101, n)) for n in (2, 5, 10)}
STRAY, FRAMED, CAT, NEXT = 27, 8, 4, 14
STRIPES = {n: sorted({m % 10 for m in numbers}) for n, numbers in STEPS.items()}
assert STRIPES == {2: [0, 2, 4, 6, 8], 5: [0, 5], 10: [0]}
assert all(len([m for m in STEPS[n] if m % 10 == end]) == 10 for n in STEPS for end in STRIPES[n])      # each stripe goes from the top to the bottom
assert STRAY not in STEPS[2] and STRAY % 10 not in STRIPES[2] and CAT not in STRIPES[10]

TEXT = {
    'en': dict(near='The upper part of the Hundred Tray from close by, with eggs on 2, 4, 6, 8, 10 and 12, and a hand with the next egg', ladder='Rufus stands high on a ladder in the store, hangs a label on the shelf and looks down; Oliver and Alice stand beside the tray on the floor',
               twos='The Hundred Tray from above without numbers: five white stripes, and one egg between two of them', column='The same tray with its numbers, and a frame round the nests from 8 down to 98', both='The tray twice from above: on the left with one stripe, on the right with two',
               cat='The tray from above with one white stripe and the long black cat in another column', home='A hundred chart on paper; the squares 2, 4 and 6 are yellow, and a yellow and a blue crayon lie beside it'),
    'vi': dict(near='Phần trên của khay một trăm nhìn gần, có trứng ở các số 2, 4, 6, 8, 10, 12 và một bàn tay cầm quả tiếp theo', ladder='Chú Rufus đứng trên thang cao trong kho, treo nhãn vào kệ và nhìn xuống; Oliver và Alice đứng cạnh cái khay dưới sàn',
               twos='Khay một trăm nhìn từ trên cao, không thấy số: năm vạch trắng và một quả trứng nằm giữa hai vạch', column='Vẫn cái khay ấy, có ghi số, và một khung quanh các ổ từ 8 xuống đến 98', both='Cái khay vẽ hai lần, nhìn từ trên cao: bên trái có một vạch, bên phải có hai vạch',
               cat='Khay nhìn từ trên cao, có một vạch trắng, và mèo đen nằm duỗi dài trong một cột khác', home='Bảng số từ 1 đến 100 trên giấy; các ô 2, 4, 6 đã tô vàng, bên cạnh có một cây bút sáp vàng và một cây bút sáp xanh'),
}


def torn(s, y, colour):
    """Everything below y disappears behind a torn edge."""
    points = [(x, y + (9 if (x // 20) % 2 else -7)) for x in range(0, s.w + 1, 20)]
    s.poly([*points, (s.w, s.h), (0, s.h)], fill=colour)
    s.poly(points, stroke=DARK, width=2, closed=False)


def long_cat(x, y, length, w):
    """Euclid from above, stretched out from his nose at (x, y) to the end of his body. His tail goes on below. w is his width."""
    r = w / 2
    return (f'<g transform="translate({x:.1f} {y:.1f})" fill="{kit.INK}" stroke="{kit.INK}" stroke-linejoin="round" stroke-linecap="round"><path d="M{-r + 1} 18 L{-r + 2} -13 L-3 4 Z M{r - 1} 18 L{r - 2} -13 L3 4 Z"/><circle cy="{r}" r="{r}"/>'
            f'<rect x="{-r + 1:.1f}" y="{r}" width="{w - 2:.1f}" height="{length - r:.1f}" rx="{r - 2:.1f}"/><path d="M{-r + 4} {r + 26} L{-r - 9} {r + 12} M{r - 4} {r + 26} L{r + 9} {r + 12} M{-r + 4} {length - 20} L{-r - 9} {length - 6} M{r - 4} {length - 20} L{r + 9} {length - 6}" stroke-width="8" fill="none"/>'
            f'<path d="M0 {length - 6:.1f} Q-6 {length + 26:.1f} 4 {length + 42:.1f} Q12 {length + 56:.1f} 2 {length + 66:.1f}" fill="none" stroke-width="7"/>'
            f'<path d="M-12 {r - 2} q4.5 5 9 0 M3 {r - 2} q4.5 5 9 0" fill="none" stroke="{CREAM}" stroke-width="1.8"/><ellipse cy="{r + 9}" rx="3.4" ry="4.4" fill="#e7838a" stroke="none"/></g>')


def flat_tray(s, x, y, w):
    """The Hundred Tray on the floor, seen from the side: only the five eggs of its first row are to be seen."""
    for column in (2, 4, 6, 8, 10):
        s.add(egg(x + (column - 5.5) * (w - 30) / 10, y - 19, 1.1))
    s.rect(x - w / 2, y - 14, w, 16, LIGHT, DARK, 2.6, r=3)


def draw(lang, t, num):
    # 1: from close by
    s = Sheet(700, 300)
    cloth(s)
    k = 1.42
    hundred(s, 350, 24 + 236 * k, k, eggs=set(range(2, NEXT, 2)))
    assert NEXT == max(range(2, NEXT, 2)) + 2
    torn(s, 176, '#cfe2e3')
    s.add(big_hand(560, 222, .8, -50), egg(556, 222, 1.3))
    s.save('01', lang, t['near'])

    # 2: the ladder
    s = Sheet(700, 470)
    store(s, 360, 92, posts=(60, 400))
    s.add(ladder(560, 440, 500, 60, 54, 9), guest('rufus', 518, 226, 1.3, -1, -8))
    hx, hy = hand('rufus', 518, 226, 1.3, -1, -8)
    label(s, hx - 26, hy + 18, 60, 24)
    s.add(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="6.5" fill="#eabf98" stroke="{INK}" stroke-width="1.2"/>')
    flat_tray(s, 290, 428, 330)
    s.add(kit.person('oliver', 70, 436, 1.45, 1, 60), kit.person('alice', 640, 436, 1.45, -1, 62))
    s.save('02', lang, t['ladder'])

    # 3: from the ladder
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#cba97a')
    hundred(s, 350, 215, .84, eggs=STEPS[2] | {STRAY}, numbers=False)
    s.save('03', lang, t['twos'])

    # 4: the numbers of one stripe
    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#cba97a')
    k = .95
    at = hundred(s, 350, 240, k, eggs=STEPS[2] | {STRAY})
    x, top, low = at(FRAMED)[0], 240 - 220 * k, 440 * k
    for colour, width in ((CREAM, 9), (RUST, 5)):
        s.rect(round(x - 22 * k, 1), round(top, 1), 44 * k, low, 'none', colour, width, r=8)
    s.save('04', lang, t['column'])

    # 5: the fives and the tens
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#cba97a')
    for x, n in ((180, 10), (520, 5)):
        hundred(s, x, 180, .67, eggs=STEPS[n], numbers=False)
    s.save('05', lang, t['both'])

    # 6: a black stripe
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#cba97a')
    k = .84
    at = hundred(s, 350, 215, k, eggs=STEPS[10], numbers=False)
    s.add(long_cat(at(CAT + 10)[0], at(CAT + 10)[1] - 16, 222, 40))
    s.save('06', lang, t['cat'])

    # 7: at home
    s = Sheet(700, 430)
    cloth(s, '#d6e3cf')
    s.rect(102, 20, 392, 392, '#fff', '#8f8a7d', 2)
    squares(s, 298, 216, 10, 10, 36, '#fff', words={((n - 1) // 10 + 1, (n - 1) % 10 + 1): n for n in range(1, 101)})
    for n in (2, 4, 6):
        s.rect(298 - 180 + 36 * (n - 1) + 1, 216 - 180 + 1, 34, 34, '#fbdc86')
        s.text(298 - 180 + 36 * (n - .5), 216 - 180 + 18 + 5.4, n, size=15, bold=True)
    for x, colour, paper in ((564, '#f9c62f', '#fff3c4'), (640, '#3f74c4', '#d3e2f7')):
        s.add(f'<g transform="translate({x} 230) rotate(18)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><rect x="-13" y="-70" width="26" height="130" rx="4" fill="{colour}"/><path d="M-13 -70 L-5 -96 H5 L13 -70 Z" fill="{colour}"/><rect x="-13" y="-48" width="26" height="84" fill="{paper}"/></g>')
    s.save('07', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
