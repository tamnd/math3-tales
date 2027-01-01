"""The pictures of S1 5.3: a tray with lemons at one end and plums at the other. Two children sit opposite, and the tray turns half round.

The fruit is data: places on the tray, seen from above. A half turn sends (x, y) to (-x, -y), so no fruit can be lost.
"""
import runpy
from pathlib import Path

import kit
from landing import DARK, INK, RUST, guest, jump, rope_ring
from sheet import Sheet, both

A = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'adding.py'))
lemon, plum, slate, word, oar, tray = (A[n] for n in 'lemon plum slate word oar tray'.split())
DRAW = dict(lemon=lemon, plum=plum)

TRAY = [('lemon', -190, -42), ('lemon', -120, 2), ('lemon', -192, 44)] + [('plum', x, y) for y in (-32, 34) for x in (40, 110, 180)]
TURNED = [(kind, -x, -y) for kind, x, y in TRAY]
LEMONS, PLUMS = (sum(kind == name for kind, _, _ in TRAY) for name in ('lemon', 'plum'))
assert (LEMONS, PLUMS, len(TRAY)) == (3, 6, 9)


def read(tray, side=1):
    """What somebody writes who reads the tray from the own left: side 1 sits at the lower edge of the sheet, and -1 sits opposite."""
    order = [kind for kind, x, _ in sorted(tray, key=lambda thing: side * thing[1])]
    first = order.count(order[0])
    assert order[:first] == [order[0]] * first                          # each end has one kind
    return first, len(order) - first


assert read(TRAY) == read(TURNED, -1) == (3, 6) and read(TRAY, -1) == read(TURNED) == (6, 3)
LONG, SHORT = list(range(LEMONS + 1, 10)), list(range(PLUMS + 1, 10))
assert len(LONG) == 6 and len(SHORT) == 3 and LONG[-1] == SHORT[-1] == 9


def plus(pair):
    return f'{pair[0]} + {pair[1]}'


def oliver_back(x, y, k=1.0):
    """Oliver from behind, down to his belt; (x, y) is the middle of the lower edge."""
    shirt, hair = '#2f6f8f', '#8a5a2b'
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-40 -20 Q-50 -62 -20 -66 H20 Q50 -62 40 -20 V0 H-40 Z" fill="{shirt}"/><path d="M-43 -44 H43 M-42 -26 H42 M-40 -8 H40" stroke="#fff" stroke-width="6" opacity=".75"/>'
            f'<path d="M-38 -50 L-62 -84 M38 -50 L62 -84" stroke="{shirt}" stroke-width="17" stroke-linecap="round"/><circle cx="-64" cy="-88" r="9" fill="{kit.SKIN}"/><circle cx="64" cy="-88" r="9" fill="{kit.SKIN}"/>'
            f'<rect x="-9" y="-78" width="18" height="16" fill="{kit.SKIN}"/><circle cy="-100" r="30" fill="{hair}"/><circle cx="-30" cy="-96" r="6" fill="{kit.SKIN}"/><circle cx="30" cy="-96" r="6" fill="{kit.SKIN}"/><path d="M-6 -128 l6 -16 l5 16 Z" fill="{hair}"/></g>')


def string(s, x, y, turn=0):
    """The red string round a left wrist, with a small bow."""
    s.add(f'<g transform="translate({x} {y}) rotate({turn})" stroke="#c8321f" stroke-linecap="round" fill="none"><path d="M-9 0 H9" stroke-width="7"/><path d="M0 0 q-9 9 -4 14 M0 0 q9 7 6 15" stroke-width="3"/></g>')


def sitter(s, x, y, who, turn):
    """Oliver or Alice from above, at the table, looking up the sheet (turn 0) or down (turn 180). The string is on the left wrist."""
    coat, hair = dict(oliver=('#2f6f8f', '#8a5a2b'), alice=('#d9a41c', '#2f2320'))[who]
    arms = f'<path d="M-46 12 L-66 -42 M46 12 L66 -42" stroke="{INK}" stroke-width="23"/><path d="M-46 12 L-66 -42 M46 12 L66 -42" stroke="{coat}" stroke-width="19"/>'
    hands = ''.join(f'<circle cx="{a}" cy="-56" r="12" fill="{kit.SKIN}" stroke="{INK}" stroke-width="2"/>' for a in (-71, 71))
    stripes = '<path d="M-44 2 V30 M-24 -4 V34 M24 -4 V34 M44 2 V30" stroke="#fff" stroke-width="5" opacity=".75"/>' if who == 'oliver' else ''
    face = f'<ellipse cy="-14" rx="25" ry="24" fill="{kit.SKIN}" stroke="{INK}" stroke-width="2"/><path d="M-5 -36 Q0 -46 5 -36" fill="{kit.SKIN}" stroke="{INK}" stroke-width="2"/>'
    top = f'<circle r="29" fill="{hair}"/>' + (f'<path d="M-7 -8 L0 -24 L9 -8 Z" fill="#6f4520"/>' if who == 'oliver' else f'<path d="M0 -26 V22" stroke="#5b4741" stroke-width="2.4"/><path d="M8 16 Q24 20 25 34" stroke="{hair}" stroke-width="14"/><circle cx="21" cy="26" r="8" fill="#c8321f"/>')
    s.add(f'<g transform="translate({x} {y}) rotate({turn})" stroke-linecap="round" fill="none"><ellipse cy="15" rx="62" ry="25" fill="{coat}" stroke="{INK}" stroke-width="2"/>{stripes}{arms}{hands}{face}{top}'
          '<g stroke="#c8321f"><path d="M-79 -38 L-56 -46" stroke-width="7"/><path d="M-76 -38 q-9 5 -7 12 M-76 -38 q-1 8 5 13" stroke-width="3"/></g></g>')


def portrait(s, who, x, y, size=62):
    """The head of Oliver or Alice, so that a child who cannot read sees whose row it is. (x, y) is the upper left corner."""
    top = dict(oliver=-130, alice=-114)[who]
    s.add(f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="-29 {top} 50 50">{kit.person(who, 0, 0, 1, 1, -80)}</svg>')


def room(s, things, below, above, ebba=False):
    """Alice behind the table, Oliver in front of it with his back to us, and the tray between them. below, above: the words on the two slates."""
    s.rect(0, 0, s.w, s.h, '#e7efe2')
    s.rect(0, 190, s.w, s.h - 190, '#d9c7a4')
    s.add(kit.person('alice', 350, 214, 1.75, 1, -4))
    if ebba:
        s.add(guest('ebba', 640, 250, 1.5, -1, -40))
    s.path('M90 190 H610 L664 400 H36 Z', fill='#c58f57', stroke=DARK, width=2.4)
    s.rect(36, 400, 628, 16, '#a8743f', DARK, 2)
    tray(s, things, 350, 282, 1, .84, 180 if things is TURNED else 0)
    slate(s, 430, 74, 132, 62, above, 34)
    string(s, 410, 107, 92)
    slate(s, 421, 394, 132, 62, below, 34)
    s.add(oliver_back(350, 506, 1.0))
    string(s, 295, 431, -32)


TEXT = {
    'en': dict(table='Alice sits behind the table and Oliver in front of it, and between them stands a tray with three lemons at one end and six plums at the other. His slate says 3 + 6, and hers says 6 + 3',
               above='The tray from above, with Alice at the upper edge and Oliver at the lower one', turned='Ebba has turned the tray half round. The plums are now at the left, the lemons at the right, and both slates are empty',
               same='A slate with 3 + 6 and a slate with 6 + 3, and between them two oars that lie side by side', ways='Beside Oliver six jumps lead from the three lemons to 9, and beside Alice three jumps lead from the six plums to 9',
               eaten='A tray with lemons at one end and six plum stones at the other', home='A tray with four spoons at one end and two potatoes at the other stands between two empty pieces of paper', alice='Alice', oliver='Oliver'),
    'vi': dict(table='Alice ngồi phía trong bàn, Oliver ngồi phía ngoài, ở giữa là chiếc khay, một đầu có ba quả chanh, đầu kia có sáu quả mận. Bảng của cậu ghi 3 + 6, bảng của cô bé ghi 6 + 3',
               above='Chiếc khay nhìn từ trên xuống, Alice ngồi phía trên, Oliver ngồi phía dưới', turned='Bác Ebba đã xoay khay nửa vòng. Mận sang bên trái, chanh sang bên phải, hai tấm bảng còn để trống',
               same='Một tấm bảng ghi 3 + 6, một tấm bảng ghi 6 + 3, ở giữa là hai mái chèo nằm cạnh nhau', ways='Hàng của Oliver có sáu bước nhảy từ ba quả chanh tới số 9, hàng của Alice có ba bước nhảy từ sáu quả mận tới số 9',
               eaten='Chiếc khay có ba quả chanh ở một đầu, đầu kia chỉ còn sáu hạt mận', home='Chiếc khay có bốn cái thìa ở một đầu, hai củ khoai tây ở đầu kia, hai bên có hai tờ giấy trắng', alice='Alice', oliver='Oliver'),
}


def draw(lang, t, num):
    # 1: the quarrel
    s = Sheet(700, 506)
    room(s, TRAY, plus(read(TRAY)), plus(read(TRAY, -1)))
    s.save('01', lang, t['table'])

    # 2: the tray from above
    s = Sheet(700, 500)
    s.rect(0, 0, 700, 500, '#e7efe2')
    s.rect(20, 56, 660, 388, '#c58f57', DARK, 2.4, r=16)
    tray(s, TRAY, 350, 250, 1.1)
    sitter(s, 350, 454, 'oliver', 0)
    sitter(s, 350, 46, 'alice', 180)
    s.text(446, 432, t['oliver'], size=22, bold=True, at='start')
    s.add(f'<g transform="rotate(180 350 46)"><text x="446" y="24" font-size="22" font-weight="600" fill="{INK}">{t["alice"]}</text></g>')
    s.save('02', lang, t['above'])

    # 3: half a turn
    s = Sheet(700, 506)
    room(s, TURNED, '', '', ebba=True)
    for d, tip in (('M78 330 Q62 250 84 214', (86, 210, -66)), ('M622 228 Q640 306 618 344', (616, 350, 112))):
        s.path(d, stroke=RUST, width=6, opacity=0, extra='stroke-linecap="round"')
        s.add(f'<path d="M0 0 L-20 -11 L-15 11 Z" fill="{RUST}" transform="translate({tip[0]} {tip[1]}) rotate({tip[2]}) scale(1.2)"/>')
    s.save('03', lang, t['turned'])

    # 4: as many on this side as on that side
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#e7efe2')
    for x, things in ((170, TRAY), (530, TURNED)):
        tray(s, things, x, 82, .56, turn=180 if things is TURNED else 0)
        slate(s, x - 122, 168, 244, 96, plus(read(things)), 62)
    for y in (203, 229):
        s.add(oar(311, y, 78, .8))
    s.save('04', lang, t['same'])

    # 5: two ways to count on
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#fbf3e2')
    for who, y, first, n, second, words in (('oliver', 130, 'lemon', LEMONS, 'plum', LONG), ('alice', 330, 'plum', PLUMS, 'lemon', SHORT)):
        portrait(s, who, 6, y - 122)
        rope_ring(s, 128, y, 112, 74, .7)
        spots = [(x, yy) for yy in (-25, 25) for x in (-52, 0, 52)] if n == 6 else [(-44, -26), (44, -26), (0, 28)]
        for a, b in spots:
            s.add(DRAW[first](128 + a, y + b + 2, .9))
        gap = 68 if len(words) == 6 else 88
        xs = [300 + gap * i for i in range(len(words))]
        for x, n_word in zip(xs, words, strict=True):
            s.add(DRAW[second](x, y + 34, 1 if second == 'plum' else .95))
            word(s, x, y - 32, str(n_word), 24)
        word(s, 222, y - 66, str(n), 30)
        for a, b in zip([222, *xs], xs, strict=False):
            jump(s, a + (22 if a == 222 else 10), b - 6, (y - 66 if a == 222 else y - 56), 14 if a != 222 else 6)
    s.save('05', lang, t['ways'])

    # 6: what is left
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#e7efe2')
    tray(s, [thing for thing in TURNED if thing[0] == 'lemon'], 350, 125, 1.1, turn=180)
    stones = [(x, y) for kind, x, y in TURNED if kind == 'plum']
    assert len(stones) == 6
    for i, (x, y) in enumerate(stones):
        s.add(f'<g transform="translate({350 + 1.1 * x} {125 + 1.1 * y}) rotate({(20, -30, 65, -10, 40, -55)[i]})"><ellipse rx="15" ry="9" fill="#a06a3c" stroke="{INK}" stroke-width="2"/><path d="M-10 0 H10" stroke="{INK}" stroke-width="1.4"/></g>')
    s.save('06', lang, t['eaten'])

    # 7: now you
    s = Sheet(700, 400)
    A['table'](s)
    s.rect(110, 128, 480, 176, DARK, r=22)
    s.rect(110, 120, 480, 176, '#9db7c4', DARK, 2.4, r=22)
    s.rect(122, 131, 456, 154, '#c7d8e0', DARK, 1.4, r=14)
    spoons, potatoes = [(200, 156 + 36 * i) for i in range(4)], [(450, 182), (520, 238)]
    assert (len(spoons), len(potatoes)) == (4, 2)
    for x, y in spoons:
        s.add(A['spoon'](x, y, .9))
    for x, y in potatoes:
        s.add(A['potato'](x, y, .9))
    for y in (74, 318):
        s.rect(292, y, 116, 36, '#fffdf7', DARK, 1.6, r=3)
    s.save('07', lang, t['home'])


both(draw, TEXT)
