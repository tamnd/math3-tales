"""Pictures of "The Shadow and the Pumpkins". Six pumpkins, a wall, a shadow that grows, and the seven ways."""
from math import hypot

import kit
from landing import DARK, INK, meadow
from sheet import Sheet, both

PUMPKINS = 6
GROUND = 330
ROW = [215 + 82 * i for i in range(PUMPKINS)]        # the middle of each pumpkin
WALL = (84, 128, 150)                                # left side, right side, top
WAYS = [(PUMPKINS - shade, shade) for shade in range(PUMPKINS + 1)]
assert WAYS == [(6, 0), (5, 1), (4, 2), (3, 3), (2, 4), (1, 5), (0, 6)]
assert all(a + b == PUMPKINS for a, b in WAYS) and len(set(WAYS)) == 7
CAT_ROW = 4                                          # the cat sits on the fifth row of the sheet
assert WAYS[CAT_ROW] == (2, 4)
LEMONS, COVERED = 6, 2

SUNNY = ('#f8cf78', '#bd7a22')                       # still pale: they came here to turn orange
SHADY = ('#a85a24', '#5c2f12')

TEXT = {
    'en': dict(
        t1='Six pumpkins lie in the sun beside a wall. The cat Euclid sits on the first one',
        t2='The shadow of the wall lies over some of the pumpkins. The cat sits on the next one in the sun',
        t3='The shadow has come as far as the middle of the row. The cat has moved on again',
        t4='The shadow lies over the whole row. The cat sits on the wall, in the last sun',
        t5='A sheet of paper with rows of light and dark pumpkins. The cat sits on one of the rows',
        t6='The whole sheet: seven rows, and in each row one light pumpkin less and one dark pumpkin more',
        t7='Lemons in a row on a table, and a kitchen cloth that lies over some of them',
        shade='shade', sun='sun'),
    'vi': dict(
        t1='Sáu quả bí đỏ nằm phơi nắng cạnh bức tường. Mèo Euclid ngồi trên quả đầu tiên',
        t2='Bóng bức tường phủ lên mấy quả bí. Chú mèo ngồi trên quả kế tiếp còn nắng',
        t3='Bóng râm đã bò đến giữa hàng bí. Chú mèo lại dời chỗ',
        t4='Bóng râm phủ kín cả hàng bí. Chú mèo ngồi trên tường, nơi còn chút nắng cuối cùng',
        t5='Một tờ giấy vẽ các dòng bí sáng và bí tối. Chú mèo ngồi lên một dòng',
        t6='Cả tờ giấy: bảy dòng, mỗi dòng bớt một quả sáng và thêm một quả tối',
        t7='Mấy quả chanh xếp hàng trên bàn, chiếc khăn bếp phủ lên vài quả',
        shade='bóng', sun='nắng'),
}


def pumpkin(x, y, k=1.0, shade=False):
    """A pumpkin that lies on (x, y); it is 72 k wide and 50 k high. In the shade it is dark and has no light spot."""
    fill, edge = SHADY if shade else SUNNY
    g = (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{edge}" stroke-width="2.4" stroke-linejoin="round"><path d="M-3 -46 Q-4 -58 6 -60 L10 -54 Q4 -52 5 -45 Z" fill="{"#4c5a48" if shade else "#5f8f5b"}"/>'
         f'<ellipse cx="-20" cy="-24" rx="16" ry="21" fill="{fill}"/><ellipse cx="20" cy="-24" rx="16" ry="21" fill="{fill}"/><ellipse cx="0" cy="-24" rx="17" ry="24" fill="{fill}"/>')
    return g + ('' if shade else '<path d="M-24 -36 q3 -5 8 -5" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" opacity=".85"/>') + '</g>'


def scene(shade):
    """The wall, the sun on the line that goes over the wall to the end of the shadow, and the six pumpkins.
    At the end the picture is turned over, so that the wall is at the right: from left to right the row reads sun, then shade, as the words do."""
    s = Sheet(700, 400)
    meadow(s, 130, sea=False)
    left, right, top = WALL
    end = ROW[0] + 82 * (shade - .5)
    dx, dy = right - end, top - GROUND
    length = hypot(dx, dy)
    sun = (right + dx / length * 108, top + dy / length * 108)
    assert abs((GROUND - top) / (end - right) - (top - sun[1]) / (right - sun[0])) < 1e-9
    s.add(f'<circle cx="{sun[0]:.1f}" cy="{sun[1]:.1f}" r="25" fill="#fbd25c" stroke="#e8a93a" stroke-width="2"/>')
    s.poly([(left, GROUND - 14), (right, GROUND - 14), (end, GROUND - 14), (end + 10, GROUND + 22), (left, GROUND + 22)], '#56704e', opacity=.75)
    s.rect(left, top, right - left, GROUND - top + 6, '#cfc6b4', '#8b8271', 2.5)
    for i in range(1, 6):
        y = top + i * 31
        s.line(left, y, right, y, '#8b8271', 1.6)
        s.line(left + (30 if i % 2 else 16), y - 29, left + (30 if i % 2 else 16), y - 2, '#8b8271', 1.6)
    s.rect(left - 6, top - 10, right - left + 12, 13, '#ded6c6', '#8b8271', 2.5, r=4)
    for i, x in enumerate(ROW):
        s.add(pumpkin(x, GROUND + 6, 1, i < shade))
    assert sum(i >= shade for i in range(PUMPKINS)) == PUMPKINS - shade
    if shade < PUMPKINS:
        s.add(kit.cat(ROW[shade], GROUND - 40, .95, '#26241f', 1))
    else:
        s.add(kit.cat(106, top - 10, .95, '#26241f', -1))
    s.body = ['<g transform="translate(700 0) scale(-1 1)">', *s.body, '</g>']
    return s


def sheet_of_ways(s, t, digits, cat=None):
    """Alice's paper: a row for each way, the dark ones at the right as in the meadow."""
    x0, y0, dy, k = 185, 94, 52, .72
    s.rect(0, 0, s.w, s.h, '#abc98d')
    s.rect(60, 14, 580, s.h - 28, '#fffdf7', '#8a8a8a', 2, r=4)
    if digits:
        s.text(116, 52, t['sun'], size=24)
        s.text(590, 52, t['shade'], size=24)
    for i, (sun, shade) in enumerate(WAYS):
        y = y0 + i * dy
        for j in range(PUMPKINS):
            s.add(pumpkin(x0 + j * 66, y + 20, k, j >= sun))
        if digits:
            s.text(116, y + 13, sun, size=34, bold=True)
            s.text(590, y + 13, shade, size=34, bold=True)
    if cat is not None:
        y = y0 + cat * dy + 22
        s.rect(x0 - 34, y - 46, 6 * 66 + 2, 48, '#26241f', r=22)
        s.path(f'M{x0 + 352} {y - 14} Q{x0 + 420} {y - 4} {x0 + 428} {y - 40}', stroke='#26241f', width=11, opacity=0, extra='stroke-linecap="round"')
        s.add(f'<g transform="translate({x0 - 38} {y - 26})"><circle r="25" fill="#26241f"/><path d="M-20 -14 L-24 -40 L-3 -24 Z M4 -24 L20 -40 L21 -12 Z" fill="#26241f"/>'
              '<path d="M-14 0 q5 4 10 0 M4 0 q5 4 10 0" fill="none" stroke="#fffdf7" stroke-width="2.4" stroke-linecap="round"/><path d="M-3 7 h6 l-3 4 Z" fill="#ee9dba"/></g>')


def lemon(x, y):
    return (f'<g transform="translate({x} {y})"><path d="M-36 0 Q-30 -4 -26 -12 Q0 -36 26 -12 Q30 -4 36 0 Q30 4 26 12 Q0 36 -26 12 Q-30 4 -36 0 Z" fill="#f6d443" stroke="#b8901c" stroke-width="2.4"/>'
            '<path d="M-14 -11 q6 -5 14 -5" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></g>')


def draw(lang, t, num):
    for name, shade, title in (('01', 0, 't1'), ('02', 1, 't2'), ('03', 3, 't3'), ('04', 6, 't4')):
        scene(shade).save(name, lang, t[title])

    s = Sheet(700, 470)
    sheet_of_ways(s, t, False, CAT_ROW)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 470)
    sheet_of_ways(s, t, True)
    s.save('06', lang, t['t6'])

    s = Sheet(700, 260)
    s.rect(0, 0, 700, 260, '#dcbb8c')
    for y in (64, 138, 212):
        s.line(0, y, 700, y, '#c9a06c', 2)
    places = [100 + i * 100 for i in range(LEMONS)]
    s.add(*(lemon(x, 132) for x in places))
    edge = (places[-COVERED - 1] + places[-COVERED]) / 2
    assert sum(x > edge for x in places) == COVERED
    s.path(f'M710 70 H{edge} Q{edge + 8} 130 {edge} 196 H710 Z', fill='#f4f1ea', stroke=DARK, width=2.5)
    for a in (22, 36):
        s.line(edge + a, 72, edge + a, 194, '#cf4a3c', 5)
    for x in places[-COVERED:]:
        s.path(f'M{x - 34} 136 Q{x} 84 {x + 30} 136', stroke='#bdb7a8', width=3, opacity=0)
    s.arrow(edge - 6, 226, edge - 92, 226, INK, 4, head=18)
    s.save('07', lang, t['t7'])


both(draw, TEXT)
