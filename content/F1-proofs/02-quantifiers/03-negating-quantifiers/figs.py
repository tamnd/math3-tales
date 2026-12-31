"""The seven pictures of F1 2.3: one bent key, four hooks, planks in a row and side by side, the box of found keys, the Mondays, the walk of "not", and what lies on what."""
import runpy
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BAG, FOUND, HOOKS

STREET = runpy.run_path(str(Path(__file__).parents[1] / 'street.py'))
door, key, planks, slip, BRASS = (STREET[k] for k in ('door', 'key', 'planks', 'slip', 'BRASS'))
TEXT = {
    'en': dict(
        sign='All my keys turn', pencil='All?', bent='one bent key: the sign is false', rest='22 more: nothing changes',
        turn='turn', all_='All turn', none='None turns', one='One or more do not', yes='true', no='false',
        and_='"and": one gap is enough', or_='"or": each one must be broken',
        minute='minute', hope='still hope', done='it is false', bag='15 found keys at door 5',
        monday='cut on a Monday', other='cut on another day', turns='turns', bad='does not turn', counter='counterexample', silent='the sentence does not speak about it', good='as promised',
        walk=[[('not', 0), ('for all x', 1), ('P(x)', 2)], [('there is x', 1), ('not', 0), ('P(x)', 2)], [('not', 0), ('there is x', 1), ('P(x)', 2)], [('for all x', 1), ('not', 0), ('P(x)', 2)]], same='the same as',
        planks=[[(20, 220, 'A counterexample', 'one is enough'), (240, 220, 'The condition stays', '"if" becomes "and"'), (460, 220, 'No largest number', 'each m has m + 1')],
                [(20, 330, 'Not "for all"', 'there is one that does not'), (350, 330, 'Not "there is"', 'for all: it does not')],
                [(20, 330, '"All" is a long "and"', '"there is" is a long "or"'), (350, 330, 'De Morgan, Chapter 1', '"and" and "or" change places')]],
        titles=['The sign All my keys turn with a word in pencil under it. Below it one bent key in a ring, and beside it 22 small grey keys',
                'Four hooks with three keys each. On them 3, 2, 1 and 0 keys turn. Under each hook stands which of three sentences is true',
                'At the top a path of three planks in a row, and the middle one is broken. Below, three planks side by side over a stream, two are broken and one is left',
                'A door with the number 5 and 15 cells, one for each found key. The first 14 failures leave hope. The last one decides',
                'A table with four fields: cut on a Monday or not, turns or not. Only the field Monday and does not turn is marked as a counterexample',
                'Two lines of boxes. Not, for all x, P of x becomes there is x, not, P of x. Not, there is x, P of x becomes for all x, not, P of x',
                'Planks: the long and and the long or beside the rules of De Morgan at the bottom, then the two rules for not, on top counterexample, condition and no largest number']),
    'vi': dict(
        sign='Mọi chìa khóa của tôi đều mở được', pencil='Chiếc nào cũng thế ạ?', bent='một chìa cong: câu trên biển sai', rest='thêm 22 chiếc: chẳng đổi gì',
        turn='mở được', all_='Chiếc nào cũng mở', none='Không chiếc nào mở', one='Có chiếc không mở', yes='đúng', no='sai',
        and_='"và": hỏng một tấm là tắc', or_='"hoặc": hỏng hết mới tắc',
        minute='phút', hope='vẫn còn hy vọng', done='giờ mới biết là sai', bag='15 chiếc chìa nhặt được, thử ở cửa số 5',
        monday='cắt vào thứ Hai', other='cắt vào ngày khác', turns='mở được', bad='không mở được', counter='phản ví dụ', silent='câu kia không nói về loại này', good='đúng như lời hứa',
        walk=[[('không', 0), ('với mọi x', 1), ('P(x)', 2)], [('tồn tại x', 1), ('không', 0), ('P(x)', 2)], [('không', 0), ('tồn tại x', 1), ('P(x)', 2)], [('với mọi x', 1), ('không', 0), ('P(x)', 2)]], same='tương đương',
        planks=[[(20, 220, 'Phản ví dụ', 'một là đủ'), (240, 220, 'Điều kiện giữ nguyên', '"nếu" thành "và"'), (460, 220, 'Không có số lớn nhất', 'mỗi m đều có m + 1')],
                [(20, 330, 'Không phải "với mọi"', 'có một cái làm câu sai'), (350, 330, 'Không "tồn tại"', 'cái nào cũng làm câu sai')],
                [(20, 330, '"Mọi" là chữ "và" kéo dài', '"có một" là chữ "hoặc" kéo dài'), (350, 330, 'De Morgan, Chương 1', '"và" với "hoặc" đổi chỗ')]],
        titles=['Biển hiệu Mọi chìa khóa của tôi đều mở được, bên dưới có dòng bút chì. Phía dưới là một chiếc chìa cong được khoanh lại và 22 chiếc chìa nhỏ màu xám',
                'Bốn cái móc, mỗi móc ba chiếc chìa. Số chìa mở được lần lượt là 3, 2, 1 và 0. Dưới mỗi móc ghi câu nào trong ba câu là đúng',
                'Phía trên là lối đi qua ba tấm ván nối nhau, tấm giữa đã gãy. Phía dưới là ba tấm ván cạnh nhau bắc qua suối, hai tấm gãy và một tấm còn lành',
                'Cánh cửa số 5 và 15 ô, mỗi ô một chiếc chìa nhặt được. Mười bốn ô đầu hỏng vẫn còn hy vọng. Ô cuối quyết định',
                'Bảng bốn ô: cắt vào thứ Hai hay ngày khác, mở được hay không. Chỉ ô thứ Hai và không mở được là phản ví dụ',
                'Hai dòng ô chữ. Không, với mọi x, P của x thành tồn tại x, không, P của x. Không, tồn tại x, P của x thành với mọi x, không, P của x',
                'Những tấm ván: chữ và kéo dài, chữ hoặc kéo dài và quy tắc De Morgan ở dưới, rồi hai quy tắc cho chữ không, trên cùng là phản ví dụ, điều kiện và không có số lớn nhất']),
}


def bent(s, x, y, colour=ORANGE, k=1.0):
    """The key from the sardine tin: its shaft goes up in a bow."""
    s.ring(x, y, 15 * k, colour=colour, width=6 * k, dash='')
    s.path(f'M{x + 15 * k} {y}c{34 * k} 2 {34 * k} {4 * k} {52 * k} {-22 * k}c{12 * k} {-18 * k} {30 * k} {-14 * k} {32 * k} {2 * k}', stroke=colour, width=8 * k)
    s.path(f'M{x + 62 * k} {y - 14 * k}l{14 * k} {10 * k}M{x + 74 * k} {y - 30 * k}l{12 * k} {9 * k}', stroke=colour, width=8 * k)


def small(s, x, y, good, k=.62):
    """A hanging key: a straight one turns, and one with a bend does not."""
    colour = BRASS if good else GREY
    s.ring(x, y, 11, colour=colour, width=4.5, dash='')
    if good:
        s.line(x, y + 11, x, y + 72, colour, 6)
        for d in (46, 58, 70):
            s.line(x, y + d, x + 13, y + d, colour, 5)
    else:
        s.path(f'M{x} {y + 11}v24l-13 12l15 10l-8 14', stroke=colour, width=6)
        s.line(x - 6, y + 70, x + 8, y + 74, colour, 5)


def cross(s, x, y, r=8, colour=ORANGE, width=3.5):
    s.line(x - r, y - r, x + r, y + r, colour, width)
    s.line(x - r, y + r, x + r, y - r, colour, width)


def row(t):
    s = Sheet(700, 268)
    s.rect(130, 10, 440, 56, '#3d3a45', INK, 2, r=6)
    s.text(350, 46, t['sign'], '#f1cf6b', size=20, bold=True)
    s.text(568, 90, t['pencil'], GREY, at='end', italic=True, size=17)
    s.rect(24, 112, 134, 84, '#fbeee2', ORANGE, 3, r=12)
    bent(s, 52, 168)
    s.text(24, 232, t['bent'], at='start', bold=True)
    for i in range(BAG - 1):
        x, y = 196 + i % 11 * 45, 124 + i // 11 * 42
        s.ring(x, y, 7, colour='#b5b5b5', width=3, dash='')
        s.line(x + 7, y, x + 30, y, '#b5b5b5', 4)
        s.line(x + 26, y, x + 26, y + 9, '#b5b5b5', 4)
        s.line(x + 19, y, x + 19, y + 7, '#b5b5b5', 4)
    s.text(676, 232, t['rest'], at='end')
    return s


def hooks(t):
    s = Sheet(700, 300)
    for i, good in enumerate(HOOKS):
        x = 212 + i * 136
        s.line(x - 46, 24, x + 46, 24, INK, 5)
        for j in range(3):
            small(s, x - 34 + j * 34, 42, j < good)
        s.text(x, 150, f'{good} {t["turn"]}', bold=True, size=15)
        for r, on in enumerate((good == 3, good == 0, good < 3)):
            y = 170 + r * 42
            s.rect(x - 56, y, 112, 34, (GREY, GREY, ORANGE)[r] if on else PALE, None, r=5, opacity=.55 if on else .45)
            s.text(x, y + 23, t['yes'] if on else t['no'], bold=on, size=15)
    for r, name in enumerate((t['all_'], t['none'], t['one'])):
        s.text(146, 193 + r * 42, name, at='end', size=14, bold=r == 2)
    return s


def plank(s, x, y, w, broken):
    if not broken:
        s.rect(x, y, w, 20, '#c79f68', INK, 1.6, r=2)
        return
    m = x + w / 2
    s.poly([(x, y), (m - 16, y), (m - 24, y + 7), (m - 13, y + 12), (m - 22, y + 20), (x, y + 20)], '#c79f68', INK, 1.6)
    s.poly([(x + w, y), (m + 14, y), (m + 22, y + 8), (m + 12, y + 13), (m + 20, y + 20), (x + w, y + 20)], '#c79f68', INK, 1.6)
    cross(s, m, y + 10, 9)


def crossing(t):
    s = Sheet(700, 340)
    s.text(350, 28, t['and_'], bold=True)
    s.rect(0, 44, 700, 74, '#dcebf5')
    for x in (0, 218, 430, 648):
        s.rect(x, 50, 52, 62, '#cfdcb5', INK, 1.4, r=8)
    for i in range(3):
        plank(s, 44 + i * 213 + (0 if i else 0), 71, 184, i == 1)
        s.text(136 + i * 213, 66, i + 1, bold=True, size=15)
    s.text(350, 160, t['or_'], bold=True)
    s.rect(0, 176, 700, 154, '#dcebf5')
    for x in (0, 560):
        s.rect(x, 180, 140, 146, '#cfdcb5', INK, 1.4, r=8)
    for i in range(3):
        plank(s, 126, 194 + i * 45, 448, i < 2)
        s.text(110, 210 + i * 45, i + 1, bold=True, size=15)
    s.arrow(594, 294, 676, 294, INK, 3)
    s.arrow(24, 294, 92, 294, INK, 3)
    return s


def bag(t):
    s = Sheet(700, 196)
    door(s, 24, 28, 78, 140, 5)
    s.text(410, 34, t['bag'], bold=True)
    for i in range(FOUND):
        x, y = 128 + i * 37, 56
        last = i == FOUND - 1
        s.rect(x, y, 32, 52, '#fbeee2' if last else '#fff', ORANGE if last else GREY, 3 if last else 1.5, r=5)
        s.text(x + 16, y + 18, i + 1, size=14, bold=last)
        cross(s, x + 16, y + 36, 8, INK if last else GREY, 3)
    s.path('M128 116v10h513v-10', stroke=GREY, width=2)
    s.text(384, 146, f'{FOUND - 1}: {t["hope"]}', size=15)
    s.arrow(662, 160, 662, 114, ORANGE, 3)
    s.text(684, 180, f'{FOUND}: {t["done"]}', at='end', bold=True, size=15)
    return s


def monday(t):
    s = Sheet(700, 250)
    for c, head in enumerate((t['turns'], t['bad'])):
        s.text(310 + c * 258, 28, head, bold=True)
    for r, head in enumerate((t['monday'], t['other'])):
        s.text(166, 92 + r * 98, head, at='end', bold=True, size=15)
        for c in range(2):
            hit = r == 0 and c == 1
            x, y = 184 + c * 258, 42 + r * 98
            s.rect(x, y, 250, 90, '#fbdcc0' if hit else '#fff' if r else '#eef4fa', ORANGE if hit else GREY, 3.5 if hit else 1.4, r=6)
            if c:
                bent(s, x + 66, y + 48, ORANGE if hit else GREY, .8)
            else:
                key(s, x + 54, y + 30, (3, 1, 2), BRASS if r == 0 else GREY, tall=5)
            s.text(x + 125, y + 78, t['counter'] if hit else t['silent'] if r else t['good'], bold=hit, size=16 if hit else 14)
    return s


def walk(t):
    s = Sheet(700, 236)
    colours = {0: ORANGE, 1: BLUE, 2: GREY}
    for r in range(2):
        y = 30 + r * 112
        for side in range(2):
            x = 16 + side * 382
            for word, kind in t['walk'][2 * r + side]:
                w = {0: 70, 1: 124, 2: 74}[kind]
                s.rect(x, y, w, 52, colours[kind], INK if kind == 0 else None, 2, r=6, opacity=.32)
                s.text(x + w / 2, y + 32, word, bold=kind != 2)
                x += w + 8
        s.text(350, y + 20, t['same'], size=14)
        s.arrow(340, y + 32, 392, y + 32, INK, 2.5)
        s.arrow(360, y + 32, 308, y + 32, INK, 2.5)
        s.path(f'M52 {y + 58}c30 32 {420} 32 {482} 6', stroke=ORANGE, width=2, extra='stroke-dasharray="6 5"')
    return s


def lies(t):
    s = Sheet(700, 212)
    planks(s, t['planks'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((row, hooks, crossing, bag, monday, walk, lies), t['titles'], strict=True), 1):
        picture(t).save(f'{n:02d}', lang, title)


both(draw, TEXT)
