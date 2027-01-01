"""The pictures of S5 2.5: the cat lies from nail 1 to nail 2, and each plate goes before, under or behind him."""
# ruff: noqa: E501
import sys
from fractions import Fraction
from pathlib import Path

import kit
from cakes import BRASS, CREAM, DARK, GOLD, INK, RUST, TRAY, cloth, counter, fraction, guest, nail, plate, shop
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from nails import card, hand_of, long_cat  # noqa: E402

THREE, LAST = [(7, 3), (3, 5), (3, 2)], (99, 100)
assert Fraction(3, 5) < 1 < Fraction(3, 2) < 2 < Fraction(7, 3)
assert [Fraction(*p) * TRAY for p in ((3, 5), (3, 2), (7, 3))] == [36, 90, 140] and TRAY * (1 - Fraction(*LAST)) * 10 == 6

TEXT = {
    'en': dict(three='The cat lies on the counter from nail 1 to nail 2, and Anton stands behind his tail; the three plates 7/3, 3/5 and 3/2 lie on a cloth', hung='The plates hang: 3/5 before the cat, 3/2 under him, and 7/3 behind him',
               far='Oliver stands at the far end of the counter, at nail 5, and holds the plate 99/100', near='The nose of the cat and nail 1 from near, with lines for the hundredths; the plate 99/100 hangs one line before nail 1',
               sneeze='The cat sneezes with open eyes, and all the plates swing', word='ATISHOO!', under='The counter without the cat. Between nail 1 and nail 2 lie a folding rule and a red pencil', home='A line with 0, 1, 2 and 3; a toy duck lies from 1 to 2, and eight cards are below'),
    'vi': dict(three='Con mèo nằm trên quầy từ đinh 1 đến đinh 2, bác Anton đứng phía đuôi mèo; ba tấm biển 7/3, 3/5 và 3/2 nằm trên khăn', hung='Các tấm biển đã treo: 3/5 ở trước con mèo, 3/2 ở dưới bụng, 7/3 ở sau đuôi',
               far='Oliver đứng ở tận cuối quầy, chỗ đinh 5, tay cầm tấm biển 99/100', near='Mũi con mèo và đinh 1 nhìn thật gần, có vạch chia phần trăm; tấm biển 99/100 treo trước đinh 1 một vạch',
               sneeze='Con mèo mở to mắt hắt hơi, mọi tấm biển đều đung đưa', word='HẮT XÌ!', under='Chiếc quầy không còn con mèo. Giữa đinh 1 và đinh 2 có chiếc thước gấp và cây bút chì đỏ', home='Tia số có 0, 1, 2, 3; con vịt đồ chơi nằm từ 1 đến 2, bên dưới là tám tấm thẻ'),
}


def wide_plate(s, x, y, size):
    """The plate 99/100: as plate of cakes.py, but wide enough for three digits."""
    w, h = size * 2.6, size * 2.6
    s.add(f'<path d="M{x:.2f} {y:.2f} L{x - w * .25:.2f} {y + 12:.2f} H{x + w * .25:.2f} Z" fill="none" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"/>'
          f'<rect x="{x - w / 2:.2f}" y="{y + 11:.2f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="{BRASS}" stroke="{DARK}" stroke-width="2.2"/><path d="M{x - w / 2 + 5:.2f} {y + 15:.2f} H{x + w / 2 - 5:.2f}" stroke="#fff3bd" stroke-width="2"/>'
          + fraction(x, y + 12 + h / 2, LAST, size))


def hang(s, at, y, names, size=26, low=62, swing=0):
    """A small hook exactly at the number, and its plate below the numbers of the nails."""
    for p in names:
        x = at(p)
        s.line(x, y + 12, x, y + low + 4, DARK, 1.8)
        s.add(f'<circle cx="{x:.2f}" cy="{y + 12}" r="4.5" fill="#dfe5e8" stroke="{INK}" stroke-width="1.8"/>')
        if swing:
            s.add(f'<g transform="rotate({swing} {x:.2f} {y + low})">')
        wide_plate(s, x, y + low, size) if p == LAST else plate(s, x, y + low, p, size)
        if swing:
            s.add('</g>')
        if p == LAST:                                                               # the string goes behind the number of nail 1
            s.rect(at(1) - 17, y + 31, 34, 38, CREAM, DARK, 1.8, r=5)
            s.text(at(1), y + 60, '1', size=30, bold=True)


def rule_and_pencil(x, y):
    """Anton's folding rule, 84 long, and his third pencil."""
    return (f'<rect x="{x}" y="{y - 13}" width="84" height="12" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><path d="M{x + 12} {y - 13} v6 m12 -6 v6 m12 -6 v6 m12 -6 v6 m12 -6 v6 m12 -6 v6" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M{x + 104} {y - 9} h48 l14 4 l-14 4 h-48 Z" fill="#d23b2c" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="M{x + 152} {y - 9} l14 4 l-14 4 Z" fill="#f6e0b8" stroke="{INK}" stroke-width="1.4"/>')


def duck(x1, x2, y):
    """A toy duck on wheels, exactly as long as one step of the line."""
    w = x2 - x1
    return (f'<g transform="translate({x1} {y}) scale({w / 100})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M14 -14 H82 Q100 -18 100 -38 Q84 -30 70 -36 Q50 -40 40 -36 Q44 -62 24 -62 Q8 -62 10 -44 L0 -40 L10 -36 Q4 -18 14 -14 Z" fill="#f4c53a"/>'
            f'<path d="M10 -44 L0 -40 L10 -36 Z" fill="{RUST}"/><circle cx="21" cy="-50" r="2.6" fill="{INK}"/><circle cx="30" cy="-9" r="9" fill="#4f86c0"/><circle cx="70" cy="-9" r="9" fill="#4f86c0"/></g>')


def draw(lang, t, num):
    # 1: the cat and three plates
    s = Sheet(700, 480)
    shop(s, 560)
    s.add(guest('anton', 560, 400, 2, -1, -20))
    at = counter(s, 50, 260, 200, last=3, front=90, size=30)
    s.add(long_cat(at(1), at(2), 260))
    s.rect(0, 352, 700, 128, '#cfe2e3', DARK, 2)
    for i, p in enumerate(THREE):
        plate(s, 150 + 200 * i, 356, p, 36)
    s.save('01', lang, t['three'])

    # 2: they hang
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f8ead0')
    at = counter(s, 50, 120, 200, last=3, front=220, size=30)
    s.add(long_cat(at(1), at(2), 120))
    hang(s, at, 120, ((3, 5), (3, 2), (7, 3)), 34, 78)
    s.save('02', lang, t['hung'])

    # 3: Oliver at the far end
    s = Sheet(700, 430)
    shop(s, 380)
    s.add(kit.person('oliver', 642, 350, 1.7, -1, 20))
    hx, hy = hand_of(642, 350, 1.7, -1, 20)
    at = counter(s, 40, 280, 124)
    s.add(long_cat(at(1), at(2), 280))
    wide_plate(s, hx, hy - 6, 28)
    s.save('03', lang, t['far'])

    # 4: one hundredth, from near
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f8ead0')
    unit = 6000
    at = lambda v: 400 - unit * (1 - float(Fraction(*v) if isinstance(v, tuple) else v))      # noqa: E731
    s.rect(-20, 190, 740, 44, '#e2bd86', DARK, 2.6)
    s.rect(-20, 234, 740, 200, '#c99a62', DARK, 2.6)
    for i in range(94, 105):
        s.line(at((i, 100)), 190, at((i, 100)), 208, INK, 3)
    s.add(long_cat(at(1), at(1) + 900, 190, k=3.2), nail(at(1), 214, 1.5))
    s.rect(at(1) - 20, 240, 40, 46, CREAM, DARK, 2, r=5)
    s.text(at(1), 275, '1', size=34, bold=True)
    x = at(LAST)
    s.line(x, 214, x, 290, DARK, 2)
    s.add(f'<circle cx="{x:.1f}" cy="214" r="6" fill="#dfe5e8" stroke="{INK}" stroke-width="2"/>')
    wide_plate(s, x, 288, 34)
    s.save('04', lang, t['near'])

    # 5: the sneeze
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f8ead0')
    at = counter(s, 50, 190, 200, last=3, front=220, size=30)
    s.add(f'<g transform="rotate(-5 {at(2)} 190)">{long_cat(at(1), at(2), 186, eyes="open")}</g>')
    hang(s, at, 190, ((3, 5), LAST, (3, 2), (7, 3)), 30, 80, swing=16)
    for a, b in ((-30, -30), (-46, 0), (-34, 26)):
        s.line(at(1) - 12, 152 + b * .3, at(1) + a, 152 + b, INK, 3)
    s.text(130, 96, t['word'], size=40, bold=True, colour=RUST)
    s.save('05', lang, t['sneeze'])

    # 6: under the cat
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#f8ead0')
    at = counter(s, 50, 110, 200, last=3, front=220, size=30)
    hang(s, at, 110, ((3, 5), LAST, (3, 2), (7, 3)), 30, 80)
    s.add(rule_and_pencil(at(1) + 18, 110))
    s.save('06', lang, t['under'])

    # 7: at home
    s = Sheet(700, 400)
    cloth(s, '#dfe8d2')
    at = lambda v: 50 + 200 * float(v)                                              # noqa: E731
    s.line(30, 150, 690, 150, INK, 4)
    for n in range(4):
        s.line(at(n), 138, at(n), 162, INK, 4)
        s.text(at(n), 194, str(n), size=30, bold=True)
    s.add(duck(at(1), at(2), 148))
    for i, p in enumerate(((5, 2), (2, 3), (7, 4), (99, 100), (3, 2), (1, 4), (7, 3), (5, 4))):
        s.add(card(64 + 81.5 * i, 290, p, 29, 72))
    s.save('07', lang, t['home'])


both(draw, TEXT)
