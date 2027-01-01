import sys
from pathlib import Path

import kit
from lighthouse import DARK, INK, WOOD, bubble, room
from sheet import Sheet, both
from sums import DRAWERS, FIRST_TRY, RIGHT, SECOND, SECOND_TRY

sys.path.append(str(Path(__file__).parents[1]))
from labels import big, drawers, ulla  # noqa: E402

TEXT = {
    'en': dict(said=('five million,', 'two hundred and seven'), names=('millions', 'thousands', 'ones'),
               dictate='Beside a list on the wall Ulla speaks and holds her black hands over a bowl of ink, and Oliver stands at the table with a pen', papers='Two sheets of paper, one with 5207 and one with 50 207',
               shut='Three drawers in a row with the words millions, thousands and ones. The left one is open and has three empty compartments', two='The left drawer is open with the card 5, the right one with the cards 2, 0 and 7, the middle one is closed',
               middle='All three drawers are open, and the three compartments of the middle one are empty', full='A sheet of paper with 5 000 207',
               second='The drawers with a 6, with a 7 in the middle compartment, and with a 9 at the right', home='Nine empty fields in three groups with the words millions, thousands and ones'),
    'vi': dict(said=('năm triệu', 'hai trăm linh bảy'), names=('triệu', 'nghìn', 'đơn vị'),
               dictate='Giáo sư Abel cầm cuốn sổ mở và đọc to một số, cô Ulla đứng bên chậu mực với hai bàn tay đen, Oliver cầm bút bên bàn', papers='Hai tờ giấy, một tờ ghi 5207, một tờ ghi 50 207',
               shut='Ba ngăn kéo xếp liền nhau, ghi triệu, nghìn và đơn vị. Ngăn bên trái mở, trong đó có ba ô trống', two='Ngăn kéo bên trái mở, có thẻ số 5; ngăn bên phải mở, có các thẻ 2, 0 và 7; ngăn giữa vẫn đóng',
               middle='Cả ba ngăn kéo đều mở, ba ô của ngăn giữa đều trống', full='Một tờ giấy ghi 5 000 207',
               second='Các ngăn kéo có thẻ 6, thẻ 7 ở ô giữa của ngăn nghìn và thẻ 9 ở ngoài cùng bên phải', home='Chín ô trống chia làm ba nhóm, ghi triệu, nghìn và đơn vị'),
}


def paper(s, x, y, words, turn, k=1.0):
    wide = (len(words) * 34 + 50) * k
    s.add(f'<g transform="translate({x} {y}) rotate({turn})"><rect x="{-wide / 2:.0f}" y="{-58 * k:.0f}" width="{wide:.0f}" height="{116 * k:.0f}" rx="3" fill="#fffdf7" stroke="{DARK}" stroke-width="2.4"/>'
          f'<text y="{21 * k:.0f}" font-size="{62 * k:.0f}" font-weight="600" text-anchor="middle" fill="{INK}">{words}</text></g>')


def draw(lang, t, num):
    s = Sheet(700, 360)
    room(s, 100, floor=236, window=None)
    s.path('M300 232 H530 V244 H520 V334 H508 V244 H322 V334 H310 V244 H300 Z', fill=WOOD, stroke=DARK, width=2.6)
    s.path('M322 204 H402 Q396 232 362 232 Q328 232 322 204 Z', fill='#e9e1cf', stroke=DARK, width=2.6)
    s.path('M322 204 Q362 192 402 204 Q362 216 322 204 Z', fill='#26365e', stroke=DARK, width=2)
    s.rect(440, 222, 66, 9, '#fffdf7', DARK, 2)
    s.add(ulla(250, 334, 1.45, look=1, arm=-30).replace(f'fill="{kit.SKIN}" stroke="none"/><path', 'fill="#26365e" stroke="none"/><path', 1))
    s.add(kit.person('oliver', 585, 340, 1.6, look=-1, arm=-20))
    s.line(523, 228, 512, 210, INK, 4)
    if lang == 'en':
        s.rect(106, 70, 92, 124, '#fffdf7', DARK, 2.4)
        for i, wide in enumerate((52, 68, 44, 60, 50)):
            s.line(118, 92 + 20 * i, 118 + wide, 92 + 20 * i, INK, 4)
        s.dot(152, 78, '#c2410c', 4)
        bubble(s, 322, 26, 300, 84, (284, 158), t['said'], size=24)
    else:
        s.add(kit.person('abel', 110, 340, 1.45, look=1, arm=-28))
        s.add(f'<path d="M174 196 Q160 184 142 190 L146 226 Q162 220 176 232 Q190 218 208 222 L206 186 Q188 182 174 196 Z" fill="#fffdf7" stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"/><path d="M174 196 L176 232 M152 200 l14 2 M153 209 l14 3 M183 202 l15 -4 M184 211 l15 -4" stroke="{DARK}" stroke-width="2"/>')
        bubble(s, 150, 20, 250, 84, (134, 138), t['said'], size=24)
    s.save('01', lang, t['dictate'])

    s = Sheet(700, 170)
    paper(s, 175, 84, big(FIRST_TRY), -4)
    paper(s, 500, 86, big(SECOND_TRY), 3)
    s.save('02', lang, t['papers'])

    for name, inside, pulled, high, key in (('03', ('   ',) * 3, (True, False, False), 200, 'shut'), ('04', DRAWERS, (True, False, True), 200, 'two'), ('05', DRAWERS, (True, True, True), 200, 'middle'), ('07', SECOND, (True, True, True), 200, 'second')):
        s = Sheet(700, high)
        drawers(s, 22, 34, t['names'], inside, pulled, w=68)
        s.save(name, lang, t[key])

    s = Sheet(700, 170)
    paper(s, 350, 84, big(RIGHT), 0, 1.15)
    s.save('06', lang, t['full'])

    s = Sheet(700, 150)
    for g in range(3):
        x = 20 + 224 * g
        for j in range(3):
            s.rect(x + 70 * j, 16, 70, 84, '#fffdf7', INK, 2.4)
        s.text(x + 105, 134, t['names'][g], size=24, bold=True)
    s.save('08', lang, t['home'])


both(draw, TEXT)
