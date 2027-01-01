"""The pictures of S2 6.4: 403 − 168, where the red tray is empty and the help comes from one tray farther on.

STAGES has what lies in the trays; no band changes the number. LUKA is his slip: the ten stays a ten, although one bundle went on to the loose rods.
"""
import kit
from lane import BLUE, BLUE_EDGE, INK, RED, RUST, band, columns, digits_of, euclid_asleep, guest, room, squares, table
from sheet import Sheet, both

A, B = 403, 168
STAGES = [(4, 0, 3), (3, 10, 3), (3, 9, 13), (2, 3, 5)]                            # start, blue band, red band, after the cart
VALUE = [100 * b + 10 * r + e for b, r, e in STAGES]
LUKA = 100 * (3 - 1) + 10 * (10 - 6) + (13 - 8)
assert VALUE == [403, 403, 403, 235] and A - B == 235 and 235 + B == A
assert LUKA == 245 and (13 - 8, 10 - (6 + 1), 4 - (1 + 1)) == (5, 3, 2)
assert 250 - 17 == 233 and (10 - 7, 4 - 1, 2) == (3, 3, 2)                          # one band first
assert 500 - 237 == 263 and (10 - 7, 10 - 3, 5 - 2) == (3, 7, 3)                   # 373: two bands opened, and both marks forgotten
HOME = (200, 37)
assert HOME[0] - HOME[1] == 163 and (10 - 7, 9 - 3, 1) == (3, 6, 1)


def put(s, at, row, n, size):
    for place, d in enumerate(digits_of(n)):
        x, y = at(row, place)
        s.text(x, y + size * .24, str(d), size=round(size * .66), bold=True)


def page(s, x, y, a, b, size, lang, answer=None):
    """A subtraction without the small digits."""
    at = squares(s, x, y, 4, 3, size)
    put(s, at, 1, a, size)
    put(s, at, 2, b, size)
    px, py = at(2, 3)
    s.text(px, py + (size * .24 if lang == 'en' else -size * .26), '−', size=round(size * .66), bold=True)
    s.line(x + 6, y + 3 * size, x + 4 * size - 3, y + 3 * size, INK, 4)
    if answer is not None:
        put(s, at, 3, answer, size)
    return at


TEXT = {
    'en': dict(cat='The counting table with four big bundles, three rods, and a black cat curled up in the empty red tray', knock='Oliver knocks at the empty red tray, and the cat walks away',
               ten='A blue band flies: three big bundles are left, nine bundles fill the red tray and the tenth lies in front of it', nine='A red band flies: nine bundles are left in the red tray, and ten loose rods lie in front of three others',
               luka='The table shows 2, 3 and 5, and beside it is the page of Luka with the small digits 3, 10 and 13 and the answer 245', page='The finished page 403 minus 168 = 235 with its small digits; a blue band and a red one lie open on the floor', home='The cat sleeps on the page, on the middle digit of the upper number',
               sheet='Squared paper with 200 minus 37, and a sheet with three trays and only two blue strokes'),
    'vi': dict(cat='Bàn đếm có bốn bó to, ba que lẻ, và một con mèo đen cuộn tròn trong khay đỏ trống', knock='Oliver gõ vào khay đỏ trống, con mèo bỏ đi',
               ten='Dây xanh bay đi: còn ba bó to, chín bó nằm kín khay đỏ, bó thứ mười nằm phía trước', nine='Dây đỏ bay đi: khay đỏ còn chín bó, mười que lẻ nằm trước khay đang có ba que',
               luka='Bàn đếm ghi 2, 3 và 5, bên cạnh là trang giấy của chú Luka chỉ có một số nhớ, kết quả 245', page='Trang giấy làm xong 403 trừ 168 bằng 235, có đủ hai số nhớ; dưới sàn có một sợi dây xanh và một sợi dây đỏ đã tháo', home='Con mèo ngủ trên trang giấy, nằm đúng lên chữ số ở giữa của số bên trên',
               sheet='Giấy kẻ ô có phép tính 200 trừ 37, và tờ giấy vẽ ba khay chỉ có hai vạch xanh'),
}


def draw(lang, t, num):
    # 1: a 0 that purrs
    s = Sheet(700, 372)
    room(s, 150)
    spot = table(s, 46, 20, .87, *STAGES[0], legs=32)
    x, y = spot.groove('red', 5)
    s.add(euclid_asleep(x, y - 14, 2.05))
    s.save('01', lang, t['cat'])

    # 2: knock, knock
    s = Sheet(700, 440)
    room(s, 250)
    s.add(kit.person('oliver', 232, 326, 1.75, 1, -14))
    spot = table(s, 90, 196, .74, *STAGES[0], legs=26)
    for a, b in ((312, 168), (330, 158), (346, 170)):
        s.line(a, b, a + (a - 329) * .5, b - 16, RUST, 4)
    s.add(kit.cat(652, 424, 1.3, '#26241f', 1))
    s.save('02', lang, t['knock'])

    # 3: ten bundles come, and nine find a groove
    s = Sheet(700, 490)
    room(s, 190)
    table(s, 46, 86, .87, 3, 9, 3, front=(0, 1, 0), legs=24)
    s.add(band(236, 42, 1.05, 'blue', 'flying', -6))
    s.save('03', lang, t['ten'])

    # 4: nine stay at home
    s = Sheet(700, 480)
    room(s, 190)
    table(s, 46, 76, .87, 3, 9, 3, front=(0, 0, 10), legs=24)
    s.add(band(452, 42, 1.5, 'red', 'flying', -8))
    s.save('04', lang, t['nine'])

    # 5: Luka has another answer
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#f7efdc')
    table(s, 14, 34, .58, *STAGES[-1], digits=True, legs=0)
    at = page(s, 463, 34, A, B, 54, lang, LUKA)
    if lang == 'en':
        for place, d in ((2, 3), (1, 10), (0, 13)):
            x, y = at(1, place)
            s.line(x - 15, y + 14, x + 15, y - 14, RUST, 4)
            s.text(x, at(0, place)[1] + 17, str(d), RUST, size=27, bold=True)
    else:
        x, y = at(2, 2)
        s.text(x - 16, y - 11, '1', BLUE_EDGE, size=19, bold=True)
    s.save('05', lang, t['luka'])

    # 6: the page with its small digits
    s = Sheet(700, 360)
    room(s, 215)
    columns(s, 246, 52, A, B, '−', lang, size=60)
    s.add(band(292, 334, .5, 'blue', 'open'), band(428, 336, .95, 'red', 'open'))
    s.add(guest('luka', 110, 344, 1.6, 1, 12), kit.person('oliver', 600, 344, 1.75, -1, 32))
    s.save('06', lang, t['page'])

    # 7: now somebody is at home
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#ecd2a8')
    at = columns(s, 228, 40, A, B, '−', lang, size=64)
    x, y = at(1, 1)
    s.add(euclid_asleep(x + 2, y, .92))
    s.save('07', lang, t['home'])

    # 8: now you
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 320, '#ecd2a8')
    page(s, 52, 58, *HOME, 52, lang)
    s.rect(330, 42, 342, 236, '#fffdf7', INK, 2, r=4)
    for i, (colour, fill) in enumerate(((BLUE, '#d3e3f5'), (RED, '#f8d6cf'), (INK, '#f7ecd2'))):
        x = 340 + 110 * i
        s.rect(x, 58, 102, 204, fill, colour, 2.4, r=8)
        for j in range(int(str(HOME[0])[i])):
            s.line(x + 14 + 17 * j, 82, x + 14 + 17 * j, 138, colour, 5)
    s.save('08', lang, t['sheet'])


both(draw, TEXT)
