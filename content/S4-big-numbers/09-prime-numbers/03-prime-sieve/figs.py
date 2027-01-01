"""The pictures of S4 9.3: the blanket with a hundred numbers after each moth, the blanket in the morning, and the sheet for home.

The holes are calculated: a moth keeps its own patch and eats each later patch that its jumps reach. Nothing is marked by hand.
"""
# ruff: noqa: E501
import kit
from lighthouse import DARK, GOLD, INK, WOOD, guest, room
from sheet import Sheet, both

SIZE, MOTHS, SMALL = 100, (2, 3, 5, 7), 50
NIGHT, SEAM, PASTEL = '#2c3654', '#a39a8c', ('#f0b9b4', '#b5d2e6', '#f4dd98', '#bfe0c8', '#d5c5e4')


def eaten(size, moths):
    return {n for m in moths for n in range(2 * m, size + 1, m)} | {1}


LEFT = [n for n in range(1, SIZE + 1) if n not in eaten(SIZE, MOTHS)]
assert LEFT == [n for n in range(2, SIZE + 1) if all(n % k for k in range(2, n))] and len(LEFT) == 25

TEXT = {
    'en': dict(start='A blanket with the numbers 2 to 100 in ten rows of ten; the corner with the 1 is cut off, patch 4 is a hole, a moth sits on patch 2, and a black cat looks up at it', two='The blanket after the first moth; the moth sleeps on patch 2', three='The blanket after the second moth; the moths sleep on 2 and 3',
               seven='The blanket after the third moth; the fourth moth sits on patch 7', all='The blanket after all four moths; they sleep on 2, 3, 5 and 7, and the cat still looks up', morning='In the morning: the blanket full of holes hangs on a line in front of the window, four moths sleep on 2, 3, 5 and 7, Nell holds the patch with the 1, and Oliver, Alice and the cat look at it',
               home='A sheet with five rows of ten numbers; the 1 is crossed out, the 2 has a ring, and 4, 6 and 8 are coloured'),
    'vi': dict(start='Tấm chăn có các số từ 2 đến 100, mười hàng, mỗi hàng mười ô; góc có số 1 đã bị cắt, ô số 4 là một lỗ thủng, trên ô số 2 có một con nhậy, bên dưới có con mèo đen ngước nhìn', two='Tấm chăn sau khi con nhậy thứ nhất ăn xong; nó ngủ trên ô số 2', three='Tấm chăn sau khi con nhậy thứ hai ăn xong; hai con ngủ trên ô số 2 và ô số 3',
               seven='Tấm chăn sau khi con nhậy thứ ba ăn xong; con thứ tư đậu trên ô số 7', all='Tấm chăn sau khi cả bốn con nhậy ăn xong; chúng ngủ trên các ô 2, 3, 5 và 7, con mèo vẫn ngước nhìn', morning='Buổi sáng: tấm chăn đầy lỗ thủng treo trên dây trước cửa sổ, bốn con nhậy ngủ trên các ô 2, 3, 5 và 7, cô Nell cầm ô vải số 1, Oliver, Alice và con mèo đứng nhìn',
               home='Tờ giấy có năm hàng, mỗi hàng mười số; số 1 bị gạch, số 2 được khoanh tròn, các số 4, 6 và 8 đã tô màu'),
}


def nell(x, y, k, arm):
    """Nell with a pencil behind each ear. One of them looks out on the far side of her head."""
    hy = -119
    pencil = lambda a, b, c, d: f'<path d="M{a} {b} L{c} {d}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M{a} {b} L{c} {d}" stroke="{GOLD}" stroke-width="3.6" stroke-linecap="round"/>'  # noqa: E731
    at = lambda g: f'<g transform="translate({x} {y}) scale({k})">{g}</g>'                                                                                                                                    # noqa: E731
    return at(pencil(12, hy - 2, 25, hy - 15)) + guest('nell', x, y, k, 1, arm) + at(pencil(-22, hy + 6, 1, hy - 7))


def moth(x, y, k=1.0, turn=0):
    """A small grey moth with closed wings, seen from above."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"><path d="M-3 -11 Q-8 -19 -13 -18 M3 -11 Q8 -19 13 -18" fill="none"/>'
            f'<path d="M0 -9 Q-22 -4 -19 14 Q-8 15 0 6 Q8 15 19 14 Q22 -4 0 -9 Z" fill="#a9a59f"/><path d="M-13 5 h.1 M13 5 h.1" stroke-width="4"/><ellipse cx="0" cy="1" rx="4.6" ry="11" fill="#86827c"/><circle cx="-2.4" cy="-8" r="1" fill="{INK}"/><circle cx="2.4" cy="-8" r="1" fill="{INK}"/></g>')


def blanket(s, x, y, a, gone, beds=(), font=25, size=SIZE):
    """Ten patches in a row. What is gone is not drawn at all, so one sees the night or the morning through the hole. The seams stay, because the moths eat only cloth."""
    for n in range(2, size + 1):
        r, c = divmod(n - 1, 10)
        s.rect(round(x + c * a, 1), round(y + r * a, 1), a, a, 'none', SEAM, max(1.2, a * .03))
    for n in range(1, size + 1):
        r, c = divmod(n - 1, 10)
        if n in gone:
            continue
        u, v = x + c * a, y + r * a
        s.add(f'<rect x="{u + .7:.1f}" y="{v + .7:.1f}" width="{a - 1.4:.1f}" height="{a - 1.4:.1f}" fill="{PASTEL[(c + 2 * r) % 5]}" stroke="{INK}" stroke-width="1.5"/><rect x="{u + a * .1:.1f}" y="{v + a * .1:.1f}" width="{a * .8:.1f}" height="{a * .8:.1f}" fill="none" stroke="#fff" stroke-width="{max(1, a * .03):.1f}" stroke-dasharray="{a * .1:.1f} {a * .07:.1f}"/>')
        s.text(u + a / 2, v + (a * .49 if n in beds else a * .64), n, size=font, bold=True)
        if n in beds:
            s.add(moth(u + a / 2, v + a * .76, a * .0131))


def line(s, y, x0, x1, colour):
    s.path(f'M{x0} {y} H{x1}', stroke=colour, width=4, opacity=0)


def pegs(s, x0, a, gone, y, h=24):
    """The blanket hangs by the same patches at night and in the morning. Where the cloth is eaten, the peg has fallen off."""
    for x in [x0 + a * (n - .5) for n in (2, 5, 7, 10) if n not in gone]:
        s.rect(x - 4, y - 9, 8, h, WOOD, DARK, 1.4, r=2)


def night(name, lang, words, gone, beds, cat=False):
    h = 800 if cat else 690
    s = Sheet(700, h)
    s.rect(0, 0, 700, h, NIGHT)
    if cat:
        s.rect(0, 752, 700, 48, '#6b7599')
        s.add(kit.cat(600, 786, 1.0, '#10131f', -1))
    a, x, y = 64, 30, 34
    line(s, 26, 0, 700, '#cfc6b2')
    blanket(s, x, y, a, gone, beds)
    pegs(s, x, a, gone, 28)
    s.save(name, lang, words)


def draw(lang, t, num):
    night('01', lang, t['start'], {1, 4}, (2,), cat=True)
    night('02', lang, t['two'], eaten(SIZE, (2,)), (2,))
    night('03', lang, t['three'], eaten(SIZE, (2, 3)), (2, 3))
    gone = eaten(SIZE, (2, 3, 5))
    assert [n for n in range(14, 101, 7) if n not in gone] == [49, 77, 91]
    night('04', lang, t['seven'], gone, (2, 3, 5, 7))
    night('05', lang, t['all'], eaten(SIZE, MOTHS), MOTHS, cat=True)

    # 6: the morning
    s = Sheet(700, 700)
    room(s, 600, floor=570, window=None)
    s.rect(84, 20, 532, 476, '#dff0f4', WOOD, 9, r=6)
    s.add('<circle cx="588" cy="86" r="20" fill="#f6d365"/>')
    s.path('M89 410 Q130 402 170 410 T250 410 T330 410 T410 410 T490 410 T570 410 T611 410 V491 H89 Z', fill='#9dcbd8')
    line(s, 40, 0, 700, '#8d7a5b')
    a, gone = 44, eaten(SIZE, MOTHS)
    blanket(s, 350 - 5 * a, 42, a, gone, MOTHS, font=22)
    pegs(s, 350 - 5 * a, a, gone, 37, 19)
    s.add(nell(92, 684, 1.3, 20))
    s.add(f'<g transform="translate(134 536) rotate(8)"><rect width="40" height="40" fill="{PASTEL[0]}" stroke="{INK}" stroke-width="2"/><rect x="4" y="4" width="32" height="32" fill="none" stroke="#fff" stroke-width="1.4" stroke-dasharray="4 3"/></g>')
    s.text(152, 566, '1', size=26, bold=True)
    s.add(kit.person('alice', 540, 684, 1.35, -1, 30), kit.person('oliver', 634, 688, 1.35, -1, -60), kit.cat(330, 684, 1.2, INK, 1))
    s.save('06', lang, t['morning'])

    # 7: the sheet for home
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#e9ddc8')
    s.rect(18, 10, 664, 330, '#fffdf7', DARK, 2)
    a, x, y = 62, 40, 20
    for n in range(1, SMALL + 1):
        r, c = divmod(n - 1, 10)
        u, v = x + c * a, y + r * a
        s.rect(u, v, a, a, '#a9cbe6' if n in (4, 6, 8) else '#ffffff', INK, 1.6)
        s.text(u + a / 2, v + a * .64, n, size=26, bold=True)
        if n == 1:
            s.path(f'M{u + 12} {v + 12} L{u + a - 12} {v + a - 12} M{u + a - 12} {v + 12} L{u + 12} {v + a - 12}', stroke='#c03d0a', width=4, opacity=0)
        if n == 2:
            s.add(f'<circle cx="{u + a / 2}" cy="{v + a / 2}" r="25" fill="none" stroke="#2c6fa6" stroke-width="4"/>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
