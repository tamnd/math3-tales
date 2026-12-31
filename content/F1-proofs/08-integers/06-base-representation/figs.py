"""The six pictures of F1 8.6: the wall, the two ways to pack, the order of the remainders, the way there and back, base 2, and the map."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FENCES, STONES, WRONG, digits

LIGHT = ['#fbe3cf', '#d7e6f3', '#e9e2cd']   # the first, the second and the third remainder
TEXT = {
    'en': dict(
        alice='Alice: tens', oliver='Oliver: dozens', order=['first', 'second', 'third'], right='filled from the right', left='filled from the left', stones='stones',
        divide='divide by 12', back='times 12, plus the digit', digit='remainder = digit', size='size of the pack', sign='digit',
        boxes=['8.3: one remainder', 'from 0 to b − 1', 'Chapter 7: strong induction', 'from the smaller to the next', 'One last digit', 'and one number of packs', 'Fewer packs than stones', 'so the steps come to an end',
               'The last digit tells', 'if 2, 3 or 5 fits (8.2)', 'Exactly one list', 'of digits in base b', 'Number of places', 'from the largest pack'],
        titles=['Alice and Oliver at the two ends of a wall that is full of notches in five long rows',
                'The 200 notches twice. Alice has 2 large rings with ten rings each. Oliver has 1 large ring with twelve rings, 4 rings and 8 single notches',
                'The remainders 8, 4, 1. Filled from the right they give 148, which is 200 stones. Filled from the left they give 841, which is 1201 stones',
                'The numbers 0, 1, 16, 200 in a row. Division leads to the left, times 12 plus the digit leads to the right. Between them stand the digits 1, 4, 8',
                'Eight packs of 128, 64, 32, 16, 8, 4, 2 and 1. The packs 128, 64 and 8 are full, the others are empty',
                'A map: one remainder gives one last digit, strong induction and fewer packs end the steps. Both give exactly one list of digits']),
    'vi': dict(
        alice='Alice: theo chục', oliver='Oliver: theo tá', order=['thứ nhất', 'thứ nhì', 'thứ ba'], right='điền từ phải sang', left='điền từ trái sang', stones='viên đá',
        divide='chia cho 12', back='nhân 12, cộng chữ số', digit='số dư = chữ số', size='cỡ của gói', sign='chữ số',
        boxes=['8.3: có đúng một số dư', 'từ 0 đến b − 1', 'Chương 7: quy nạp mạnh', 'từ các số nhỏ hơn đến số kế tiếp', 'Một chữ số cuối', 'và một số lượng gói', 'Số gói ít hơn số viên', 'nên các bước sẽ dừng',
               'Chữ số cuối cho biết', '2, 3, 5 có vừa không (8.2)', 'Đúng một dãy', 'chữ số trong cơ số b', 'Độ dài dòng chữ', 'tìm từ gói lớn nhất'],
        titles=['Alice và Oliver ở hai đầu một bức tường khắc kín vạch, xếp thành năm hàng dài',
                'Hai lần 200 vạch. Alice có 2 vòng lớn, mỗi vòng chứa mười vòng nhỏ. Oliver có 1 vòng lớn chứa mười hai vòng nhỏ, 4 vòng nhỏ và 8 vạch lẻ',
                'Các số dư 8, 4, 1. Điền từ phải sang thì được 148, tức 200 viên đá. Điền từ trái sang thì được 841, tức 1201 viên đá',
                'Các số 0, 1, 16, 200 xếp thành hàng. Phép chia đi sang trái, nhân 12 cộng chữ số thì đi sang phải. Ở giữa là các chữ số 1, 4, 8',
                'Tám gói cỡ 128, 64, 32, 16, 8, 4, 2 và 1. Các gói 128, 64 và 8 đầy, những gói khác trống',
                'Sơ đồ: một số dư cho một chữ số cuối, quy nạp mạnh và số gói nhỏ dần làm các bước dừng lại. Cả hai cho đúng một dãy chữ số']),
}


def notches(s, x, y, n, step=5.0, h=16):
    """n notches from (x, y) to the right. Each fifth one is not special: this is only a tally."""
    for k in range(n):
        s.line(x + k * step, y - h / 2 + k * 7 % 3, x + k * step, y + h / 2 - k * 5 % 3, INK, 1.6)


def wall(t, num):
    s, y = Sheet(700, 290), 270
    s.line(8, y, 692, y, GREY, 2)
    s.rect(118, 24, 464, y - 25, '#e3ddcd', INK, 1.5)
    for r in range(5):
        notches(s, 136, 56 + r * 44, STONES // 5, 11, 26)
    s.add(kit.person('alice', 60, y, 1.4, 1, 25), kit.person('oliver', 640, y, 1.4, -1, 25))
    return s


def packs(t, num):
    s = Sheet(700, 270)

    def small(x, y, n):
        s.rect(x, y, n * 5 + 7, 26, '#fff', BLUE, 1.6, r=12)
        notches(s, x + 6, y + 13, n)

    def large(x, y, n, rows):
        s.rect(x - 7, y - 8, 2 * (n * 5 + 7) + 20, rows * 32 + 10, SAND, ORANGE, 2.5, r=16)
        for k in range(n):
            small(x + k % 2 * (n * 5 + 13), y + k // 2 * 32, n)

    s.text(150, 28, t['alice'], bold=True)
    s.text(526, 28, t['oliver'], bold=True)
    s.line(312, 14, 312, 256, PALE, 2)
    large(22, 58, 10, 5)
    large(168, 58, 10, 5)
    large(344, 58, 12, 6)
    for k in range(4):
        small(520, 58 + k * 32, 12)
    notches(s, 616, 71, 8, 8, 20)
    return s


def order(t, num):
    s = Sheet(700, 290)
    rests = [r for _, _, r in FENCES]
    for k, r in enumerate(rests):
        x = 190 + k * 130
        s.text(x + 30, 24, t['order'][k], size=15)
        s.rect(x, 34, 60, 52, LIGHT[k], INK, 1.6, r=8)
        s.text(x + 30, 70, r, bold=True, size=26)
        if k:
            s.arrow(x - 62, 60, x - 10, 60, GREY, 2)
    for x0, ways, words, n in ((70, [2, 1, 0], t['right'], STONES), (420, [0, 1, 2], t['left'], WRONG)):
        for place, k in enumerate(ways):
            s.rect(x0 + place * 70, 150, 70, 62, LIGHT[k], INK, 1.6)
            s.text(x0 + place * 70 + 35, 192, rests[k], bold=True, size=30)
        a, b = (x0 + 200, x0 + 10) if ways[0] else (x0 + 10, x0 + 200)
        s.arrow(a, 134, b, 134, BLUE if ways[0] else ORANGE, 3)
        s.text(x0 + 105, 122, words, size=15)
        s.text(x0 + 105, 246, f"= {num(n)} {t['stones']}", bold=True)
    s.line(350, 104, 350, 270, PALE, 2)
    return s


def there_and_back(t, num):
    s, y = Sheet(700, 250), 122
    stops, signs = [0, 1, 16, 200], digits(STONES, 12)
    xs = [60, 252, 444, 636]
    for x, n in zip(xs, stops, strict=True):
        s.rect(x - 42, y - 30, 84, 60, SAND, INK, 1.6, r=10)
        s.text(x, y + 9, n, bold=True, size=24)
    for a, b, d, k in zip(xs[:-1], xs[1:], signs, (2, 1, 0), strict=True):
        m = (a + b) / 2
        s.path(f'M{b - 14} {y - 34}Q{m} {y - 82} {a + 20} {y - 40}', stroke=ORANGE, width=2.5)
        s.arrow(a + 26, y - 43, a + 14, y - 34, ORANGE, 2.5)
        s.path(f'M{a + 14} {y + 34}Q{m} {y + 82} {b - 20} {y + 40}', stroke=BLUE, width=2.5)
        s.arrow(b - 26, y + 43, b - 14, y + 34, BLUE, 2.5)
        s.rect(m - 20, y - 24, 40, 48, LIGHT[k], INK, 1.4, r=6)
        s.text(m, y + 9, d, bold=True, size=24)
    s.text(348, 28, t['divide'], colour=ORANGE, bold=True)
    s.text(348, 218, t['back'], colour=BLUE, bold=True)
    s.text(348, 242, t['digit'], size=15)
    return s


def twos(t, num):
    s, y = Sheet(700, 290), 176
    s.text(8, 208, t['size'], at='start', size=15)
    s.text(8, 256, t['sign'], at='start', size=15)
    for k, d in enumerate(digits(STONES, 2)):
        n, x = 2 ** (7 - k), 156 + k * 72
        h = max(n * 1.15, 2.3)
        if d:
            s.rect(x - 24, y - h, 48, h, BLUE, INK, 1.4, opacity=.6)
        else:
            s.rect(x - 24, y - h, 48, h, 'none', GREY, 1.4)
        s.text(x, 208, n)
        s.rect(x - 24, 228, 48, 42, '#d7e6f3' if d else '#fff', INK, 1.4)
        s.text(x, 258, d, bold=True, size=24)
    s.line(120, y, 692, y, GREY, 2)
    return s


def lies_on(t, num):
    s, b = Sheet(700, 350), t['boxes']

    def box(x, y, w, k, fill='#fff'):
        s.rect(x, y, w, 66, fill, INK, r=9)
        s.text(x + w / 2, y + 28, b[2 * k], bold=True)
        s.text(x + w / 2, y + 51, b[2 * k + 1], size=14)

    box(30, 12, 280, 0, SAND)
    box(390, 12, 280, 1, SAND)
    box(30, 138, 280, 2)
    box(390, 138, 280, 3)
    box(8, 268, 212, 4)
    box(250, 268, 210, 5, '#fbe3cf')
    box(490, 268, 202, 6)
    for x1, y1, x2, y2 in ((170, 82, 170, 134), (530, 82, 530, 134), (114, 208, 114, 264), (236, 208, 316, 264), (460, 208, 394, 264), (464, 301, 486, 301)):
        s.arrow(x1, y1, x2, y2, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((wall, packs, order, there_and_back, twos, lies_on), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
