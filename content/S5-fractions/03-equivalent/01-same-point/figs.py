"""The pictures of S5 3.1: four notes with four fractions, and all of them lie at one board of the counter.

The way from nail 0 to nail 1 is one tray, 60 cm, and has 15 boards. One half is 30 cm, in the middle of the eighth board. Three halves are 90 cm, in the middle of board 23.
"""
# ruff: noqa: E501
import sys
from fractions import Fraction
from pathlib import Path

import kit
from cakes import CREAM, DARK, INK, RUST, WOOD, clock, cloth, counter, fraction, frame, point, shop, strip
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from backroom import BOARDS, board_of, key, note, open_board  # noqa: E402

NOTES, SPARE = [(1, 2), (2, 4), (3, 6), (4, 8)], [(3, 2), (6, 4)]
assert {Fraction(*n) for n in NOTES} == {Fraction(1, 2)} and {Fraction(*n) for n in SPARE} == {Fraction(3, 2)}
assert board_of(Fraction(1, 2)) == 8 and board_of(Fraction(3, 2)) == 23

TEXT = {
    'en': dict(at='at', spare='Spare key', notes='Four notes with the fractions 1/2, 2/4, 3/6 and 4/8; they were in a flour tin, in a shoe, behind a clock and between the wire frames', half='A paper strip with two equal parts lies above the counter; one part is coloured, and an arrow goes from its end down to a board',
               quarter='A paper strip with four equal parts lies above the counter, and two parts are coloured; the boards of the counter can be counted', four='Four paper strips of the same length lie one under the other, in halves, quarters, sixths and eighths; the coloured pieces all end on one line, and a key lies under the board below',
               door='Oliver holds the key beside the open door of the back room, and two notes with 3/2 and 6/4 hang on the door; Alice holds a saucer', over='Two long strips lie over the counter from nail 0 to nail 2; three halves and six quarters end at the same board, and a key lies there', home='Four strips of paper with folds lie on a table, with a pencil'),
    'vi': dict(at='ở', spare='Chìa dự phòng', notes='Bốn mẩu giấy ghi các phân số 1/2, 2/4, 3/6 và 4/8; chúng nằm trong hộp bột, trong chiếc giày, sau đồng hồ và giữa các khung dây', half='Một dải giấy có hai phần bằng nhau nằm phía trên quầy; một phần được tô màu, mũi tên đi từ cuối phần ấy xuống một tấm ván',
               quarter='Một dải giấy có bốn phần bằng nhau nằm phía trên quầy, hai phần được tô màu; đếm được từng tấm ván của quầy', four='Bốn dải giấy dài bằng nhau xếp dưới nhau, chia thành hai, bốn, sáu và tám phần bằng nhau; các đoạn tô màu đều hết ở cùng một đường, chìa khoá nằm dưới tấm ván bên dưới',
               door='Oliver cầm chìa khoá đứng cạnh cánh cửa phòng sau đang mở, trên cửa treo hai mẩu giấy ghi 3/2 và 6/4; Alice cầm một chiếc đĩa', over='Hai dải giấy dài nằm phía trên quầy từ đinh 0 đến đinh 2; ba phần hai và sáu phần tư hết ở cùng một tấm ván, chìa khoá nằm ở đó', home='Bốn dải giấy có nếp gấp nằm trên bàn, cạnh một chiếc bút chì'),
}


def tin(x, y):
    return f'<g stroke="{DARK}" stroke-width="2.4" stroke-linejoin="round"><path d="M{x - 42} {y - 78} V{y} H{x + 42} V{y - 78} Z" fill="#8fb3c4"/><rect x="{x - 46}" y="{y - 92}" width="92" height="17" rx="4" fill="#6f97aa"/><path d="M{x} {y - 62} C{x - 16} {y - 44} {x - 12} {y - 20} {x} {y - 14} C{x + 12} {y - 20} {x + 16} {y - 44} {x} {y - 62} Z M{x} {y - 50} V{y - 14}" fill="#f4dfa8"/></g>'


def shoe(x, y):
    return f'<g stroke="{DARK}" stroke-width="2.6" stroke-linejoin="round"><path d="M{x - 50} {y - 9} V{y - 62} Q{x - 34} {y - 54} {x - 16} {y - 62} Q{x - 8} {y - 34} {x + 32} {y - 30} Q{x + 54} {y - 26} {x + 52} {y - 9} Z" fill="#8a4f33"/><path d="M{x - 52} {y - 9} H{x + 54} V{y} H{x - 52} Z" fill="#3b2a1c"/><path d="M{x - 10} {y - 44} l14 -8 M{x - 1} {y - 37} l14 -8" stroke="{CREAM}" stroke-width="3.4"/></g>'


def draw(lang, t, num):
    # 1: the notes, each under the place where it was
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f8ead0')
    s.rect(0, 128, 700, 9, WOOD, DARK, 2)
    for i, name in enumerate(NOTES):
        x = 94 + 171 * i
        s.add(note(x, 236, t['at'], name, 1.18, (-3, 2, -2, 3)[i]))
    s.add(tin(94, 128), shoe(265, 128), clock(436, 78, 46, 10, 10), frame(560, 30, 84, 5, k=.7))
    s.save('01', lang, t['notes'])

    # 2 and 3: one strip and the counter
    for number, n, words in (('02', 2, 'half'), ('03', 4, 'quarter')):
        s = Sheet(700, 330)
        s.rect(0, 0, 700, 330, '#f8ead0')
        y = 220
        at = counter(s, 70, y, 560, 1, BOARDS, front=130)
        name = NOTES[(2, 4).index(n)]
        put = strip(s, 70, 78, 560, n, name[0], h=72)
        assert abs(put(name[0])[2] - at(Fraction(1, 2))) < .01
        if n == 4:                                                                 # the chalk cross of the first strip
            a, b = at(Fraction(7, BOARDS)) + 5, at(Fraction(8, BOARDS)) - 5
            s.add(f'<path d="M{a:.1f} {y + 4} L{b:.1f} {y + 21} M{b:.1f} {y + 4} L{a:.1f} {y + 21}" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/><path d="M{a:.1f} {y + 4} L{b:.1f} {y + 21} M{b:.1f} {y + 4} L{a:.1f} {y + 21}" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')
        if n == 2:
            point(s, at(Fraction(*name)), 152, y)
        s.save(number, lang, t[words])

    # 4: all four
    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#f8ead0')
    y = 372
    at = counter(s, 90, y, 560, 1, BOARDS, front=130)
    open_board(s, at, y, 8)
    for i, name in enumerate(NOTES):

        put = strip(s, 90, 20 + 74 * i, 560, name[1], name[0], h=58)
        assert abs(put(name[0])[2] - at(Fraction(1, 2))) < .01
        s.add(fraction(44, 49 + 74 * i, name, 25))
    x = at(Fraction(1, 2))
    s.add(f'<path d="M{x} 10 V{y - 4}" stroke="{CREAM}" stroke-width="7"/><path d="M{x} 10 V{y - 4}" stroke="{RUST}" stroke-width="3.6" stroke-dasharray="8 6"/>', key(x - 78, y - 20, .95))
    s.save('04', lang, t['four'])

    # 5: the door of the back room
    s = Sheet(700, 430)
    shop(s, 350, rail=False, lamp=False)
    s.rect(372, 24, 190, 326, '#3a2c22', DARK, 3)
    s.add(f'<path d="M372 24 L196 44 V392 L372 350 Z" fill="#7fa491" stroke="{DARK}" stroke-width="3" stroke-linejoin="round"/><circle cx="214" cy="226" r="8" fill="#f2c230" stroke="{DARK}" stroke-width="2"/>')
    s.add(note(290, 145, t['at'], SPARE[0], .86, -3), note(290, 274, t['at'], SPARE[1], .86, 2))
    s.text(286, 74, t['spare'], '#fff', 'middle', 23, True)
    s.add(kit.person('oliver', 96, 404, 1.75, 1, 24), key(192, 241, .9, -20))
    s.add(kit.person('alice', 622, 404, 1.75, -1, 10), f'<ellipse cx="548" cy="280" rx="36" ry="9" fill="#fff" stroke="{INK}" stroke-width="2.4"/><path d="M526 284 q22 12 44 0" fill="none" stroke="#3f78b5" stroke-width="3"/>')
    s.save('05', lang, t['door'])

    # 6: behind nail 1
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f8ead0')
    y, unit = 246, 292
    at = counter(s, 84, y, unit, 2, BOARDS, front=130)
    open_board(s, at, y, 23, .8)

    for i, name in enumerate(SPARE):
        put = strip(s, 84, 22 + 76 * i, unit, name[1], name[0], h=60, total=2)
        assert abs(put(name[0])[2] - at(Fraction(3, 2))) < .01
        s.add(fraction(42, 52 + 76 * i, name, 25))
    x = at(Fraction(3, 2))
    s.add(f'<path d="M{x} 12 V{y - 4}" stroke="{CREAM}" stroke-width="7"/><path d="M{x} 12 V{y - 4}" stroke="{RUST}" stroke-width="3.6" stroke-dasharray="8 6"/>', key(x - 62, y - 20, .85))
    s.save('06', lang, t['over'])

    # 7: at home. Nothing is coloured yet, so the picture does not tell where the pieces end
    s = Sheet(700, 360)
    cloth(s)
    for i, n in enumerate((2, 4, 8, 6)):
        strip(s, 60, 28 + 72 * i, 580, n, h=54)
    s.add(f'<g transform="translate(430 330) rotate(-3)" stroke="{DARK}" stroke-width="2" stroke-linejoin="round"><rect x="0" y="-8" width="170" height="16" fill="#d9822b"/><path d="M170 -8 L200 0 L170 8 Z" fill="#f6e0b8"/><path d="M190 -3 L200 0 L190 3 Z" fill="{INK}"/></g>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
