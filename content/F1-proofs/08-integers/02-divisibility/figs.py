"""The six pictures of F1 8.2: rods beside a stone, rod 0, the joint, rod 5, two neighbours and the map."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import DIVISORS, LONG, SHORT

STONE = '#cfc8b8'
TEXT = {
    'en': dict(
        stone='stone of 12', rod='rod', zero='rod 0, laid down for the tenth time', zero_stone='stone', fingers='fingers', times='times', joint='joint',
        both='row', left='1 finger', gap='gap', needs='a rod that fits into both stops here in each stone', here='the rod has to fit in here too',
        boxes=['b = a · k', 'the rod a comes out at the end', '0 and signs', 'a rod 0 never moves', 'Size', '|a| ≤ |b| if b is not 0', 'Sum and difference', 'fits into both: fits into b + c, b − c',
               'Neighbours', 'they share only rod 1', 'Not back again', 'fits into b + c: perhaps not into b'],
        titles=['A stone of 12 fingers and below it the rods 1, 2, 3, 4, 5, 6 and 12, laid end to end. Rod 5 leaves two fingers',
                'Oliver stands at the beginning of a long stone. All his marks are at one place',
                'Stones of 24 and 36 fingers in a row, and rod 6 laid ten times below them',
                'The same row with rod 5 laid twelve times. One rod lies across the joint at 24',
                'Stones of 24 and 25 fingers one above the other. One finger is left over',
                'A map from the equation b = a times k to five facts, one of them in orange']),
    'vi': dict(
        stone='viên đá 12 đốt', rod='thước', zero='thước số 0, đặt đến lần thứ mười', zero_stone='viên đá', fingers='đốt', times='lần', joint='chỗ nối',
        both='cả hàng', left='1 đốt', gap='hở', needs='thước vừa cả hai viên thì ở viên nào cũng dừng tại đây', here='thước cũng phải vừa với đoạn này',
        boxes=['b = a · k', 'đầu thước a trùng đầu viên đá', 'Số 0 và dấu', 'thước số 0 không đi đâu cả', 'Độ lớn', '|a| ≤ |b| nếu b khác 0', 'Tổng và hiệu', 'vừa cả hai: vừa b + c, b − c',
               'Hai số liền nhau', 'chỉ có chung thước số 1', 'Không có lối về', 'vừa b + c, chưa chắc vừa b'],
        titles=['Viên đá 12 đốt, bên dưới là các thước số 1, 2, 3, 4, 5, 6 và 12 đặt nối nhau. Thước số 5 để hở hai đốt',
                'Oliver đứng ở đầu một viên đá dài. Mọi vết đánh dấu của cậu nằm ở cùng một chỗ',
                'Hai viên đá 24 và 36 đốt nối nhau, bên dưới là thước số 6 đặt mười lần',
                'Vẫn hàng đá ấy với thước số 5 đặt mười hai lần. Có một lần thước nằm vắt ngang chỗ nối ở 24',
                'Hai viên đá 24 và 25 đốt, viên trên viên dưới. Còn lại đúng một đốt',
                'Sơ đồ đi từ đẳng thức b bằng a nhân k đến năm điều, một điều ở ô màu cam']),
}


def laid(s, x, y, u, a, total, colour, h=22):
    """Rod a, laid end to end below something of the length total."""
    for k in range(total // a):
        s.rect(x + k * a * u, y, a * u, h, colour, INK, 1.2, opacity=.25 if k % 2 else .5)
    return x + total // a * a * u


def rods(t, num):
    s, x, u = Sheet(700, 340), 120, 44
    s.rect(x, 14, 12 * u, 36, STONE, INK, r=3)
    s.text(x + 6 * u, 38, t['stone'], bold=True)
    for i, a in enumerate((1, 2, 3, 4, 5, 6, 12)):
        y = 68 + i * 37
        s.text(x - 14, y + 19, f"{t['rod']} {a}", at='end')
        end = laid(s, x, y, u, a, 12, BLUE if a in DIVISORS else ORANGE, 26)
        if end < x + 12 * u:
            s.rect(end, y, x + 12 * u - end, 26, stroke=ORANGE, width=1.5)
            s.text((end + x + 12 * u) / 2, y + 19, t['gap'], bold=True)
    for v in range(0, 13):
        s.text(x + v * u, 332, v, size=14)
    return s


def rod_zero(t, num):
    s = Sheet(700, 240)
    s.line(20, 222, 680, 222, GREY, 2)
    s.rect(190, 164, 470, 58, STONE, INK, r=3)
    s.text(425, 200, t['zero_stone'], bold=True)
    s.add(kit.person('oliver', 130, 222, 1.35, 1, 0))
    s.line(190, 146, 190, 164, ORANGE, 2.5)
    s.text(206, 146, t['zero'], at='start')
    return s


def row(s, t, x, y, u):
    for start, long in ((0, SHORT), (SHORT, LONG)):
        s.rect(x + start * u, y, long * u, 46, STONE, INK, r=3)
        s.text(x + (start + long / 2) * u, y + 29, long, size=18, bold=True)


def at_joint(t, num):
    s, x, u = Sheet(700, 210), 35, 10.5
    row(s, t, x, 40, u)
    s.text(x + SHORT * u, 26, t['joint'])
    end = laid(s, x, 104, u, 6, 60, BLUE, 28)
    s.line(x + SHORT * u, 32, x + SHORT * u, 144, INK, 2.5, '6 5')
    s.size(x, 160, x + SHORT * u - 3, 160, f"4 {t['times']}")
    s.size(x + SHORT * u + 3, 160, end, 160, f"6 {t['times']}")
    return s


def across(t, num):
    s, x, u = Sheet(700, 220), 35, 10.5
    row(s, t, x, 40, u)
    s.text(x + SHORT * u, 26, t['joint'])
    laid(s, x, 104, u, 5, 60, ORANGE, 28)
    s.rect(x + 20 * u, 104, 5 * u, 28, stroke=INK, width=3.5)
    s.line(x + SHORT * u, 32, x + SHORT * u, 144, INK, 2.5, '6 5')
    for v in (0, 20, 25, 60):
        s.text(x + v * u, 162, v, bold=v in (20, 25))
    s.size(x, 182, x + 60 * u, 182, f"12 {t['times']}")
    return s


def neighbours(t, num):
    s, x, u = Sheet(700, 230), 40, 24
    for i, long in enumerate((SHORT, SHORT + 1)):
        s.rect(x, 44 + i * 62, long * u, 44, STONE, INK, r=3)
        s.text(x + 60, 72 + i * 62, f"{long} {t['fingers']}", bold=True)
    s.rect(x + 24 * u, 106, u, 44, ORANGE, INK, opacity=.6)
    s.line(x + 24 * u, 26, x + 24 * u, 160, INK, 2, '6 5')
    s.text(x + 24 * u - 8, 32, t['needs'], at='end', size=15)
    s.arrow(x + 24.5 * u, 184, x + 24.5 * u, 156, INK, 2)
    s.text(x + 25 * u, 206, f"{t['left']}: {t['here']}", at='end')
    return s


def lies_on(t, num):
    s, b = Sheet(700, 340), t['boxes']

    def box(x, y, w, k, fill='#fff'):
        s.rect(x, y, w, 66, fill, INK, r=9)
        s.text(x + w / 2, y + 28, b[2 * k], bold=True)
        s.text(x + w / 2, y + 51, b[2 * k + 1], size=14)

    box(220, 12, 260, 0, SAND)
    box(10, 136, 200, 1)
    box(480, 136, 210, 2)
    box(220, 136, 250, 3)
    box(480, 260, 210, 4)
    box(220, 260, 250, 5, '#fbe3cf')
    for x1, y1, x2, y2 in ((290, 82, 130, 132), (350, 82, 350, 132), (410, 82, 570, 132), (585, 206, 585, 256), (450, 206, 520, 256)):
        s.arrow(x1, y1, x2, y2, INK, 2)
    s.line(345, 206, 345, 256, ORANGE, 2.5, '6 5')
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((rods, rod_zero, at_joint, across, neighbours, lies_on), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
