"""The pictures of 4.1: the night machine, and nine things that are still nine in the morning."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))

import kit
from landing import INK
from lighthouse import BRASS, CREAM, NIGHT, RUST, card, crate, guest, mint, opened, roll, room, stairs, tin
from peppermint import desk, machine, paper, thought
from sheet import Sheet, both
from sums import ALICE, FIRST, SECOND, night, pieces

THING = dict(crate=crate, tin=tin, roll=roll, mint=mint)
NAMES = ('crate', 'tin', 'roll', 'mint')

TEXT = {
    'en': dict(
        evening='evening', morning='morning', t1='A machine with a nightcap. On the table lie three rolls and six single peppermints.',
        t2='The same table in the morning, with three tins and six rolls', t3='On the left one single and one roll in the evening. On the right an open roll with ten peppermints and an open tin with ten rolls.',
        t4='Four places for crates, tins, rolls and singles. Three rolls and six singles above, three tins and six rolls below, and the last place below is empty.',
        t5='Four tins and seven singles on the table. Alice has a paper with 4700.', t6='Four crates and seven rolls on the table. Alice has her paper with 4700.',
        t7='The cat sits on the stairs outside the door 200. Yola stands at the door and thinks of ten cats.', t8='Cards: two rolls and three singles in the evening, and five empty cards for the morning'),
    'vi': dict(
        evening='buổi tối', morning='buổi sáng', t1='Chiếc máy đội mũ ngủ. Trên bàn có ba thỏi và sáu viên kẹo bạc hà rời.',
        t2='Vẫn chiếc bàn ấy vào buổi sáng, với ba hộp và sáu thỏi', t3='Bên trái là một viên và một thỏi lúc buổi tối. Bên phải là một thỏi mở ra có mười viên và một hộp mở ra có mười thỏi.',
        t4='Bốn chỗ dành cho thùng, hộp, thỏi và viên rời. Dãy trên có ba thỏi và sáu viên, dãy dưới có ba hộp và sáu thỏi, chỗ cuối cùng bỏ trống.',
        t5='Trên bàn có bốn hộp và bảy viên rời. Alice cầm tờ giấy ghi 4700.', t6='Trên bàn có bốn thùng và bảy thỏi. Alice cầm tờ giấy ghi 4700.',
        t7='Mèo Euclid ngồi ở cầu thang, ngoài cánh cửa 200. Cô Yola đứng ở cửa và nghĩ đến mười con mèo.', t8='Các tấm thẻ: buổi tối có hai thỏi và ba viên, buổi sáng có năm thẻ trống'),
}


def spread(s, things, y1, y2, k=.86):
    """The pieces lie free in two rows: the bigger kind behind at y1, the smaller kind in front at y2. Each piece keeps its place over night."""
    rows = [(kind, n) for kind, n in zip(NAMES, things, strict=True) if n]
    assert len(rows) == 2
    for (kind, n), y in zip(rows, (y1, y2), strict=True):
        step = 150 if y == y1 and n <= 3 else 140 if y == y1 else 92
        for i in range(n):
            s.add(THING[kind](350 + (i - (n - 1) / 2) * step, y, 1.3 if kind == 'mint' else k))


def moon(s, x, y):
    s.path(f'M{x - 42} {y + 56} V{y - 18} A42 42 0 0 1 {x + 42} {y - 18} V{y + 56} Z', fill=NIGHT, stroke='#5b4a3a', width=5)
    s.path(f'M{x - 6} {y - 34} a22 22 0 1 0 22 30 a18 18 0 0 1 -22 -30 Z', fill='#fdf3d0')
    for u, v in ((-26, -20), (24, -30), (-24, 30), (20, 36)):
        s.dot(x + u, y + v, '#fdf3d0', 1.8)


def scene(s, dark):
    room(s, 200, 240, None if dark else (350, 90))
    if dark:
        moon(s, 350, 90)
    s.add(machine(120, 262, 1.0))


def draw(lang, t, num):
    first, second = pieces(FIRST), pieces(SECOND)

    s = Sheet(700, 470)
    scene(s, True)
    s.add(guest('yola', 236, 262, 1.25, -1, 20), kit.person('oliver', 530, 262, 1.25, -1), kit.person('alice', 620, 262, 1.25, -1))
    desk(s, 250)
    spread(s, first, 322, 398)
    s.save('01', lang, t['t1'])

    s = Sheet(700, 470)
    scene(s, False)
    s.add(kit.person('oliver', 530, 262, 1.25, -1, 60), kit.person('alice', 620, 262, 1.25, -1))
    desk(s, 250)
    spread(s, night(first), 322, 398)
    s.save('02', lang, t['t2'])

    s = Sheet(700, 400)
    s.rect(20, 50, 200, 330, '#e3e6ee', r=14)
    s.rect(270, 50, 410, 330, '#fdf3d0', r=14)
    s.text(120, 34, t['evening'], size=22, bold=True)
    s.text(475, 34, t['morning'], size=22, bold=True)
    s.add(mint(120, 142, 2), roll(120, 312, 1.35), opened('roll', 475, 206, 1.05), opened('tin', 475, 368, 1.05))
    for y in (122, 292):
        s.arrow(226, y, 290, y, RUST, 5, head=20)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 480)
    columns = (150, 300, 450, 600)
    for i, x in enumerate(columns):
        s.add(THING[NAMES[i]](x, 62, dict(crate=.52, tin=.72, roll=.82, mint=1.5)[NAMES[i]]))
    for y, words, things, known in ((76, t['evening'], first, True), (286, t['morning'], night(first), False)):
        s.add(f'<text x="0" y="0" transform="translate(44 {y + 92}) rotate(-90)" text-anchor="middle" font-size="22" font-weight="600" fill="{INK}">{words}</text>')
        for i, x in enumerate(columns):
            n, kind = things[i], NAMES[i]
            s.rect(x - 70, y, 140, 136, CREAM, BRASS, 1.6, r=8)
            k, dx, dy = dict(tin=(.62, 0, 42), roll=(.68, 66, 30), mint=(1.1, 32, 32), crate=(1, 0, 0))[kind]
            wide = 2 if n == 6 else 1
            for j in range(n):
                s.add(THING[kind](x + (j % wide - (wide - 1) / 2) * dx, y + 128 - j // wide * dy, k))
            if n and known:
                s.rect(x - 22, y + 142, 44, 42, '#fff', INK, 2, r=6)
                s.text(x, y + 172, str(n), size=28, bold=True)
            elif not known:                                  # each place has its box, so no box gives the empty place away
                s.rect(x - 22, y + 142, 44, 42, '#fff', INK, 2, r=6)
    s.save('04', lang, t['t4'])

    for name, things, dark in (('05', second, True), ('06', night(second), False)):
        s = Sheet(700, 480)
        scene(s, dark)
        s.add(kit.person('oliver', 470, 262, 1.25, 1 if dark else -1), kit.person('alice', 620, 262, 1.25, -1, 30))
        paper(s, 524, 148, 72, 42, [str(ALICE)], size=26)
        desk(s, 250, 190)
        spread(s, things, 340, 418, .8)
        s.save(name, lang, t['t5' if dark else 't6'])

    s = Sheet(700, 400)
    step = stairs(s, 6, 340, 200, 207, 86, 13, labels=[200], windows=False)
    s.add(guest('yola', *step(201), 1.2))
    s.add(kit.cat(*step(205), 1.2, look=-1))
    thought(s, 244, 14, 430, 158, (150, 168))
    for i in range(10):
        s.add(kit.cat(305 + 77 * (i % 5), 84 + 74 * (i // 5), .85))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 360)
    s.text(70, 92, t['evening'], size=22, bold=True)
    s.text(70, 274, t['morning'], size=22, bold=True)
    for i, kind in enumerate(('roll', 'roll', 'mint', 'mint', 'mint')):
        x = 190 + i * 108
        s.add(card(kind, x, 158, 1.0))
        s.arrow(x, 168, x, 200, RUST, 4, head=16)
        s.rect(x - 50, 208, 100, 125, '#fffdf7', INK, 2, r=10)
        s.text(x, 284, '?', size=40, bold=True)
    s.save('08', lang, t['t8'])


if __name__ == '__main__':
    both(draw, TEXT)
