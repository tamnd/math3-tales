import sys
from pathlib import Path

import kit
from lighthouse import CREAM, DARK, INK, WOOD, door, guest, mint, room, strip, zita
from sheet import Sheet, both
from sums import BUTTONS, COVERED, CRATES, GAME, LABELS, OTHER, SEVENS, SNIP, STRIP, WRONG_FOLDS

sys.path.append(str(Path(__file__).parents[1]))
from labels import big, digit_card, fields, groups  # noqa: E402

TEXT = {
    'en': dict(cat='Ulla stands at her table with a teapot, and a black cat sleeps on the left end of a long flat strip. At the right one reads 030456', flat='The flat strip 12030456', game='Two sheets with six fields each and one free field on each of them, five open cards and one card face down',
               make='A folded strip with nine empty fields, and the same strip from the back with the names of its pieces', names=('ones', 'thousands', 'millions'), sides=('front', 'back'),
               folds='Three strips with the digits 1234567, each with two folds in other places', push='The board with seven fields and three buttons', sevens='Three flat strips with sevens and zeros',
               crates='Three crates with the labels 99 899, 103 000 and 80 999', covered='The strip 45 210 with a peppermint on its third digit, and the strip 456 999', pairs='Four labels: 120 000, 1万2000, 12 000 and 12万',
               snip='The strip 507294 and a pair of scissors', door='A white goat with a post bag on each side stands before the open door 100'),
    'vi': dict(cat='Cô Ulla đứng bên bàn có ấm trà, mèo đen ngủ trên đầu bên trái của dải giấy dài, phần bên phải còn đọc được 030456', flat='Dải giấy phẳng ghi 12030456', game='Hai tờ giấy, mỗi tờ sáu ô và còn một ô trống, năm tấm thẻ lật ngửa và một tấm còn úp',
               make='Băng giấy gấp có chín ô trống, và mặt sau của băng giấy ấy ghi tên từng mảnh', names=('đơn vị', 'nghìn', 'triệu'), sides=('mặt trước', 'mặt sau'),
               folds='Ba dải giấy có các chữ số 1234567, mỗi dải gấp hai chỗ khác nhau', push='Tấm bảng bảy ô có ba chiếc cúc', sevens='Ba dải giấy phẳng có chữ số 7 và chữ số 0',
               crates='Ba chiếc thùng có nhãn 99 899, 103 000 và 80 999', covered='Dải giấy 45 210 có viên kẹo bạc hà che chữ số thứ ba, và dải giấy 456 999', pairs='Bốn chiếc nhãn: 120 000, 1万2000, 12 000 và 12万',
               snip='Dải giấy 507294 và một cái kéo', door='Một cô dê trắng đeo hai túi thư đứng trước cánh cửa số 100 đang mở'),
}


def sleeper(x, y, k=1.0):
    """The cat Euclid asleep, seen from the front side: 210 k long, its head at the left. (x, y) is the middle of its belly."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke-linecap="round" stroke-linejoin="round"><path d="M66 -12 C116 -16 112 40 62 40 H4 Z" fill="{INK}" stroke="{INK}" stroke-width="15"/>'
            f'<path d="M-64 38 C-84 -18 -30 -52 24 -48 C78 -44 96 2 78 38 Z" fill="{INK}"/><path d="M-100 -12 L-97 -44 L-72 -26 Z M-62 -27 L-40 -45 L-34 -10 Z" fill="{INK}"/><ellipse cx="-66" cy="4" rx="37" ry="33" fill="{INK}"/>'
            f'<path d="M-88 4 q7 7 14 0 M-62 4 q7 7 14 0 M-72 15 l4 4 l4 -4" fill="none" stroke="{CREAM}" stroke-width="2.6"/><path d="M78 -6 C98 -4 92 30 62 31 H6" fill="none" stroke="#6b6862" stroke-width="2.4"/><path d="M-56 38 H-22" stroke="{INK}" stroke-width="16"/></g>')


def teapot(x, y):
    """A blue teapot with steam; y is the line on which it stands."""
    return (f'<g transform="translate({x} {y})" stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-30 -30 Q-52 -34 -56 -54 L-48 -56 Q-42 -44 -26 -42 Z" fill="#7fa8b8"/><path d="M28 -42 Q52 -44 48 -24 Q44 -12 26 -12" fill="none" stroke-width="7"/>'
            '<path d="M-24 0 Q-38 -14 -34 -32 Q-26 -50 0 -50 Q26 -50 34 -32 Q38 -14 24 0 Z" fill="#7fa8b8"/><path d="M-18 -48 Q0 -58 18 -48" fill="#9dc0cc"/><circle cy="-58" r="5" fill="#9dc0cc"/><path d="M-62 -66 q-8 -10 0 -20 q8 -10 0 -20" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>')


def sheet_of(s, x, y, digits, w=47):
    """A sheet of the game: six fields with a gap in the middle. A space is the free field."""
    s.rect(x, y, 6 * w + 32, w + 40, '#fffdf7', DARK, 2.4, r=3)
    for i, d in enumerate(digits.replace(' ', '_') if len(digits) == 6 else digits):
        left = x + 10 + w * i + (12 if i > 2 else 0)
        free = d in ' _'
        s.add(f'<rect x="{left + 2}" y="{y + 18}" width="{w - 4}" height="{w + 4}" rx="4" fill="{"#fff" if free else CREAM}" stroke="{"#c2410c" if free else DARK}" stroke-width="2"{" stroke-dasharray=" + chr(34) + "5 4" + chr(34) if free else ""}/>')
        if not free:
            s.text(left + w / 2, y + 18 + w * .84, d, size=38, bold=True)


def draw(lang, t, num):
    s = Sheet(700, 350)
    room(s, 100, floor=190, window=(110, 80))
    s.add(guest('ulla', 590, 262, 1.5, look=-1, arm=-20))
    s.poly([(60, 168), (640, 168), (700, 312), (0, 312)], fill=WOOD, stroke=DARK, width=3)
    s.rect(0, 312, 700, 26, '#9a6b3c', DARK, 2.6)
    strip(s, 672, 206, [STRIP], size=62, folded=False)
    s.add(sleeper(252, 240, 1.2), teapot(478, 196))
    s.save('01', lang, t['cat'])

    s = Sheet(700, 150)
    strip(s, 640, 18, [STRIP], size=76, folded=False)
    s.save('02', lang, t['flat'])

    s = Sheet(700, 370)
    s.rect(0, 0, 700, 370, '#e6efe9')
    s.add(kit.person('alice', 110, 232, 1.5), kit.person('oliver', 590, 232, 1.5, look=-1))
    s.rect(0, 178, 700, 192, '#dcbb8c')
    s.line(0, 178, 700, 178, DARK, 2.6)
    (alice, oliver), seen = GAME
    for i, d in enumerate(seen):
        s.add(digit_card(185 + 58 * i, 218, d, .92))
    s.add(f'<g transform="translate({185 + 58 * 5 + 24} 218)"><rect x="-25" y="-28" width="50" height="57" rx="6" fill="#3a6f74" stroke="{INK}" stroke-width="2.4"/><path d="M-16 -19 H16 V19 H-16 Z" fill="none" stroke="{CREAM}" stroke-width="2"/></g>')
    sheet_of(s, 18, 268, alice)
    sheet_of(s, 368, 268, oliver)
    s.save('03', lang, t['game'])

    s = Sheet(700, 300)
    for y, words, side in ((40, None, 0), (186, t['names'], 1)):
        s.text(16, y - 12, t['sides'][side], at='start', size=22, italic=True)
        for i in range(3):
            a, b = (y + 12, y) if i % 2 == side else (y, y + 12)
            x = 14 + 224 * i
            s.poly([(x, a), (x + 224, b), (x + 224, b + 88), (x, a + 88)], fill='#eadfc6' if i % 2 else CREAM, stroke=DARK, width=2.6)
            if words:
                s.text(x + 112, y + 62, words[i], size=34, bold=True)
            else:
                for j in range(3):
                    top = a + (b - a) * (j + .5) / 3
                    s.add(f'<rect x="{x + 12 + 68 * j}" y="{top + 14:.1f}" width="62" height="60" rx="4" fill="#fff" stroke="#c2410c" stroke-width="2.2" stroke-dasharray="6 5"/>')
    s.save('04', lang, t['make'])

    s = Sheet(700, 330)
    for i, (letter, parts) in enumerate(WRONG_FOLDS.items()):
        s.text(60, 66 + 106 * i, letter, size=40, bold=True)
        strip(s, 560, 10 + 106 * i, parts, size=60)
    s.save('05', lang, t['folds'])

    s = Sheet(700, 150)
    fields(s, 29, 14, BUTTONS, h=100, r=30)
    s.save('06', lang, t['push'])

    s = Sheet(700, 330)
    for i, n in enumerate(SEVENS):
        strip(s, 560, 12 + 106 * i, [str(n)], size=60, folded=False)
    s.save('07', lang, t['sevens'])

    s = Sheet(700, 200)
    s.rect(0, 168, 700, 32, '#c9bda8')
    for x, n in zip((120, 350, 580), CRATES, strict=True):
        s.rect(x - 104, 24, 208, 156, '#dcbb8c', DARK, 3, r=3)
        for u in (x - 104, x + 90):
            s.rect(u, 24, 14, 156, '#c79f68', DARK, 2)
        parts = groups(str(n))
        wide = len(str(n)) * 38 * .74 + 38 * .8
        strip(s, x + wide / 2, 74, parts, size=38)
    s.save('08', lang, t['crates'])

    s = Sheet(700, 250)
    at = strip(s, 560, 14, groups(COVERED.replace(' ', '\u2007')), size=68)       # the blank is not a field: the peppermint hides a digit
    s.add(mint(at(3)[0], at(3)[1] + 33, 3))
    strip(s, 560, 134, groups(str(OTHER)), size=68)
    s.save('09', lang, t['covered'])

    s = Sheet(700, 220)
    for (x, y, turn), words in zip(((180, 62, -3), (520, 62, 2), (180, 162, 2), (520, 162, -3)), LABELS, strict=True):
        words = words if '万' in words else big(int(words))
        s.add(f'<g transform="translate({x} {y}) rotate({turn})"><rect x="-130" y="-38" width="260" height="76" rx="6" fill="#fffdf7" stroke="{DARK}" stroke-width="2.6"/><text y="19" font-size="54" font-weight="600" text-anchor="middle" fill="{INK}">{words}</text></g>')
    s.save('10', lang, t['pairs'])

    s = Sheet(700, 220)
    strip(s, 520, 92, [SNIP], size=76, folded=False)
    s.add(f'<g transform="translate(604 78) rotate(18)" stroke="{DARK}" stroke-linejoin="round" stroke-width="2.4"><path d="M-6 6 L-78 -22 Q-60 -2 -2 16 Z M-6 2 L-82 20 Q-52 18 2 -6 Z" fill="#cfd6d8"/><path d="M-4 2 L26 -12 M-2 8 L24 24" stroke="#a8402f" stroke-width="9"/>'
          '<ellipse cx="42" cy="-20" rx="20" ry="14" fill="none" stroke="#a8402f" stroke-width="8"/><ellipse cx="40" cy="32" rx="20" ry="14" fill="none" stroke="#a8402f" stroke-width="8"/><circle cx="-6" cy="5" r="4" fill="#fff"/></g>')
    s.save('11', lang, t['snip'])

    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#dfe6e6')
    for r in range(6):
        for c in range(6):
            s.line(140 * c - 70 * (r % 2), 46 * r + 46, 140 * c - 70 * (r % 2) + 140, 46 * r + 46, '#c3cfcf', 2)
            s.line(140 * c + 70 * (r % 2), 46 * r, 140 * c + 70 * (r % 2), 46 * r + 46, '#c3cfcf', 2)
    s.rect(0, 284, 700, 56, '#cbbfa9', DARK, 2.6)
    s.add(door(100, 190, 292, 2.35, open=True), zita(460, 306, 2.0, look=-1))
    s.save('12', lang, t['door'])


both(draw, TEXT)
