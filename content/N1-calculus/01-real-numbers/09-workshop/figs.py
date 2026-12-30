import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import named, pennies, thirds

GREEN, WOOD, DARK, COPPER, COAT, POCKET = '#4d7c5a', '#e2c79c', '#8a5a2b', '#c98a4b', '#2c5f6e', '#3f7888'

TEXT = {
    'en': dict(
        left='1 left over', short='1 missing', crease='crease', fold='fold', first='first sheet', second='second sheet', book='The book', names='She names', bank='bank', church='church', whistle=False,
        titles=['Nine pennies as two squares of four and one penny more, and forty-nine pennies as two squares of twenty-five with one place empty',
                'Two sheets of paper, one with an arrow that folds its short side onto its long side and with a slanting crease that is the diagonal of a square, the other with its long side marked in the same colour',
                'A page with the line 0.2, and a line from 0 to 1 in thirds, the middle one coloured, with a passenger at 0.5',
                'A coat with twelve pockets: in eleven of them there is something to see, and the last one is new',
                'A river in the evening, with lamps that crowd towards the far bank, and a church on the hill behind it']),
    'vi': dict(
        left='thừa 1', short='thiếu 1', crease='nếp gấp', fold='gấp', first='tờ thứ nhất', second='tờ thứ hai', book='Sổ khách', names='Cô gọi tên', bank='bờ sông', church='nhà thờ', whistle=True,
        titles=['Chín xu xếp thành hai hình vuông bốn xu và thừa một xu, bốn mươi chín xu xếp thành hai hình vuông hai mươi lăm xu thì trống một chỗ',
                'Hai tờ giấy, một tờ có mũi tên gấp cạnh ngắn lên cạnh dài và có nếp gấp chéo là đường chéo của một hình vuông, tờ kia có cạnh dài tô cùng màu',
                'Trang sổ có dòng 0,2, và đoạn từ 0 đến 1 chia ba, phần giữa tô màu, có người khách ở 0,5',
                'Chiếc áo khoác mười hai túi: mười một túi có đồ thò ra, chiếc cuối cùng là túi mới',
                'Dòng sông buổi tối, dãy đèn dày dần về phía bờ bên kia, và ngôi nhà thờ trên ngọn đồi sau bờ']),
}


def coins(s, x, y, n, step, empty=False):
    """n rows of n pennies with the corner at (x, y); the last one can be an empty place."""
    for i in range(n * n):
        cx, cy, r = x + (i % n + .5) * step, y + (i // n + .5) * step, step * .42
        if empty and i == n * n - 1:
            s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="white" stroke="#a8492e" stroke-width="2.5" stroke-dasharray="4 3"/>')
        else:
            s.add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{COPPER}" stroke="{DARK}" stroke-width="1.5"/>')


def squares(t, num):
    s = Sheet(700, 336)
    for (a, b, d), step, top in zip(pennies(2), (30, 26), (18, 144), strict=True):
        w = 7 * 26
        mid = top + a * step / 2
        coins(s, 30 + (w - a * step) / 2, top, a, step)
        s.arrow(232, mid, 284, mid, INK, 2.5)
        coins(s, 316 + (130 - b * step) / 2, mid - b * step / 2, b, step)
        coins(s, 470 + (130 - b * step) / 2, mid - b * step / 2, b, step, empty=d < 0)
        if d > 0:
            coins(s, 634, mid - step / 2, 1, step)
        s.text(650, mid + (38 if d > 0 else 6), t['left' if d > 0 else 'short'], '#a8492e', bold=True)
    return s


def sheets(t, num):
    s = Sheet(700, 330)
    k, top = .86, 24
    w, h = 210 * k, 297 * k
    x = 110
    s.rect(x, top, w, h, 'white', INK, 2)
    s.path(f'M{x} {top}H{x + w}L{x} {top + w}Z', PALE, opacity=.8)
    s.line(x, top + w, x + w, top + w, GREY, 1.5, '6 5')
    s.line(x, top + w, x + w, top, ORANGE, 4)
    s.line(x, top, x + w, top, BLUE, 5)
    s.line(x + w, top, x + w, top + w, BLUE, 5)
    s.path(f'M{x + 22} {top + 14}Q{x + w * .72:.1f} {top + w * .28:.1f} {x + w - 16:.1f} {top + w - 34:.1f}', stroke=GREY, width=2.5, extra='stroke-dasharray="7 5"')
    s.arrow(x + w - 21, top + w - 48, x + w - 13, top + w - 24, GREY, 2.5)
    s.text(x + 34, top + 64, t['fold'], at='start', bold=True)
    s.text(x + w * .3, top + w - 12, t['crease'], '#a8492e', at='start', bold=True)
    s.text(x + w / 2, top - 8, '210', bold=True)
    s.text(x - 10, top + w / 2 + 5, '210', at='end', bold=True)
    s.text(x + w / 2, top + h + 28, t['first'])
    x = 410
    s.rect(x, top, w, h, 'white', INK, 2)
    s.line(x, top, x, top + h, ORANGE, 4)
    s.text(x + w / 2, top - 8, '210', bold=True)
    s.text(x - 12, top + h / 2 + 5, '297', '#a8492e', at='end', bold=True)
    s.text(x + w / 2, top + h + 28, t['second'])
    return s


def game(t, num):
    s = Sheet(700, 210)
    page = [.2]
    (_, a, b), who = thirds(page)[0], named(page)
    s.rect(24, 28, 150, 154, '#fffaf0', INK, 2, r=4)
    s.text(99, 54, t['book'], bold=True)
    for i in range(4):
        s.line(40, 88 + i * 28, 158, 88 + i * 28, PALE, 2)
        s.text(50, 82 + i * 28, i + 1, '#6d675a', at='start', size=15)
    s.text(104, 82, num(page[0], 1), bold=True)

    def at(v):
        return 232 + float(v) * 420
    y = 104
    s.rect(at(a), y - 11, at(b) - at(a), 22, ORANGE, opacity=.6)
    s.line(at(0), y, at(1), y, INK, 2.5)
    for v, words in ((0, '0'), (1 / 3, '1/3'), (2 / 3, '2/3'), (1, '1')):
        s.line(at(v), y - 13, at(v), y + 13, INK, 2)
        s.text(at(v), y + 36, words)
    s.dot(at(page[0]), y, INK, 7)
    s.text(at(page[0]), y - 22, num(page[0], 1), bold=True)
    x = at(who)
    s.path(f'M{x - 7:.1f} {y}V{y - 15}Q{x:.1f} {y - 28} {x + 7:.1f} {y - 15}V{y}Z', GREEN)
    s.dot(x, y - 31, GREEN, 6.5)
    s.text(x, y - 50, f"{t['names']} {num(float(who), 1)}", '#3b6347', bold=True)
    return s


def things(whistle):
    """The eleven things, each drawn around (0, 0), where the top edge of the pocket runs."""
    peg = f'<path d="M-9 14L-7 -24H-1V14ZM9 14L7 -24H1V14Z" fill="{WOOD}" stroke="{DARK}" stroke-width="1.5"/><path d="M-9 -10H9" stroke="{INK}" stroke-width="3"/>'
    string = f'<circle cy="-8" r="16" fill="{ORANGE}" stroke="{DARK}" stroke-width="1.5"/><path d="M-14 -14Q0 -4 14 -14M-15 -6Q0 5 15 -6M-8 -21Q4 -10 6 6M14 -16Q26 -26 34 -12" fill="none" stroke="{DARK}" stroke-width="1.5"/>'
    sock = f'<path d="M-8 14V-26H8V14Z" fill="#b5473c" stroke="{INK}" stroke-width="1.5"/><path d="M-8 -20H8M-8 -12H8M-8 -4H8" stroke="white" stroke-width="3"/>'
    stamp = f'<rect x="-14" y="-26" width="28" height="36" fill="white" stroke="{GREY}" stroke-width="2.5" stroke-dasharray="3 2.5"/><rect x="-9" y="-21" width="18" height="24" fill="{BLUE}"/><path d="M-6 -6L0 -16L6 -6Z" fill="white"/>'
    bun = f'<path d="M-20 6C-22 -26 22 -26 20 6Z" fill="#c98a4b" stroke="{DARK}" stroke-width="1.5"/><g fill="{INK}"><circle cx="-8" cy="-8" r="2.2"/><circle cx="1" cy="-13" r="2.2"/><circle cx="9" cy="-6" r="2.2"/></g>'
    bolt = f'<path d="M-4 14V-14H4V14Z" fill="#8f949b" stroke="{INK}" stroke-width="1.5"/><path d="M-11 -24H11V-13H-11Z" fill="#8f949b" stroke="{INK}" stroke-width="1.5"/>'
    bill = f'<path d="M-15 12L-11 -28L15 -25L12 12Z" fill="white" stroke="{INK}" stroke-width="1.5"/><path d="M-7 -21L10 -19M-7 -14L9 -12M-8 -7L2 -6" stroke="{GREY}" stroke-width="2"/>'
    snail = f'<path d="M-20 1Q-24 -12 -17 -14M-20 -13L-23 -22M-16 -14L-14 -22M-20 0H16" fill="none" stroke="#a08c5b" stroke-width="5" stroke-linecap="round"/><circle cx="3" cy="-11" r="12" fill="{WOOD}" stroke="{DARK}" stroke-width="1.5"/>'
    snail += f'<path d="M3 -11a4 4 0 0 1 5 4a7 7 0 0 1 -12 -2a8 8 0 0 1 14 -5" fill="none" stroke="{DARK}" stroke-width="1.8"/>'
    crust = f'<path d="M-15 10L-19 -14Q-12 -28 4 -24Q20 -22 17 -8L11 -10L8 -2L2 -4L0 10Z" fill="{WOOD}" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"/>'
    if whistle:
        crust = f'<circle cx="-5" cy="-8" r="11" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/><path d="M-5 -19H20V-9H5" fill="{ORANGE}" stroke="{INK}" stroke-width="1.5"/><circle cx="-5" cy="-8" r="4" fill="{INK}"/>'
    key = '<circle cy="-20" r="8" fill="none" stroke="#c79a2b" stroke-width="4.5"/><path d="M0 -12V14" stroke="#c79a2b" stroke-width="5"/>'
    pea = f'<circle cy="-7" r="7.5" fill="#7fa650" stroke="{INK}" stroke-width="1.5"/>'
    return [peg, string, sock, stamp, bun, bolt, bill, snail, crust, key, pea]


def coat(t, num):
    s = Sheet(700, 392)
    s.line(350, 4, 350, 22, INK, 3)
    s.path('M300 40Q350 8 400 40', stroke=DARK, width=6)
    s.path('M298 36L166 70L118 250L166 262L188 176L176 378H524L512 176L534 262L582 250L534 70L402 36L350 84Z', COAT, INK, 2.5, extra='stroke-linejoin="round"')
    s.path('M298 36L318 104L350 84L382 104L402 36L350 84Z', '#244f5c', INK, 2, extra='stroke-linejoin="round"')
    s.line(350, 84, 350, 378, INK, 2)
    stuff = things(t['whistle'])
    for i in range(12):
        x, y = (222, 304, 396, 478)[i % 4], (142, 228, 314)[i // 4]
        new = i == 11
        if not new:
            s.add(f'<g transform="translate({x} {y})">{stuff[i]}</g>')
        s.path(f'M{x - 32} {y}H{x + 32}V{y + 38}Q{x + 32} {y + 48} {x + 22} {y + 48}H{x - 22}Q{x - 32} {y + 48} {x - 32} {y + 38}Z', ORANGE if new else POCKET, INK, 2)
        s.path(f'M{x - 26} {y + 6}V{y + 36}Q{x - 26} {y + 42} {x - 20} {y + 42}H{x + 20}Q{x + 26} {y + 42} {x + 26} {y + 36}V{y + 6}', stroke='white', width=1.8, extra='stroke-dasharray="5 4"')
    s.path('M504 320C560 300 560 350 604 322', stroke='white', width=4)
    s.path('M504 320C560 300 560 350 604 322', stroke=DARK, width=1.8)
    s.line(600, 324, 640, 300, INK, 3)
    s.add(kit.cat(80, 380, .9))
    return s


def lamps(t, num):
    s = Sheet(700, 300)
    x1, x2, y = 150, 520, 220
    s.rect(0, 0, 700, 300, '#2f4058')
    s.path('M0 214H700V300H0Z', '#46678a')
    s.path('M524 300V214Q572 190 592 128Q620 96 660 112Q690 122 700 134V300Z', '#33513c')
    s.path('M522 214Q528 207 546 205V300H522Z', '#5d7d4c')
    s.path('M0 212H132L150 218V300H0Z', '#7b5f3f')
    s.path('M606 112V72H620V34L632 8L644 34V112Z', '#f3ecd9', INK, 1.5)
    s.path('M620 34L632 8L644 34Z', '#a8492e', INK, 1.5)
    s.path('M600 74L620 56V74Z', '#a8492e', INK, 1.5)
    s.rect(627, 50, 10, 16, '#f2c14e')
    s.line(632, 0, 632, 9, 'white', 2)
    for k in range(1, 9):
        x = x2 - (x2 - x1) / 2 ** k
        r = max(1.4, 8 / 1.45 ** (k - 1))
        s.add(f'<circle cx="{x:.1f}" cy="{y - 42}" r="{2.6 * r:.1f}" fill="#f2c14e" opacity=".28"/>')
        s.line(x, y + 8, x, y - 42, '#1f2937', max(.8, 3.5 / 1.3 ** (k - 1)))
        s.add(f'<circle cx="{x:.1f}" cy="{y - 42}" r="{r:.1f}" fill="#ffe08a"/>')
        s.line(x, y + 14, x, y + 14 + 4 * r, '#f2c14e', max(.8, r / 2), '4 4')
    s.add(kit.person('oliver', 52, 214, .8), kit.person('alice', 98, 214, .8, 1, 10))
    s.text(484, 280, t['bank'], 'white', at='end', bold=True)
    s.arrow(490, 275, 530, 275, 'white', 2.5)
    s.text(594, 44, t['church'], 'white', at='end', bold=True)
    return s


PICTURES = [squares, sheets, game, coat, lamps]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
