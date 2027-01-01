"""The pictures of S4 9.5: two dice, the board with 36 fields, the cat on the board, the patches of 63, the end of the game, and the dice for home.

The number on each field is ten times its row plus its column. The cat covers four columns, and the assert says that no prime lies under it.
"""
# ruff: noqa: E501
import kit
from lighthouse import CREAM, DARK, GOLD, INK, WOOD, guest, rectangle, room
from sheet import Sheet, both

BROWN, BLUE, RED, CAT, UNDER = '#8a5a2b', '#3f78b5', '#c8452f', '#3b3a36', (2, 4, 5, 6)
FIELDS = [(r, c) for r in range(1, 7) for c in range(1, 7)]
PRIMES = [10 * r + c for r, c in FIELDS if all((10 * r + c) % k for k in range(2, 10 * r + c))]
assert len(FIELDS) == 36 and PRIMES == [11, 13, 23, 31, 41, 43, 53, 61] and not any(n % 10 in UNDER for n in PRIMES)
assert 3 * 21 == 63

TEXT = {
    'en': dict(dice='Two dice show a 3 and a 1, and beside them two empty fields', board='A board with the numbers 11 to 16, 21 to 26 and so on up to 66; a button lies on 31', cat='The cat lies on the board; its body covers the three columns on the right, and its tail covers the second column',
               rows='Sixty-three patches in three rows of twenty-one', end='It is night behind the window; the cat sits before a saucer of cream, the board beside it is empty, two brown, two blue and two red buttons lie on the floor, and Nell, Oliver and Alice look on', home='Two dice show a 3 and a 5'),
    'vi': dict(dice='Hai con xúc xắc ra 3 và 1, bên cạnh có hai ô trống', board='Bàn cờ có các số từ 11 đến 16, từ 21 đến 26, cứ thế cho đến 66; trên ô 31 có một chiếc cúc', cat='Con mèo nằm trên bàn cờ; thân nó che ba cột bên phải, đuôi nó che cột thứ hai',
               rows='Sáu mươi ba ô vải xếp thành ba hàng, mỗi hàng hai mươi mốt ô', end='Ngoài cửa sổ trời đã tối; con mèo ngồi trước đĩa sữa, bàn cờ bên cạnh trống trơn, trên sàn có hai chiếc cúc nâu, hai chiếc xanh và hai chiếc đỏ, cô Nell, Oliver và Alice đứng nhìn', home='Hai con xúc xắc ra 3 và 5'),
}


def nell(x, y, k, arm):
    """Nell with a pencil behind each ear. One of them looks out on the far side of her head."""
    hy = -119
    pencil = lambda a, b, c, d: f'<path d="M{a} {b} L{c} {d}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M{a} {b} L{c} {d}" stroke="{GOLD}" stroke-width="3.6" stroke-linecap="round"/>'  # noqa: E731
    at = lambda g: f'<g transform="translate({x} {y}) scale({k})">{g}</g>'                                                                                                                                    # noqa: E731
    return at(pencil(12, hy - 2, 25, hy - 15)) + guest('nell', x, y, k, 1, arm) + at(pencil(-22, hy + 6, 1, hy - 7))


def die(x, y, n, a=90, turn=0):
    """A die from above; (x, y) is its middle."""
    spots = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[n]
    assert len(spots) == n
    return (f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-a / 2}" y="{-a / 2}" width="{a}" height="{a}" rx="{a * .16}" fill="#fffdf7" stroke="{INK}" stroke-width="2.6"/>'
            + ''.join(f'<circle cx="{u * a * .27:.1f}" cy="{v * a * .27:.1f}" r="{a * .09:.1f}" fill="{INK}"/>' for u, v in spots) + '</g>')


def button(x, y, k=1.0, colour=BROWN):
    holes = ''.join(f'<circle cx="{a}" cy="{b}" r="2.7" fill="{CREAM}"/>' for a in (-5, 5) for b in (-5, 5))
    return f'<g transform="translate({x} {y}) scale({k})"><circle r="19" fill="{colour}" stroke="{INK}" stroke-width="2"/><circle r="13" fill="none" stroke="{INK}" stroke-width="1.2" opacity=".5"/>{holes}</g>'


def board(s, x, y, a, buttons=()):
    s.rect(x - 14, y - 14, 6 * a + 28, 6 * a + 28, WOOD, DARK, 2.4, r=8)
    for r, c in FIELDS:
        u, v, n = x + (c - 1) * a, y + (r - 1) * a, 10 * r + c
        s.rect(u, v, a, a, '#f7e7bf' if (r + c) % 2 else '#fffaf0', INK, 1.4)
        s.text(u + a / 2, v + a * .66, n, size=round(a * .46), bold=True)
        if n in buttons:
            s.add(f'<g opacity=".93">{button(u + a * .83, v + a * .19, .54)}</g>')


def sleeper(s, x, y, a):
    """The cat from above, stretched out on the board whose first field is at (x, y): head below the board, tail over the upper edge and down the second column."""
    left, right, top, low = x + 3 * a + 3, x + 6 * a + 14, y - 16, y + 6 * a + 4
    mid = (left + right) / 2
    s.path(f'M{mid - 30} {top + 30} C{mid - 60} {top - 66} {x + 1.5 * a} {top - 72} {x + 1.5 * a} {top + 34} V{y + 5.72 * a}', stroke=CAT, width=round(a * .74), opacity=0, extra='stroke-linecap="round"')
    s.path(f'M{x + 1.5 * a - 15} {y + 5.6 * a} h30 M{x + 1.5 * a - 20} {y + 5.35 * a} h40', stroke='#77736b', width=5, opacity=0, extra='stroke-linecap="round"')
    s.path(f'M{left + 64} {top - 14} Q{mid} {top - 30} {right - 64} {top - 14} Q{right + 14} {top + 4} {right + 18} {top + 110} Q{right - 8} {(top + low) / 2 + 30} {right + 6} {low - 66} Q{right + 4} {low + 2} {right - 34} {low + 4} H{left + 34} Q{left - 2} {low + 2} {left} {low - 66} V{top + 90} Q{left} {top + 2} {left + 64} {top - 14} Z', fill=CAT, stroke=INK, width=2)
    s.path(f'M{left + 20} {top + 12} Q{left + 88} {top + 30} {left + 62} {top + 104} Q{left + 46} {top + 132} {left + 4} {top + 126} M{right - 6} {top + 12} Q{right - 74} {top + 30} {right - 48} {top + 104} Q{right - 32} {top + 132} {right + 12} {top + 126}', stroke='#77736b', width=3, opacity=0, extra='stroke-linecap="round"')
    for i in range(3):
        v = top + 186 + i * 56
        s.path(f'M{left + 8} {v} q26 12 48 2 M{right - 8} {v} q-26 12 -48 2', stroke='#77736b', width=5, opacity=0, extra='stroke-linecap="round"')
    for d in (-1, 1):
        s.add(f'<ellipse cx="{mid + d * 74}" cy="{low + 8}" rx="19" ry="26" fill="{CAT}" stroke="{INK}" stroke-width="2"/><path d="M{mid + d * 74 - 6} {low + 22} v9 M{mid + d * 74 + 6} {low + 22} v9" stroke="#77736b" stroke-width="2.6"/>')
    hy = low + 12
    s.add(f'<path d="M{mid - 46} {hy - 16} L{mid - 54} {hy - 62} L{mid - 14} {hy - 42} Z M{mid + 46} {hy - 16} L{mid + 54} {hy - 62} L{mid + 14} {hy - 42} Z" fill="{CAT}" stroke="#77736b" stroke-width="2.4" stroke-linejoin="round"/><ellipse cx="{mid}" cy="{hy}" rx="54" ry="44" fill="{CAT}" stroke="#77736b" stroke-width="2.4"/>'
          f'<path d="M{mid - 32} {hy - 2} q10 9 20 0 M{mid + 12} {hy - 2} q10 9 20 0 M{mid - 10} {hy + 22} q5 6 10 0 q5 6 10 0" fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round"/><path d="M{mid - 5} {hy + 12} h10 l-5 7 Z" fill="#d98a8a"/>'
          f'<path d="M{mid - 26} {hy + 16} l-44 -6 M{mid - 26} {hy + 22} l-42 8 M{mid + 26} {hy + 16} l44 -6 M{mid + 26} {hy + 22} l42 8" stroke="#cfc8b8" stroke-width="1.8"/>')


def cloth_top(s, colour='#dfe6d3'):
    s.rect(0, 0, s.w, s.h, colour)
    for y in range(46, s.h, 62):
        s.line(0, y, s.w, y, '#cdd8bd', 1.8)


def draw(lang, t, num):
    # 1: a three and a one
    s = Sheet(700, 190)
    cloth_top(s)
    s.add(die(120, 95, 3, 100, -9), die(262, 97, 1, 100, 7))
    for x in (430, 570):
        s.add(f'<rect x="{x - 52}" y="43" width="104" height="104" fill="#fffaf0" stroke="{INK}" stroke-width="2" stroke-dasharray="8 6"/>')
        s.text(x, 114, '?', DARK, size=54, bold=True)
    s.save('01', lang, t['dice'])

    # 2: the board
    a = 68
    s = Sheet(700, 480)
    cloth_top(s)
    x = 350 - 3 * a
    board(s, x, 36, a, (31,))
    s.save('02', lang, t['board'])

    # 3: the cat on the board
    s = Sheet(700, 610)
    cloth_top(s)
    board(s, x, 96, a, (31,))
    sleeper(s, x, 96, a)
    s.save('03', lang, t['cat'])

    # 4: three rows of twenty-one
    s = Sheet(700, 150)
    cloth_top(s)
    a = 31.5
    rectangle(s, 350 - 10.5 * a, 28, 21, 3, a, 'cloth')
    s.save('04', lang, t['rows'])

    # 5: the end of the game
    s = Sheet(700, 560)
    wx, wy = 470, 104
    room(s, 600, floor=236, window=(wx, wy))
    s.path(f'M{wx - 42} {wy + 56} V{wy - 18} A42 42 0 0 1 {wx + 42} {wy - 18} V{wy + 56} Z', fill='#2c3654')
    s.rect(wx - 42, wy + 14, 84, 42, '#1b2a44')
    s.add(f'<circle cx="{wx + 20}" cy="{wy - 24}" r="9" fill="#fff3c4"/>', *[f'<circle cx="{wx + u}" cy="{wy + v}" r="2" fill="#fff"/>' for u, v in ((-26, -14), (-12, -38), (-20, 4), (28, 4))])
    s.path(f'M{wx - 42} {wy + 56} V{wy - 18} A42 42 0 0 1 {wx + 42} {wy - 18} V{wy + 56} Z M{wx} {wy - 60} V{wy + 56} M{wx - 42} {wy} H{wx + 42}', stroke=DARK, width=5, opacity=0)
    s.add(nell(74, 430, 1.5, -40), kit.person('oliver', 560, 400, 1.5, -1, -50), kit.person('alice', 642, 410, 1.5, -1, -30))
    s.add('<g transform="translate(152 206) rotate(-4)">')
    board(s, 0, 0, 42)
    s.add('</g>')
    s.add(kit.cat(478, 440, 1.5), f'<ellipse cx="548" cy="452" rx="40" ry="13" fill="#9dc3d6" stroke="{INK}" stroke-width="2"/><ellipse cx="548" cy="448" rx="30" ry="8" fill="#fffdf4" stroke="{INK}" stroke-width="1.4"/>')
    for u, v, c in ((70, 500, BLUE), (176, 524, BROWN), (286, 520, RED), (402, 524, BLUE), (500, 516, RED), (624, 510, BROWN)):
        s.add(button(u, v, .9, c))
    s.save('05', lang, t['end'])

    # 6: a three and a five
    s = Sheet(700, 190)
    cloth_top(s, '#e6edf2')
    s.add(die(270, 97, 3, 104, 8), die(430, 94, 5, 104, -11))
    s.save('06', lang, t['home'])


both(draw, TEXT)
