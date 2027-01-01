"""The pictures of S2 6.2: 468 + 357, once from the left with the eraser and once from the right.

LEFT is what Oliver writes when he starts with the big bundles: each step has the digits that stand there, and the digits that he rubbed out.
"""
import kit
from lane import CREAM, DARK, INK, RUST, columns, digits_of, guest, room, squares, table
from sheet import Sheet, both

A, B = 468, 357
LEFT = [({2: 7}, {}), ({2: 8, 1: 1}, {2: 7}), ({2: 8, 1: 2, 0: 5}, {1: 1})]
assert A + B == 825 and (4 + 3, 6 + 5, 8 + 7) == (7, 11, 15)
assert [700, 810, 825] == [sum(d * 10 ** p for p, d in now.items()) for now, _ in LEFT]          # 700, then 700 + 110, then 810 + 15
HOME = (276, 148)
assert sum(HOME) == 424


def put(s, at, row, n, size):
    for place, d in enumerate(digits_of(n)):
        x, y = at(row, place)
        s.text(x, y + size * .24, str(d), size=round(size * .66), bold=True)


def page(s, x, y, a, b, size, lang, now=None, old=None):
    """A page that is worked from the left: now has the digits of the answer, old the digits that were rubbed out and can still be seen."""
    at = squares(s, x, y, 4, 3, size)
    put(s, at, 1, a, size)
    put(s, at, 2, b, size)
    px, py = at(2, 3)
    s.text(px, py + (size * .24 if lang == 'en' else -size * .26), '+', size=round(size * .66), bold=True)
    s.line(x + 6, y + 3 * size, x + 4 * size - 3, y + 3 * size, INK, 4)
    for place, d in (old or {}).items():
        px, py = at(3, place)
        s.add(f'<ellipse cx="{px - size * .2:.1f}" cy="{py - 1:.1f}" rx="{size * .27:.1f}" ry="{size * .36:.1f}" fill="#cfc8bb" opacity=".8"/>')
        s.text(px - size * .2, py + size * .18, str(d), '#8b8579', size=round(size * .5))
        s.path(f'M{px - size * .42:.1f} {py + size * .2:.1f} l{size * .42:.1f} {-size * .36:.1f} M{px - size * .4:.1f} {py - size * .02:.1f} l{size * .3:.1f} {-size * .26:.1f}', stroke=CREAM, width=3, opacity=0)
    for place, d in (now or {}).items():
        px, py = at(3, place)
        s.text(px + (size * .2 if place in (old or {}) else 0), py + size * .24, str(d), size=round(size * .66), bold=True)
    return at


def pencil(x, y, k=1.0, turn=0):
    """A yellow pencil with its point at (x, y)."""
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 0 L-7 -18 H7 Z" fill="{CREAM}"/><path d="M0 0 L-2.6 -7 H2.6 Z" fill="{INK}"/>'
            f'<rect x="-7" y="-78" width="14" height="60" fill="#e9b93a"/><rect x="-7" y="-90" width="14" height="12" fill="#cf4a3c"/></g>')


TEXT = {
    'en': dict(start='Oliver writes a 7 in the blue column of the page with 468 + 357', three='The same page three times: first the 7, then 8 and 1, then 8, 2 and 5; the digits 7 and 1 are rubbed out',
               hole='A large page with a hole in the red column, and the face of Luka looks through it', full='The counting table: seven big bundles, nine bundles and two in front of the tray, nine rods and six in front of the tray',
               wait='The counting table with five loose rods and a bundle that waits on the edge of the red tray; beside it the page with the 5', done='The counting table with 8, 2 and 5, and the finished page with 825',
               home='Squared paper with 276 + 148, and a sheet with three trays and blue, red and plain strokes in two rows'),
    'vi': dict(start='Oliver viết số 7 vào cột xanh của trang giấy có phép tính 468 + 357', three='Vẫn một trang giấy, vẽ ba lần: lúc đầu là 7, rồi 8 và 1, rồi 8, 2 và 5; số 7 và số 1 đã bị tẩy',
               hole='Một trang giấy lớn thủng một lỗ ở cột đỏ, khuôn mặt chú Luka nhìn qua lỗ thủng', full='Bàn đếm: bảy bó to, chín bó và hai bó nằm ngoài khay, chín que và sáu que nằm ngoài khay',
               wait='Bàn đếm còn năm que lẻ, một bó đợi trên mép khay đỏ; bên cạnh là trang giấy đã viết số 5', done='Bàn đếm có 8, 2 và 5, bên cạnh là trang giấy ghi xong 825',
               home='Giấy kẻ ô có phép tính 276 + 148, và một tờ giấy vẽ ba khay với các vạch xanh, đỏ và đen xếp hai hàng'),
}


def draw(lang, t, num):
    word = 'nhớ' if lang == 'vi' else ''
    # 1: from the left
    s = Sheet(700, 350)
    room(s, 210)
    at = page(s, 250, 62, A, B, 56, lang, LEFT[0][0])
    x, y = at(3, 2)
    s.add(guest('luka', 600, 336, 1.55, -1, 40), kit.person('oliver', x - 176, 340, 1.75, 1, -9), pencil(x - 20, y + 16, .95, -62))
    s.save('01', lang, t['start'])

    # 2: one page, three times
    s = Sheet(700, 260)
    s.rect(0, 0, 700, 260, '#f7efdc')
    for i, (now, old) in enumerate(LEFT):
        x = 38 + 226 * i
        page(s, x, 62, A, B, 42, lang, now, old)
        s.dot(x + 78, 27, RUST, 16)
        s.text(x + 78, 34, str(i + 1), '#ffffff', size=20, bold=True)
    s.save('02', lang, t['three'])

    # 3: the hole
    s = Sheet(700, 456)
    room(s, 270)
    k, size = 1.45, 58
    x0, y0 = 250, 22
    hx, hy = x0 + 2.5 * size, y0 + 3.5 * size
    luka = guest('luka', hx - 6, hy + 139 * k, k, 1, -75, holding=False)
    s.add(luka)
    page(s, x0, y0, A, B, size, lang, {2: 8, 0: 5})
    ring = [(0, -34), (14, -26), (27, -28), (26, -12), (36, 0), (27, 12), (28, 27), (12, 26), (0, 35), (-13, 27), (-27, 28), (-26, 12), (-36, 1), (-27, -13), (-27, -28), (-12, -25)]
    d = 'M' + ' L'.join(f'{hx + a:.0f} {hy + b:.0f}' for a, b in ring) + ' Z'
    s.add(f'<clipPath id="hole-{lang}"><path d="{d}"/></clipPath><g clip-path="url(#hole-{lang})"><rect x="{hx - 50}" y="{hy - 50}" width="100" height="100" fill="#d8c39c"/>{luka}</g>')
    s.path(d, stroke=DARK, width=2.6, opacity=0)
    s.add(kit.person('oliver', 120, 438, 1.75, 1, 20), kit.person('alice', 604, 438, 1.75, -1, 10))
    s.save('03', lang, t['hole'])

    # 4: everything lies on the table
    s = Sheet(700, 430)
    room(s, 150)
    table(s, 46, 20, .87, 7, 9, 9, front=(0, 2, 6), legs=30)
    s.save('04', lang, t['full'])

    # 5: ten rods are tied, and the bundle waits
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f7efdc')
    table(s, 14, 24, .58, 7, 9, 5, waiting=('red',), front=(0, 2, 0), legs=0)
    columns(s, 463, 34, A, B, way=lang, steps=1, size=54, word=word)
    s.save('05', lang, t['wait'])

    # 6: nothing was rubbed out
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#f7efdc')
    table(s, 14, 34, .58, 8, 2, 5, digits=True, legs=0)
    columns(s, 463, 34, A, B, way=lang, size=54, word=word)
    s.save('06', lang, t['done'])

    # 7: now you
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#ecd2a8')
    page(s, 52, 58, *HOME, 52, lang)
    s.rect(330, 42, 342, 236, '#fffdf7', DARK, 2, r=4)
    s.add(pencil(300, 300, .9, -38))
    for i, (colour, fill) in enumerate((('#2f66ad', '#d3e3f5'), ('#cf4a3c', '#f8d6cf'), (INK, '#f7ecd2'))):
        x = 340 + 110 * i
        s.rect(x, 58, 102, 204, fill, colour, 2.4, r=8)
        for row, n in enumerate(HOME):
            count = int(str(n)[i])
            for j in range(count):
                a = x + 14 + 10.5 * j
                s.line(a, 82 + 92 * row, a, 138 + 92 * row, colour, 5)
    s.save('07', lang, t['home'])


both(draw, TEXT)
