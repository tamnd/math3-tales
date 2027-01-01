"""The pictures of S3 11.2. The baker has 6 eggs. Three more are 9, and three times as many are 18. One cake needs 6 eggs."""
import runpy
from pathlib import Path

import kit
from market import INK, WOOD, basket, cloth, guest, rack_side, strip, yard
from sheet import Sheet, both

P = runpy.run_path(str(Path(__file__).resolve().parent.parent / 'post.py'))
WET, cake, customer, doubt, drop, sheet = (P[n] for n in 'WET cake customer doubt drop sheet'.split())
BAKER, MORE, TIMES = 6, 3, 3
TEXT = {
    'en': dict(t1='A letter: Please send the school what the baker gets, three, and then a wet spot', t2='The baker goes to the left with a basket with 6 eggs. Rufus goes to the right with a rack in which 9 eggs lie.',
               t3='Three tables with children. On the first stands a cake, on the second half a cake, and on the third there are only elbows. The cook stands beside them.',
               t4='The strip of the baker is 6 long. Below it is a strip of 6 with a piece of 3 behind it, and below that a strip of 6, three times.',
               t5='Three tables with children, and a cake on each of them', t6='Three rows that begin at one line: 4 beans for the baker, and two empty rows, three more and three times as many', lines=('Please send the school', 'what the baker gets,'), last=(108, 'three'), spot=(262, 212),
               who='the baker', a='three more', b='three times as many'),
    'vi': dict(t1='Một lá thư: Xin gửi cho trường số trứng của bác chủ lò bánh, một vết nước, ba', t2='Bác chủ lò bánh đi về bên trái với một giỏ 6 quả trứng. Chú Rufus đi về bên phải với một vỉ có 9 quả trứng.',
               t3='Ba cái bàn có trẻ em ngồi. Bàn thứ nhất có một cái bánh, bàn thứ hai có nửa cái, bàn thứ ba chỉ có những cái khuỷu tay. Bác đầu bếp đứng bên cạnh.',
               t4='Dải giấy của bác chủ lò bánh dài 6. Bên dưới là dải 6 nối thêm một khúc 3, dưới nữa là dải 6 đặt ba lần.',
               t5='Ba cái bàn có trẻ em ngồi, bàn nào cũng có một cái bánh', t6='Ba hàng bắt đầu từ cùng một vạch: hàng của bác chủ lò bánh có 4 hạt đậu, hai hàng thêm ba và gấp ba còn trống', lines=('Xin gửi cho trường', 'số trứng của bác chủ lò bánh,'), last=(226, 'ba'), spot=(160, 212),
               who='bác chủ lò bánh', a='thêm ba', b='gấp ba'),
}
HAIR = ('#5a3a22', '#2f2320', '#c98f3d', '#a8492e', '#8a5a2b')


def child(x, y, n):
    """A child at a table, from behind."""
    coat = ('#c96b5b', '#6a8f4f', '#4f86a6', '#b98a3a', '#8161ab')[n % 5]
    return (f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="1.600"><path d="M-17 34 Q-17 2 0 2 Q17 2 17 34 Z" fill="{coat}"/><circle cy="-10" r="14" fill="{HAIR[n % 5]}"/></g>')


def waiting(x, y, n):
    """A child behind a table whose top is at y: both elbows lie on it, and the cheeks lie in the hands."""
    coat, hair = ('#c96b5b', '#6a8f4f', '#4f86a6', '#b98a3a', '#8161ab')[n % 5], HAIR[n % 5]
    g = f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="1.600" stroke-linecap="round" stroke-linejoin="round"><path d="M-15 0 Q-15 -20 0 -20 Q15 -20 15 0 Z" fill="{coat}"/>'
    g += f'<circle cy="-34" r="14.500" fill="{kit.SKIN}"/><path d="M-15 -34 Q-16 -51 0 -51 Q16 -51 15 -34 Q8 -43 0 -43 Q-8 -43 -15 -34 Z" fill="{hair}"/>'
    g += '<path d="M-5 -33 h.1 M5 -33 h.1" stroke-width="3"/><path d="M-4 -25 q4 -3 8 0" fill="none"/>'
    for a in (-1, 1):
        g += f'<path d="M{a * 18} -4 L{a * 13} -24" stroke="{INK}" stroke-width="10"/><path d="M{a * 18} -4 L{a * 13} -24" stroke="{coat}" stroke-width="7"/><circle cx="{a * 12.5}" cy="-27" r="4.500" fill="{kit.SKIN}"/>'
    return g + '</g>'


def room(s):
    """The dining room of the school: a wall with three windows, and a floor."""
    s.rect(0, 0, 700, 250, '#f6ecd2')
    s.rect(0, 200, 700, 50, '#d9c79f')
    s.rect(0, 250, 700, 120, '#cfab7f')
    for a in (284, 326):
        s.line(0, a, 700, a, '#b48e62', 1.8)
    for x in (120, 310, 500):
        s.rect(x - 50, 24, 100, 84, '#d8ecf5', WOOD, 6)
        s.line(x, 24, x, 108, WOOD, 4)
        s.line(x - 50, 66, x + 50, 66, WOOD, 4)


def classes(s, cakes):
    room(s)
    for i, sort in enumerate(cakes):
        x = 120 + 190 * i
        s.rect(x - 78, 226, 156, 15, WOOD, INK, 2.2, r=4)
        s.rect(x - 62, 241, 12, 70, WOOD, INK, 1.8)
        s.rect(x + 50, 241, 12, 70, WOOD, INK, 1.8)
        if sort:
            s.add(cake(x, 227, .95, half=sort == 'half'))
        if sort == 'two halves':
            s.path(f'M{x} 166 V223', stroke=INK, width=2.6, opacity=0, extra='stroke-dasharray="5 4"')
        for j in range(3):
            if not sort:
                s.add(waiting(x + (j - 1) * 49, 226, i * 3 + j))
                continue
            s.add(child(x + (j - 1) * 44, 276, i * 3 + j))
            s.rect(x + (j - 1) * 44 - 19, 310, 38, 9, '#8d6a45', INK, 1.6, r=2)
            s.line(x + (j - 1) * 44 - 12, 319, x + (j - 1) * 44 - 12, 346, INK, 3)
            s.line(x + (j - 1) * 44 + 12, 319, x + (j - 1) * 44 + 12, 346, INK, 3)


def bean(x, y):
    return f'<ellipse cx="{x}" cy="{y}" rx="15" ry="10" fill="#8b4a2f" stroke="{INK}" stroke-width="2"/><path d="M{x - 7} {y - 3} q7 -4 13 0" fill="none" stroke="#e7bd9a" stroke-width="2.4"/>'


def draw(lang, t, num):
    s = Sheet(700, 320)
    cloth(s)
    sheet(s, 90, 40, 520, 240, t['lines'], size=32, gap=60)
    x, y = t['spot']
    s.text(t['last'][0], 206, t['last'][1], at='start', size=32)
    s.add(drop(x, y - 8, 104, 60))
    for a, b in ((330, 262), (452, 250)):
        s.add(f'<path d="M{a} {b - 14} q9 13 0 18 q-9 -5 0 -18 Z" fill="{WET}" stroke="#6f9fb8" stroke-width="1.8"/>')
    s.save('01', lang, t['t1'])

    s = Sheet(700, 360)
    yard(s, 250, hall_at_left=False)
    s.add(customer(3, 120, 330, 1.5, -1), basket(64, 322, 'red', BAKER, .95))
    s.add(guest('rufus', 400, 330, 1.5, 1, -18), rack_side(544, 226, .95, BAKER + MORE))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 370)
    classes(s, (True, 'half', None))
    s.add(doubt(customer('cook', 652, 350, 1.3, -1)))
    s.save('03', lang, t['t3'])

    s = Sheet(700, 320)
    cloth(s)
    u, x = 30, 80
    strip(s, x, 36, [BAKER], u, 54, [BAKER])
    strip(s, x, 130, [BAKER, MORE], u, 54, [BAKER, MORE], ['#f7dc8f', '#9fc6e0'])
    strip(s, x, 224, [BAKER] * TIMES, u, 54, [BAKER] * TIMES)
    s.save('04', lang, t['t4'])

    s = Sheet(700, 370)
    classes(s, (True, 'two halves', True))
    s.add(customer('cook', 652, 350, 1.3, -1, 20))
    s.save('05', lang, t['t5'])

    s = Sheet(700, 290)
    cloth(s)
    for i, words in enumerate((t['who'], t['a'], t['b'])):
        y = 62 + 82 * i
        s.rect(24, y - 28, 652, 58, '#fffdf4', INK, 1.8, r=8)
        s.text(38, y + 8, words, at='start', size=21, bold=True)
    s.line(258, 34, 258, 256, '#c2410c', 3)
    for i in range(4):
        s.add(bean(280 + 33 * i, 62))
    s.save('06', lang, t['t6'])


if __name__ == '__main__':
    both(draw, TEXT)
